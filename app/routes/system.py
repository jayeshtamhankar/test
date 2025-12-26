from flask import Blueprint, jsonify, current_app

system_bp = Blueprint("system", __name__)

@system_bp.route("/status")
def status():
    mgr = current_app.config["SERIAL_MANAGER"]
    svc = current_app.config["SERIAL_SERVICE"]

    return jsonify({
        **mgr.status(),
        "system_health": svc.health.overall_health(),
        "sensor_health": svc.health.get_status()
    })
