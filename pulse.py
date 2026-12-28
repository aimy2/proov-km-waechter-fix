"""Fleet Pulse: turns a fleet list into per-car status, using the real KM-Waechter rules.

Run `python pulse.py serve` and open http://127.0.0.1:8000 for the one-page dashboard.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from fleet_report import car_wear, fleet_summary
from km_wachter import WARN_AT_PERCENT, needs_service


def car_status(car: dict) -> dict:
    """Return one car's id, odometer, wear in percent (None if unknown) and a status word."""
    wear = car_wear(car)
    if wear is None:
        status = "unknown"
    elif needs_service(car):
        status = "due"
    else:
        status = "ok"
    return {"id": car["id"], "odometer": car["odometer"], "wear": wear, "status": status}


def fleet_status(fleet: list[dict]) -> dict:
    """Return the summary plus a status for every car, most worn first (unknown cars last)."""
    cars = sorted(
        (car_status(car) for car in fleet),
        key=lambda c: (c["wear"] is None, -(c["wear"] or 0)),
    )
    return {"summary": fleet_summary(fleet), "cars": cars, "warn_at_percent": WARN_AT_PERCENT}


def load_fleet(path: str) -> list[dict]:
    """Read a fleet JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check_fleet_input(fleet: object) -> str | None:
    """Return a plain-words problem with uploaded fleet data, or None if it is usable."""
    if not isinstance(fleet, list) or not fleet:
        return "Expected a non-empty JSON list of cars."
    for i, car in enumerate(fleet, start=1):
        if not isinstance(car, dict) or "id" not in car:
            return f"Car #{i}: each car needs an \"id\"."
        if isinstance(car.get("odometer"), bool) or not isinstance(car.get("odometer"), (int, float)):
            return f"Car {car['id']}: \"odometer\" must be a number."
        last = car.get("last_service_km")
        if last is not None and (isinstance(last, bool) or not isinstance(last, (int, float))):
            return f"Car {car['id']}: \"last_service_km\" must be a number or left out."
    return None


PAGE = Path(__file__).with_name("pulse.html")
SAMPLE_FLEET = Path(__file__).with_name("fleet_sample.json")


class PulseHandler(BaseHTTPRequestHandler):
    """Serves the dashboard page and the fleet-status API."""

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_json(self, code: int, payload: dict) -> None:
        self._send(code, json.dumps(payload).encode("utf-8"), "application/json")

    def do_GET(self) -> None:
        if self.path == "/api/fleet":
            self._send_json(200, fleet_status(load_fleet(str(SAMPLE_FLEET))))
        elif self.path == "/" and PAGE.exists():
            self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/api/fleet":
            self._send_json(404, {"error": "not found"})
            return
        try:
            fleet = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
        except ValueError:
            self._send_json(400, {"error": "That is not valid JSON."})
            return
        problem = check_fleet_input(fleet)
        if problem:
            self._send_json(400, {"error": problem})
        else:
            self._send_json(200, fleet_status(fleet))


def serve(port: int = 8000) -> None:
    """Run the dashboard on this computer only (127.0.0.1)."""
    print(f"Fleet Pulse running at http://127.0.0.1:{port}  (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", port), PulseHandler).serve_forever()


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        serve()
        sys.exit()
    data = fleet_status(load_fleet(sys.argv[1] if len(sys.argv) > 1 else "fleet_sample.json"))
    s = data["summary"]
    print(f"Fleet: {s['count']} cars | due: {s['due']} | average wear: {s['average_wear']:.1f}%")
    for c in data["cars"]:
        wear = "no reading" if c["wear"] is None else f"{c['wear']:6.1f}%"
        print(f"  {c['id']:<10} {wear:>10}  {c['status'].upper()}")
