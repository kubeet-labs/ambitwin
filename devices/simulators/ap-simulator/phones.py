"""People in a building as pure functions of time: where they are, and when.

Pure so a restart, or two routers asking about the same instant, always agree.
"""

from __future__ import annotations

import random
import time
from dataclasses import dataclass
from functools import cached_property

from config import SimConfig
from geometry import Layout, Point, Room

WALK_MPS = 1.2
HAND_HEIGHT_M = 1.2
_WALL_MARGIN_M = 0.5


@dataclass(frozen=True)
class Stop:
    room_id: str
    point: Point
    hold_s: float


@dataclass(frozen=True)
class Phone:
    mac: str
    stops: tuple[Stop, ...]
    offset_s: float
    arrive_h: float
    leave_h: float
    gain_db: float

    def present_at(self, now_s: float) -> bool:
        local = time.localtime(now_s)
        return self.arrive_h <= local.tm_hour + local.tm_min / 60 < self.leave_h

    def where(self, now_s: float) -> tuple[Point, bool]:
        """Where the phone is, and whether it is walking between two stops."""
        t = (now_s - self.offset_s) % self._cycle_s
        for here, there in self._legs:
            if t < here.hold_s:
                return here.point, False
            t -= here.hold_s
            travel = _travel_s(here.point, there.point)
            if t < travel:
                return _between(here.point, there.point, t / travel), True
            t -= travel
        return self.stops[0].point, False

    @cached_property
    def _legs(self) -> list[tuple[Stop, Stop]]:
        return list(zip(self.stops, self.stops[1:] + self.stops[:1]))

    @cached_property
    def _cycle_s(self) -> float:
        return sum(a.hold_s + _travel_s(a.point, b.point) for a, b in self._legs)


def make_phone(rng: random.Random, layout: Layout, config: SimConfig) -> Phone:
    """A phone that visits 3–5 spots, mostly on one floor, through rooms with or without routers."""
    rooms = sorted(layout.rooms)
    room = rng.choice(rooms)
    stops: list[Stop] = []
    for _ in range(rng.randint(3, 5)):
        stops.append(Stop(room, _spot(rng, layout.rooms[room]), rng.uniform(120.0, 900.0)))
        floor = layout.floor_of(layout.rooms[room].bottom)
        same_floor = [r for r in rooms if layout.floor_of(layout.rooms[r].bottom) == floor]
        room = rng.choice(same_floor) if rng.random() < 0.8 else rng.choice(rooms)
    spread = config.phone_gain_spread_db
    return Phone(
        mac=random_mac(rng),
        stops=tuple(stops),
        offset_s=rng.uniform(0.0, 3600.0),
        arrive_h=rng.gauss(8.5, 1.0),
        leave_h=rng.gauss(17.5, 1.2),
        gain_db=rng.uniform(-spread, spread),
    )


def random_mac(rng: random.Random) -> str:
    """Locally administered unicast, as a phone's per-SSID private address is."""
    return _format_mac(
        [(rng.randrange(256) & 0xFC) | 0x02, *(rng.randrange(256) for _ in range(5))]
    )


def _format_mac(octets: list[int]) -> str:
    return ":".join(f"{octet:02x}" for octet in octets)


def _spot(rng: random.Random, room: Room) -> Point:
    half_w = max(0.0, room.width / 2 - _WALL_MARGIN_M)
    half_d = max(0.0, room.depth / 2 - _WALL_MARGIN_M)
    return Point(
        room.centre.x + rng.uniform(-half_w, half_w),
        room.bottom + min(HAND_HEIGHT_M, room.height / 2),
        room.centre.z + rng.uniform(-half_d, half_d),
    )


def _travel_s(a: Point, b: Point) -> float:
    return a.distance(b) / WALK_MPS


def _between(a: Point, b: Point, fraction: float) -> Point:
    return Point(
        a.x + (b.x - a.x) * fraction,
        a.y + (b.y - a.y) * fraction,
        a.z + (b.z - a.z) * fraction,
    )
