from app.extensions.socketio import socketio
from app.core.sensor_health import SensorHealthMonitor

class SerialService:
    def __init__(self, serial_mgr):
        self.serial_mgr = serial_mgr
        self.health = SensorHealthMonitor(
            {
                "temperature": {"min": -40, "max": 125},
                "pressure": {"min": 90, "max": 110},
                "load_cell": {"min": 0, "max": 500}
            }
        )

    def start(self):
        socketio.start_background_task(self._run)

    def _run(self):
        while True:
            data = self.serial_mgr.get_data()
            if data:
                sensors = data.get("sensors", {})
                self.health.update(sensors)

                socketio.emit("sensor_data", {
                    "data": data,
                    "health": self.health.get_status(),
                    "system_health": self.health.overall_health()
                })

            socketio.sleep(0.1)
