from home import HomeController

def test_dark_motion_turns_on_light():
    h = HomeController()
    h.set_sensor("motion", 1)
    h.set_sensor("ambient_light", 20)
    result = h.run_automation()
    assert result["devices"]["living_room_light"] is True

def test_hot_room_turns_on_fan():
    h = HomeController()
    h.set_sensor("temperature_c", 30)
    h.run_automation()
    assert h.devices["fan"] is True
