"""One building tick as telemetry reads it: `schemas/fixtures/wifi-observations.json`."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from app.collector import Counts


def observations_batch(
    building_id: str,
    tick_ms: int,
    connected: Counts,
    devices_per_person: float | None = None,
) -> dict[str, Any]:
    """The body to POST."""
    batch: dict[str, Any] = {"buildingId": building_id, "tick": tick_ms, "connected": connected}
    if devices_per_person is not None:
        batch["devicesPerPerson"] = devices_per_person
    return batch
