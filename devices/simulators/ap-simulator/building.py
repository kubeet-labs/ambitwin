"""One building's routers as OpenWrt access points, each with a number of phones connected."""

from __future__ import annotations

import random
import secrets
import time
from collections.abc import Iterable

ROUTER = "router"
IFACE = "wlan0"
USERNAME = PASSWORD = "collector"
SESSION_TTL_S = 300.0
MAX_PHONES = 20
_AWAY_CHANCE = 0.2
_MOVE_EVERY_S = 300.0


def connected(router_id: str, now: float) -> int:
    """Phones on a router: its own crowd, there in office hours, some away at any moment.

    Fixed by its arguments, so a restart or a second caller gets the same number.
    """
    local = time.localtime(now)
    hour = local.tm_hour + local.tm_min / 60
    crowd = random.Random(router_id)
    count = 0
    for phone in range(crowd.randint(1, MAX_PHONES)):
        arrives, leaves = crowd.gauss(8.5, 1.0), crowd.gauss(17.5, 1.2)
        # Each phone moves at its own moment, or every count would jump at once.
        move = int(now / _MOVE_EVERY_S + phone / MAX_PHONES)
        away = random.Random(f"{router_id}/{phone}/{move}").random() < _AWAY_CHANCE
        count += arrives <= hour < leaves and not away
    return count


class Building:
    def __init__(self, routers: Iterable[str]) -> None:
        self.routers = frozenset(routers)
        self.down: set[str] = set()
        self._sessions: dict[str, tuple[str, float]] = {}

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
