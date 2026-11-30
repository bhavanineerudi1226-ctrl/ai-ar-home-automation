from datetime import datetime, timezone

class HomeController:
    """Small explainable rule engine; sensor inputs are simulated by the dashboard."""
    def __init__(self):
        self.devices = {"living_room_light": False, "fan": False, "security_alarm": False}
        self.sensors = {"temperature_c": 24.0, "motion": 0.0, "ambient_light": 60.0}
        self.history = []

    def snapshot(self):
        return {"devices": self.devices, "sensors": self.sensors, "history": self.history[-8:]}

    def set_device(self, name, on):
        if name not in self.devices:
            raise ValueError("Unknown device")
        self.devices[name] = on
        self._log(f"{name} {'turned on' if on else 'turned off'} manually")
        return self.snapshot()

    def set_sensor(self, name, value):
        if name not in self.sensors:
            raise ValueError("Unknown sensor")
        self.sensors[name] = value
        return self.snapshot()

    def run_automation(self):
        actions = []
        if self.sensors["motion"] >= 1 and self.sensors["ambient_light"] < 35:
            self.devices["living_room_light"] = True
            actions.append("Turned on living room light: motion detected in a dark room")
        elif self.sensors["motion"] < 1:
            self.devices["living_room_light"] = False
            actions.append("Turned off living room light: no motion detected")
        if self.sensors["temperature_c"] >= 27:
            self.devices["fan"] = True
            actions.append("Turned on fan: temperature is at least 27°C")
        elif self.sensors["temperature_c"] <= 23:
            self.devices["fan"] = False
            actions.append("Turned off fan: temperature is at most 23°C")
        if not actions:
            actions.append("No rule triggered; device states unchanged")
        for action in actions:
            self._log(action)
        return {"actions": actions, **self.snapshot()}

    def _log(self, message):
        self.history.append({"message": message, "at": datetime.now(timezone.utc).isoformat()})
