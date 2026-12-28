# test_km_wachter.py
import pytest

from km_wachter import needs_service, wear_percent


def test_almost_due_car_is_flagged():
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero():
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False


def test_wear_keeps_its_decimals():
    # 14,900 of 15,000 km is 99.33%, not 0 and not a whole number.
    assert wear_percent(14900, 15000) == pytest.approx(99.33, abs=0.01)
