"""Fleet Pulse: turns a fleet list into per-car status, using the real KM-Waechter rules."""

import json
import sys

from fleet_report import car_wear, fleet_summary
from km_wachter import needs_service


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
    return {"summary": fleet_summary(fleet), "cars": cars}


def load_fleet(path: str) -> list[dict]:
    """Read a fleet JSON file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    data = fleet_status(load_fleet(sys.argv[1] if len(sys.argv) > 1 else "fleet_sample.json"))
    s = data["summary"]
    print(f"Fleet: {s['count']} cars | due: {s['due']} | average wear: {s['average_wear']:.1f}%")
    for c in data["cars"]:
        wear = "no reading" if c["wear"] is None else f"{c['wear']:6.1f}%"
        print(f"  {c['id']:<10} {wear:>10}  {c['status'].upper()}")
