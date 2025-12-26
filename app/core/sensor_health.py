import time

class SensorHealthMonitor:
    def __init__(self, config, stale_timeout=5):
        self.config = config
        self.stale_timeout = stale_timeout
        self.last_seen = {}
        self.status = {}

    def update(self, sensors):
        now = time.time()

        for name, raw in sensors.items():
            cfg = self.config.get(name, {})

            # -------- Normalize value --------
            if isinstance(raw, dict):
                enabled = raw.get("enabled", True)
                value = raw.get("value")
            else:
                enabled = True
                value = raw

            # -------- Disabled sensor --------
            if not enabled:
                self.status[name] = {
                    "status": "DISABLED",
                    "last_update": now
                }
                continue

            # -------- Missing / invalid value --------
            if value is None:
                self.status[name] = {
                    "status": "NO_DATA",
                    "last_update": now
                }
                continue

            state = "OK"

            if "min" in cfg and value < cfg["min"]:
                state = "LOW"
            elif "max" in cfg and value > cfg["max"]:
                state = "HIGH"

            self.last_seen[name] = now
            self.status[name] = {
                "value": value,
                "status": state,
                "last_update": now
            }

        # -------- Stale / missing sensors --------
        for name in self.config:
            last = self.last_seen.get(name)
            if last is None:
                self.status.setdefault(name, {"status": "MISSING"})
            elif now - last > self.stale_timeout:
                self.status[name]["status"] = "STALE"

    def overall_health(self):
        return "OK" if all(
            s.get("status") == "OK" for s in self.status.values()
        ) else "DEGRADED"

    def get_status(self):
        return self.status
