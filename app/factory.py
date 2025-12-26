from flask import Flask
from app.config import Config
from app.extensions.socketio import socketio
from app.extensions.cors import cors

from app.routes.system import system_bp
from app.routes.data import data_bp
from app.routes.serial_config import serial_bp

from app.core.serial_manager import SerialManager
from app.services.serial_service import SerialService

from app.utils.logger import setup_logger

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    app.config.from_pyfile("config.py", silent=True)

    # Extensions
    socketio.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    logger = setup_logger()
    app.logger = logger

    logger.info("Application starting")

    # Serial manager (MANUAL PORT)
    serial_mgr = SerialManager(
        port=app.config["SERIAL_PORT"],
        baud=app.config["SERIAL_BAUD"]
    )

    serial_service = SerialService(serial_mgr)

    app.config["SERIAL_MANAGER"] = serial_mgr
    app.config["SERIAL_SERVICE"] = serial_service

    # Blueprints
    app.register_blueprint(system_bp, url_prefix="/api")
    app.register_blueprint(data_bp, url_prefix="/api")
    app.register_blueprint(serial_bp, url_prefix="/api")

    @app.before_request
    def startup():
        serial_mgr.start()
        serial_service.start()
        
    return app
