"""One building tick as telemetry reads it: `schemas/fixtures/wifi-observations.json`."""

from __future__ import annotations

import heapq
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Iterable

    from app.tokens import Sighting

# Telemetry refuses a tick over this whole; it keeps the body under the 1 MiB limit.
MAX_CONNECTED = 2000


def observations_batch(
    building_id: str,
    tick_ms: int,
    answered: Iterable[str],
    sightings: list[Sighting],
    devices_per_person: float | None = None,
) -> dict[str, Any]:
    """The body to POST; over the limit, only the loudest rows are kept."""
    if len(sightings) > MAX_CONNECTED:
        sightings = heapq.nlargest(MAX_CONNECTED, sightings, key=lambda s: s.signal)
    batch: dict[str, Any] = {
        "buildingId": building_id,
        "tick": tick_ms,
        "answered": list(dict.fromkeys(answered)),
        "connected": [
            {"token": s.token, "router": s.router, "signal": s.signal} for s in sightings
        ],
    }
    if devices_per_person is not None:
        batch["devicesPerPerson"] = devices_per_person
    return batch
