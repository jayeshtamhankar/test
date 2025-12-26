from flask import Blueprint, jsonify, request, current_app
from app.utils.serial_ports import list_serial_ports

serial_bp = Blueprint("serial", __name__, url_prefix="/serial")

@serial_bp.route("/ports", methods=["GET"])
def ports():
    return jsonify(list_serial_ports())

@serial_bp.route("/baudrates", methods=["GET"])
def baudrates():
    return jsonify([9600, 19200, 38400, 57600, 115200])

@serial_bp.route("/configure", methods=["POST"])
def configure():
    data = request.json or {}

    port = data.get("port")
    baud = data.get("baud")

    if not port or not baud:
        return jsonify({"error": "port and baud required"}), 400

    current_app.config["SERIAL_MANAGER"].reconfigure(
        port=port,
        baud=int(baud)
    )

    return jsonify({"status": "updated"})
