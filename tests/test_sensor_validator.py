import pytest

from src.sensor_validator import validate_temperature


def test_normal_temperature():
    assert validate_temperature(25) == "PASS"


def test_upper_boundary():
    assert validate_temperature(85) == "PASS"


def test_lower_boundary():
    assert validate_temperature(-40) == "PASS"


def test_above_upper_limit():
    assert validate_temperature(90) == "FAIL"


def test_below_lower_limit():
    assert validate_temperature(-50) == "FAIL"


def test_room_temperature():
    assert validate_temperature(22) == "PASS"