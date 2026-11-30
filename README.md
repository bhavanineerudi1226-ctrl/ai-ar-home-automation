# AI & AR-Driven Home Automation System

A small smart-home portfolio application with sensor simulation, an explainable automation rule engine, device controls, and a room visualization dashboard.

## Features
- Simulated temperature, motion, and ambient-light sensors
- Rule-based automation with readable explanations
- Light, fan, and security-alarm device controls
- REST endpoints for sensor and device updates
- Responsive room visualization and activity history

## Tech stack
Python, Flask, JavaScript, HTML/CSS, IoT concepts, rule-based decision logic.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Automation rules
- Motion detected + ambient light below 35%: switch on the living-room light.
- No motion: switch off the living-room light.
- Temperature at least 27°C: switch on the fan.
- Temperature at most 23°C: switch off the fan.

## API
`GET /api/state`, `POST /api/sensor`, `POST /api/device`, and `POST /api/automation/run`.

## Tests
```bash
pytest
```

## Scope and future work
This is an explainable rule-based automation demo, not a trained machine-learning model. The room view is an interactive 2D visualization and AR-ready concept, not full augmented reality. Future improvements could add a trained prediction model, MQTT-connected hardware, user authentication, persistent storage, and WebXR camera tracking.
