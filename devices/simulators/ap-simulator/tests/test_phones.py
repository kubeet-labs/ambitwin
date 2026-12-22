import time

import pytest

from geometry import Point
from phones import Phone, Stop

A, B = Point(0.0, 1.2, 0.0), Point(12.0, 1.2, 0.0)


def _at(hour: int) -> float:
    return time.mktime((2026, 9, 23, hour, 0, 0, 0, 0, -1))


def _phone(arrive_h: float = 0.0, leave_h: float = 24.0) -> Phone:
    stops = (Stop("a", A, 10.0), Stop("b", B, 10.0))
    return Phone("02:00:00:00:00:01", stops, 0.0, arrive_h, leave_h, 0.0)


def test_a_phone_holds_at_each_stop_and_walks_between_them_at_walking_speed():
    phone = _phone()
    assert phone.where(5.0) == (A, False)
    halfway, walking = phone.where(15.0)
    assert walking and halfway.x == pytest.approx(6.0) and halfway.z == 0.0
    assert phone.where(25.0) == (B, False)
    assert phone.where(45.0) == (A, False)


def test_a_phone_is_in_the_building_only_during_its_hours():
    phone = _phone(arrive_h=8.5, leave_h=17.5)
    assert phone.present_at(_at(12))
    assert not phone.present_at(_at(3))
