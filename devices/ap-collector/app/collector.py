"""One tick of the collector: poll every AP, safely.

Each AP's failure is caught here so it can never crash the shared tick -- one broken radio
must not take down the whole building's read.
"""

from __future__ import annotations

import sys
import time
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

from app.ubus import ApSession, UbusError

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping

    from app.config import AccessPoint, Config
    from app.ubus import CountSource


Counts = dict[str, int]
"""One building's tick: router to its connected phones. A router missing here did not answer."""


def poll_one(ap_name: str, session: CountSource) -> int | None:
    """One AP's connected phones, or None if it failed: unknown, not zero."""
    try:
        return session.connected()
    except UbusError as error:
        print(f"router {ap_name}: not counted: {error}", file=sys.stderr)
        return None


def poll_aps(sessions: Mapping[str, CountSource]) -> Counts:
    """Poll every AP concurrently; one that failed is left out.

    Concurrent for budget, not speed: in sequence a tick costs the *sum* of its APs'
    timeouts, so dark APs silently stretch it past `pollIntervalS`.
    """
    if not sessions:
        return {}
    with ThreadPoolExecutor(max_workers=len(sessions)) as pool:
        counts = pool.map(lambda item: poll_one(*item), sessions.items())
        return {ap: count for ap, count in zip(sessions, counts, strict=True) if count is not None}


def tick(
    config: Config,
    sessions_by_building: Mapping[str, Mapping[str, CountSource]],
) -> dict[str, Counts]:
    """One tick across every building in `config`, keyed by building id.

    `sessions_by_building` is long-lived state, built once by whoever starts the run and kept
    across every tick; this function only routes each building to its own sessions.
    """
    return {
        building.name: poll_aps(sessions_by_building[building.name])
        for building in config.buildings
    }


def build_sessions(config: Config, timeout: int) -> dict[str, dict[str, ApSession]]:
    """One ApSession per AP, grouped by building -- built once for the whole run.

    Must be called exactly once per run, not per tick: `tick`/`poll_aps` take these as
    external state precisely so an ApSession's cached login token survives across ticks.
    """
    return {
        building.name: {ap.name: ApSession(ap, timeout) for ap in building.ap}
        for building in config.buildings
    }


def _same_ap(a: AccessPoint, b: AccessPoint) -> bool:
    fields = ("url", "username", "password", "ifaces")
    return all(getattr(a, f) == getattr(b, f) for f in fields)


def sync_state(
    config: Config,
    sessions_by_building: dict[str, dict[str, ApSession]],
    timeout: int,
) -> None:
    """Reconcile the long-lived sessions with `config.buildings` after a router-list refresh.

    Kept in place, not rebuilt: a router that stayed keeps its login token.
    """
    wanted = {building.name: building for building in config.buildings}
    for name in set(sessions_by_building) - set(wanted):
        del sessions_by_building[name]
    for name, building in wanted.items():
        current = sessions_by_building.setdefault(name, {})
        aps = {ap.name: ap for ap in building.ap}
        for ap_name in set(current) - set(aps):
            del current[ap_name]
        for ap_name, ap in aps.items():
            held = current.get(ap_name)
            if held is None or not _same_ap(held.ap, ap):
                current[ap_name] = ApSession(ap, timeout)


def run(
    config: Config,
    sessions_by_building: Mapping[str, Mapping[str, CountSource]],
    interval_s: float,
    *,
    on_tick: Callable[[dict[str, Counts]], None] | None = None,
    max_ticks: int | None = None,
    now: Callable[[], float] = time.monotonic,
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """Tick every building at a fixed interval, forever unless `max_ticks` is given.

    Scheduled against a monotonic clock, anchored at a fixed base (`next_tick += interval_s`
    each pass) rather than `sleep(interval_s)` after each tick: the latter lets a tick's own
    processing time compound into drift every pass, quietly slowing the real poll rate. A
    monotonic clock also can't jump the way wall-clock time can (NTP sync, DST), which would
    otherwise skip or double-fire a tick.

    `on_tick`, `now`, `sleep` are injectable so this is testable without actually waiting or
    running forever -- production code calls this with all three left at their defaults.
    `max_ticks` is what the `--once` CLI flag maps to: run exactly one tick and return.
    """
    next_tick = now()
    ticks_done = 0
    while True:
        results = tick(config, sessions_by_building)
        if on_tick is not None:
            on_tick(results)
        ticks_done += 1
        if max_ticks is not None and ticks_done >= max_ticks:
            return
        next_tick += interval_s
        sleep(max(0.0, next_tick - now()))
