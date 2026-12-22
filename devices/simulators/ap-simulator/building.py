"""One building's routers as OpenWrt access points, and the phones moving through it.

A router counts only the phones associated to it.
"""

from __future__ import annotations

import math
import random
import secrets
import threading
import time
from collections.abc import Mapping, Sequence

from config import SimConfig
from geometry import Layout, Point, Room
from phones import make_phone
from physics import free_space_rssi, gaussian

ROUTER = "router"
IFACE = "wlan0"
USERNAME = PASSWORD = "collector"
SESSION_TTL_S = 300.0
_CELL_M = 0.5
_WALL_CACHE_LIMIT = 200_000


def next_association(
    current: str | None, signals: Mapping[str, float], config: SimConfig
) -> str | None:
    """Where a phone is associated after one step: join the loudest, roam once its own link degrades."""
    if not signals:
        return None
    best = max(signals, key=lambda router: (signals[router], router))
    if current is None:
        return best if signals[best] >= config.join_dbm else None
    own = signals.get(current, -math.inf)
    if own < config.drop_dbm:
        return None
    if own < config.roam_trigger_dbm and signals[best] >= own + config.roam_delta_db:
        return best
    return current


class BuildingWorld:
    def __init__(self, building_id: str, layout: Layout, config: SimConfig) -> None:
        self.building_id = building_id
        self.layout = layout
        self.config = config
        self.aps = layout.routers
        # Seeded by building so a restart walks the same people through the same rooms.
        rng = random.Random(building_id)
        ordered = sorted(layout.routers)
        spread = config.router_gain_spread_db
        self._gain = {r: rng.uniform(-spread, spread) for r in ordered}
        self._phones = [
            make_phone(rng, layout, config)
            for _ in range(config.phones_per_room * len(layout.rooms))
        ]
        self._links: dict[str, str] = {}
        """Phone to the router it is associated to."""
        self._stale: dict[str, dict[str, float]] = {r: {} for r in ordered}
        """Per router, the phones that left it and when."""
        self._walls: dict[tuple[str, int, int, int], int] = {}
        self._stepped: float | None = None
        self._sessions: dict[str, tuple[str, float]] = {}
        self._down: set[str] = set()
        self._lock = threading.Lock()

    @property
    def device_macs(self) -> list[str]:
        return [phone.mac for phone in self._phones]

    def login(self, ap_id: str, username: str, password: str) -> str | None:
        """Returns a session token, or None if the credentials are wrong."""
        if (username, password) != (USERNAME, PASSWORD):
            return None
        token = secrets.token_hex(16)
        self._sessions[token] = (ap_id, time.monotonic() + SESSION_TTL_S)
        return token

    def check_session(self, ap_id: str, token: str) -> bool:
        """rpcd renews a session on every call and expires it after `SESSION_TTL_S` of silence."""
        held = self._sessions.get(token)
        if held is None or held[0] != ap_id or time.monotonic() >= held[1]:
            return False
        self._sessions[token] = (ap_id, time.monotonic() + SESSION_TTL_S)
        return True

    @property
    def down(self) -> set[str]:
        return set(self._down)

    def kill(self, ap_id: str) -> None:
        self._down.add(ap_id)

    def revive(self, ap_id: str) -> None:
        self._down.discard(ap_id)

    def is_down(self, ap_id: str) -> bool:
        return ap_id in self._down

    def connected(self, ap_id: str, now: float) -> int:
        """What the router counts: its associated phones, plus roamed-away ones not yet expired."""
        with self._lock:
            self._advance(now)
            associated = sum(router == ap_id for router in self._links.values())
            return associated + len(self._stale[ap_id])

    def ground_truth(self, now: float) -> dict:
        """Where every phone really is, and which router it is associated to."""
        with self._lock:
            self._advance(now)
            phones = []
            for phone in self._phones:
                present = phone.present_at(now)
                at, walking = phone.where(now)
                room = self.layout.room_at(at) if present else None
                phones.append(
                    {
                        "mac": phone.mac,
                        "present": present,
                        "position": {"x": at.x, "y": at.y, "z": at.z} if present else None,
                        "roomId": room.id if room else None,
                        "walking": present and walking,
                        "associatedTo": self._links.get(phone.mac),
                    }
                )
            return {"phones": phones}

    def _advance(self, now: float) -> None:
        """Steps every association up to `now`; a caller asking about the past changes nothing."""
        step = self.config.assoc_step_s
        # stepped tracks the last simulated time point
        if self._stepped is None:
            self._stepped = math.floor(now / step) * step - step
        while self._stepped + step <= now:
            self._stepped += step
            self._step(self._stepped)
        limit = self.config.ap_max_inactivity_s
        for table in self._stale.values():
            for mac in [m for m, left in table.items() if left + limit <= now]:
                del table[mac]

    def _step(self, now: float) -> None:
        for phone in self._phones:
            current = self._links.get(phone.mac)
            if not phone.present_at(now):
                if current is not None:
                    self._end(phone.mac, current, now)
                continue
            at, _walking = phone.where(now)
            signals = {r: self._signal(phone.mac, phone.gain_db, at, r, now) for r in self.aps}
            # decides whether the phone should:
            # - join a new router (if signal crosses join_dbm)
            # - roam to a louder router (if its current link degrades below raom_trigger_dbm and a louder router is louder by roam_delta_db)
            # - drop its link (if its current link degrades below drop_dbm)
            choice = next_association(current, signals, self.config)
            if choice == current:
                continue
            if current is not None:
                self._end(phone.mac, current, now)
            if choice is not None:
                # A rejoin replaces the station entry the router still held from before.
                self._stale[choice].pop(phone.mac, None)
                self._links[phone.mac] = choice

    def _end(self, mac: str, router: str, now: float) -> None:
        # Nothing tells the old router a phone left: it keeps the entry until inactivity expires it.
        del self._links[mac]
        self._stale[router][mac] = now

    def _signal(self, key: str, gain_db: float, at: Point, router_id: str, now: float) -> float:
        """Calculate the Wi-Fi signal strength"""
        cfg = self.config
        router = self.layout.routers[router_id]
        loss = cfg.wall_loss_db * self._walls_to(router_id, at)
        loss += cfg.slab_loss_db * self.layout.slabs_between(at, router.position)
        shadow = gaussian(cfg.shadow_sigma_db, key, router_id, int(now // cfg.shadow_period_s))
        fading = gaussian(cfg.fading_sigma_db, key, router_id, int(now))
        distance = at.distance(router.position)
        rssi = free_space_rssi(distance, cfg.rssi_at_1m_dbm, cfg.path_loss_exponent)
        return rssi - loss + self._gain[router_id] + gain_db + shadow + fading

    def _walls_to(self, router_id: str, at: Point) -> int:
        cell = (
            router_id,
            self.layout.floor_of(at.y),
            round(at.x / _CELL_M),
            round(at.z / _CELL_M),
        )
        walls = self._walls.get(cell)
        if walls is None:
            if len(self._walls) >= _WALL_CACHE_LIMIT:
                self._walls.clear()
            walls = self.layout.walls_between(at, self.layout.routers[router_id].position)
            self._walls[cell] = walls
        return walls


def simulate(
    building_id: str,
    rooms: Sequence[Room],
    routers: Sequence[tuple[str, str]],
    placements: Mapping[str, Point] | None,
    config: SimConfig,
) -> BuildingWorld | None:
    """The building's world; None when no router sits in a room the twin knows."""
    layout = Layout.of(rooms, routers, placements)
    return BuildingWorld(building_id, layout, config) if layout.routers else None
