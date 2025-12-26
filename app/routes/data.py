from flask import Blueprint, jsonify, current_app

data_bp = Blueprint("data", __name__)

@data_bp.route("/data/latest")
def latest():
    data = current_app.config["SERIAL_MANAGER"].get_data()
    return jsonify(data or {"message": "no data"})
