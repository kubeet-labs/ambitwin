import time
from collections import Counter

from building import BuildingWorld, next_association
from config import SimConfig
from geometry import Layout, Point, Room

ROOMS = [
    Room(rid, Point(5.0 + 10.0 * i, 1.5, 5.0), 10.0, 3.0, 10.0) for i, rid in enumerate("abcd")
]


def _at(hour: int, minute: int = 0) -> float:
    return time.mktime((2026, 9, 23, hour, minute, 0, 0, 0, -1))


NOON = _at(12)


def _world(rooms_with_routers: str = "abcd", **config) -> BuildingWorld:
    layout = Layout.of(ROOMS, [(f"r-{room}", room) for room in rooms_with_routers], None)
    return BuildingWorld("b1", layout, SimConfig(**config))


def _counted(world: BuildingWorld, now: float) -> dict[str, int]:
    return {ap: world.connected(ap, now) for ap in world.aps}


def _associated(world: BuildingWorld, now: float) -> Counter[str]:
    phones = world.ground_truth(now)["phones"]
    return Counter(p["associatedTo"] for p in phones if p["associatedTo"])


def test_a_phone_joins_the_loudest_router_and_sticks_until_its_link_degrades():
    cfg = SimConfig()
    assert next_association(None, {"a": -60.0, "b": -50.0}, cfg) == "b"
    assert next_association(None, {"a": -85.0}, cfg) is None
    assert next_association("a", {"a": -65.0, "b": -40.0}, cfg) == "a"
    assert next_association("a", {"a": -75.0, "b": -66.0}, cfg) == "b"
    assert next_association("a", {"a": -75.0, "b": -68.0}, cfg) == "a"
    assert next_association("a", {"a": -90.0, "b": -60.0}, cfg) is None


def test_a_router_counts_exactly_its_phones_when_departed_ones_expire_at_once():
    world = _world(ap_max_inactivity_s=0.0)
    for now in (NOON, NOON + 300, NOON + 900):
        associated = _associated(world, now)
        assert _counted(world, now) == {ap: associated[ap] for ap in world.aps}
        present = [p for p in world.ground_truth(now)["phones"] if p["present"]]
        assert present and associated.total() >= 0.9 * len(present)


def test_a_phone_that_left_a_router_is_still_counted_until_inactivity_expires():
    world = _world()
    limit = world.config.ap_max_inactivity_s
    extra = [
        sum(_counted(world, now).values()) - _associated(world, now).total()
        for now in (NOON + 60 * minute for minute in range(240))
    ]
    assert min(extra) >= 0 and max(extra) > 0
    emptied = _at(23, 59)
    assert sum(_counted(world, emptied + limit).values()) == 0


def test_the_building_is_empty_at_night():
    world = _world()
    assert not any(_counted(world, _at(3)).values())


def test_one_building_always_gets_the_same_people_in_the_same_places():
    first, again = _world(), _world()
    assert first.device_macs == again.device_macs
    assert first.ground_truth(NOON)["phones"] == again.ground_truth(NOON)["phones"]


def test_people_also_spend_time_in_rooms_without_a_router():
    world = _world(rooms_with_routers="ad")
    rooms = {p["roomId"] for h in range(9, 17) for p in world.ground_truth(_at(h))["phones"]}
    assert rooms & {"b", "c"}
