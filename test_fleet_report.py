# test_fleet_report.py
import pytest

from fleet_report import fleet_summary

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars():
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_survives_car_with_no_reading():
    # VOS-7788 has no "last_service_km" (see fleet_sample.json). The report must not crash,
    # must not flag it, and must leave it out of the average (its wear is unknown).
    fleet = SAMPLE + [{"id": "VOS-7788", "odometer": 92000}]
    summary = fleet_summary(fleet)
    assert summary["count"] == 3
    assert summary["due"] == 1
    assert summary["average_wear"] == fleet_summary(SAMPLE)["average_wear"]


def test_average_wear_keeps_its_decimals():
    # (14900/15000*100 + 3000/15000*100) / 2 = 59.67, not a whole number.
    fleet = [
        {"id": "A", "odometer": 14900, "last_service_km": 0},
        {"id": "B", "odometer": 3000, "last_service_km": 0},
    ]
    assert fleet_summary(fleet)["average_wear"] == pytest.approx(59.67, abs=0.01)
