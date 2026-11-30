from flask import Flask, jsonify, render_template, request
from home import HomeController

app = Flask(__name__)
home = HomeController()

@app.get("/")
def index():
    return render_template("index.html", state=home.snapshot())

@app.get("/api/state")
def state():
    return jsonify(home.snapshot())

@app.post("/api/device")
def device():
    data = request.get_json(silent=True) or {}
    try:
        return jsonify(home.set_device(data["device"], bool(data["on"])))
    except (KeyError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.post("/api/automation/run")
def run_automation():
    return jsonify(home.run_automation())

@app.post("/api/sensor")
def sensor():
    data = request.get_json(silent=True) or {}
    try:
        return jsonify(home.set_sensor(data["sensor"], float(data["value"])))
    except (KeyError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400

if __name__ == "__main__":
    app.run(debug=False)
