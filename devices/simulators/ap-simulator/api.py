"""Fake OpenWrt routers, one per router sensor telemetry starts: ubus at `/<sensorId>/ubus`.

`/control/*` is telemetry's; `/debug/*` breaks routers.
"""

from __future__ import annotations

import logging
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from building import IFACE, ROUTER, Building, connected
from schemas import BuildingStart, BuildingStatus, StopRequest
from ubus import (
    NULL_SESSION,
    UBUS_OK,
    UBUS_PERMISSION_DENIED,
    envelope,
    error_envelope,
    hostapd_status,
)

logger = logging.getLogger(__name__)

app = FastAPI(title="AP Simulator (fake OpenWrt routers)")

STATUS_CALL = {"command": "/usr/sbin/hostapd_cli", "params": ["-i", IFACE, "status"]}
buildings: dict[str, Building] = {}


def _building_of(ap_id: str) -> Building | None:
    return next((b for b in buildings.values() if ap_id in b.routers), None)


def _known_building_of(ap_id: str) -> Building:
    found = _building_of(ap_id)
    if found is None:
        raise HTTPException(status_code=404, detail=f"unknown AP '{ap_id}'")
    return found


@app.post("/{ap_id}/ubus")
async def ubus_rpc(ap_id: str, request: Request) -> JSONResponse:
    body = await request.json()
    request_id = body.get("id", 1)

    building = _building_of(ap_id)
    if building is None:
        return JSONResponse(error_envelope(request_id, f"unknown AP '{ap_id}'"), status_code=404)
    if ap_id in building.down:
        return JSONResponse(
            error_envelope(request_id, "AP unreachable (simulated)"), status_code=503
        )

    params = body.get("params") or []
    if len(params) != 4:
        return JSONResponse(error_envelope(request_id, "malformed ubus call"), status_code=400)
    session_id, obj, method, call_params = params

    if obj == "session" and method == "login":
        username, password = call_params.get("username", ""), call_params.get("password", "")
        token = building.login(ap_id, username, password)
        if token is None:
            return JSONResponse(envelope(request_id, UBUS_PERMISSION_DENIED))
        return JSONResponse(envelope(request_id, UBUS_OK, {"ubus_rpc_session": token}))

    if session_id == NULL_SESSION or not building.check_session(ap_id, session_id):
        return JSONResponse(envelope(request_id, UBUS_PERMISSION_DENIED))

    # The one call a router's ACL should allow: any other would list phone addresses.
    if (obj, method, call_params) != ("file", "exec", STATUS_CALL):
        return JSONResponse(envelope(request_id, UBUS_PERMISSION_DENIED))

    status = hostapd_status(IFACE, connected(ap_id, time.time()))
    return JSONResponse(envelope(request_id, UBUS_OK, status))


@app.post("/control/start")
def start(body: BuildingStart) -> dict:
    """Replaces what the building simulates; no router means stop simulating it."""
    routers = [s.sensorId for s in body.sensors if s.sensorType == ROUTER]
    if not routers:
        return stop(StopRequest(buildingId=body.buildingId))
    buildings[body.buildingId] = Building(routers)
    safe_building_id = body.buildingId.replace("\r", "").replace("\n", "")
    logger.info("building=%r routers=%d", safe_building_id, len(routers))
    return {"message": f"Simulator started for {body.buildingId}"}


@app.post("/control/stop")
def stop(body: StopRequest) -> dict:
    """Stops one building; one it never simulated is already stopped."""
    buildings.pop(body.buildingId, None)
    return {"message": f"Simulator stopped for {body.buildingId}"}


@app.get("/control/status")
def building_status(buildingId: str | None = None) -> BuildingStatus:
    running = buildingId in buildings if buildingId else bool(buildings)
    return BuildingStatus(isRunning=running, activeBuildings=sorted(buildings))


@app.post("/debug/kill/{ap_id}")
def kill(ap_id: str) -> dict:
    building = _known_building_of(ap_id)
    building.down.add(ap_id)
    return {"down": sorted(building.down)}


@app.post("/debug/revive/{ap_id}")
def revive(ap_id: str) -> dict:
    building = _known_building_of(ap_id)
    building.down.discard(ap_id)
    return {"down": sorted(building.down)}
