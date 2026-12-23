import time

from building import MAX_PHONES, connected

ROUTERS = [f"router-{i}" for i in range(40)]


def _at(hour: int, minute: int = 0) -> float:
    return time.mktime((2026, 9, 23, hour, minute, 0, 0, 0, -1))


def test_every_router_has_a_crowd_of_its_own_at_noon():
    counts = [connected(router, _at(12)) for router in ROUTERS]
    assert max(counts) <= MAX_PHONES
    assert len(set(counts)) > 5


def test_a_count_changes_during_the_day_and_is_the_same_for_every_caller():
    day = [_at(hour, minute) for hour in range(10, 16) for minute in range(0, 60, 5)]
    counts = [connected("router-1", now) for now in day]
    assert len(set(counts)) > 1
    assert counts == [connected("router-1", now) for now in day]


def test_nobody_is_connected_at_night():
    assert not any(connected(router, _at(3)) for router in ROUTERS)
