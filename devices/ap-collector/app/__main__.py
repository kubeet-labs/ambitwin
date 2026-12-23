from __future__ import annotations

import argparse
import json
import sys
import time
from typing import TYPE_CHECKING, Any

from app.collector import build_sessions, run, sync_state
from app.config import Config
from app.ingest import IngestError, post_observations
from app.observations import observations_batch
from app.routers import SyncError, buildings_from, fetch_routers

if TYPE_CHECKING:
    from collections.abc import Callable

    from app.collector import Counts

Batches = dict[str, dict[str, Any]]


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="python -m app")
    parser.add_argument("--config", required=True, help="path to collector.json")
    parser.add_argument("--once", action="store_true", help="run a single tick and exit")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="print each tick instead of posting it to telemetry",
    )
    return parser.parse_args(argv)


def _batches(config: Config, results: dict[str, Counts]) -> Batches:
    """Each building's tick body."""
    now_ms = int(time.time() * 1000)
    return {
        building: observations_batch(building, now_ms, connected, config.devices_per_person)
        for building, connected in results.items()
    }


def _make_print_tick(config: Config) -> Callable[[dict[str, Counts]], None]:
    """Dry-run `on_tick`: prints the same bodies the real path would post."""

    def on_tick(results: dict[str, Counts]) -> None:
        for batch in _batches(config, results).values():
            print(json.dumps(batch))

    return on_tick


def _make_post_tick(config: Config) -> Callable[[dict[str, Counts]], None]:
    """Real-mode `on_tick`: POST each building's tick to telemetry.

    A failed POST is dropped, not retried or raised: by the next poll the tick is stale, and an
    escaping IngestError would end the process. Caught per building, so one refused tick does
    not skip the buildings after it."""
    url = config.telemetry_service.rstrip("/") + "/observations"

    def on_tick(results: dict[str, Counts]) -> None:
        for building, batch in _batches(config, results).items():
            secret = config.key_for(building)
            if secret is None:
                print(f"{building}: no device key, dropping this tick", file=sys.stderr)
                continue
            try:
                post_observations(url, secret, batch, timeout=config.default_timeout)
            except IngestError as error:
                print(f"{building}: dropping this tick: {error}", file=sys.stderr)

    return on_tick


def _refreshing(
    on_tick: Callable[[dict[str, Counts]], None],
    refresh: Callable[[], None],
    every: int,
) -> Callable[[dict[str, Counts]], None]:
    """`on_tick`, then a router-list refresh after every `every` ticks."""
    ticks = 0

    def wrapped(results: dict[str, Counts]) -> None:
        nonlocal ticks
        on_tick(results)
        ticks += 1
        if ticks % every == 0:
            refresh()

    return wrapped


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)

    config = Config([])
    config.load_from_config_file(args.config)
    # Even a dry run reads its routers from telemetry: there is no other list.
    config.load_env()

    on_tick = _make_print_tick(config) if args.dry_run else _make_post_tick(config)
    sessions_by_building = build_sessions(config, timeout=config.default_timeout)

    def refresh() -> None:
        # Each building key reads its own building; the shared dev key reads every one.
        shared = config.shared_key
        reads = [(b, k) for b, k in config.keys.items()] or ([(None, shared)] if shared else [])
        found: list[dict] = []
        for building_id, key in reads:
            try:
                answer = fetch_routers(
                    config.telemetry_service, key, config.default_timeout, building_id
                )
            except SyncError as error:
                print(f"keeping the previous router list: {error}", file=sys.stderr)
                return
            found += answer["buildings"]
        config.buildings = buildings_from({"buildings": found}, config.site)
        sync_state(config, sessions_by_building, config.default_timeout)

    refresh()
    every = max(1, round(config.sync_interval / config.poll_interval))
    run(
        config,
        sessions_by_building,
        interval_s=config.poll_interval,
        on_tick=_refreshing(on_tick, refresh, every),
        max_ticks=1 if args.once else None,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
