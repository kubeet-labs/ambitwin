import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import api
from geometry import Point, Room
from twin import TwinError

_FIXTURE = json.loads(
    (
        Path(__file__).resolve().parents[4] / "schemas" / "fixtures" / "simulation-start.json"
    ).read_text()
)
ROUTERS = next(c for c in _FIXTURE["cases"] if c["consumer"] == "ap-simulator")["body"]
BUILDING = ROUTERS["buildingId"]
ROUTER = ROUTERS["sensors"][0]["sensorId"]
ROOMS = [
    Room("room-lab-2", Point(5.0, 1.5, 5.0), 10.0, 3.0, 10.0),
    Room("room-aula-magna", Point(15.0, 1.5, 5.0), 10.0, 3.0, 10.0),
]


@pytest.fixture
def client(monkeypatch) -> TestClient:
    return _client(monkeypatch, (ROOMS, None))


def _client(monkeypatch, geometry) -> TestClient:
    api.buildings.clear()

    def fetch(_url: str, _building_id: str):
        if isinstance(geometry, Exception):
            raise geometry
        return geometry

    monkeypatch.setattr(api, "fetch_geometry", fetch)
    return TestClient(api.app)


def _running(client: TestClient) -> bool:
    return client.get("/control/status", params={"buildingId": BUILDING}).json()["isRunning"]


def _call(client: TestClient, ap_id: str, params: list) -> tuple[int, dict]:
    body = {"jsonrpc": "2.0", "id": 1, "method": "call", "params": params}
    response = client.post(f"/{ap_id}/ubus", json=body)
    return response.status_code, response.json()


_LOGIN = ["0" * 32, "session", "login", {"username": "collector", "password": "collector"}]


def _login(client: TestClient, ap_id: str) -> int:
    return _call(client, ap_id, _LOGIN)[0]


def _token(client: TestClient, ap_id: str) -> str:
    return _call(client, ap_id, _LOGIN)[1]["result"][1]["ubus_rpc_session"]


def test_start_runs_the_building_and_serves_one_ap_per_router(client):
    assert client.post("/control/start", json=ROUTERS).status_code == 200
    assert _running(client)
    assert _login(client, ROUTER) == 200


def test_an_empty_start_stops_the_building(client):
    client.post("/control/start", json=ROUTERS)
    client.post("/control/start", json={"buildingId": BUILDING, "sensors": []})
    assert not _running(client)
    assert _login(client, ROUTER) == 404


def test_a_router_removed_before_a_restart_stops_answering(client):
    client.post("/control/start", json=ROUTERS)
    client.post("/control/start", json={**ROUTERS, "sensors": ROUTERS["sensors"][1:]})
    assert _login(client, ROUTER) == 404


def test_stop_ends_the_building_and_an_unknown_one_is_already_stopped(client):
    client.post("/control/start", json=ROUTERS)
    assert client.post("/control/stop", json={"buildingId": BUILDING}).status_code == 200
    assert client.post("/control/stop", json={"buildingId": "ghost"}).status_code == 200
    assert not _running(client)


def test_the_old_body_that_chose_its_own_ingest_target_is_refused(client):
    body = {**ROUTERS, "targetUrl": "http://localhost/telemetry/"}
    assert client.post("/control/start", json=body).status_code == 422


def test_a_start_twin_cannot_describe_fails_and_runs_nothing(monkeypatch):
    client = _client(monkeypatch, TwinError("digital-twin unreachable"))
    assert client.post("/control/start", json=ROUTERS).status_code == 502
    assert not _running(client)


def test_a_router_in_a_room_twin_does_not_know_is_not_simulated(monkeypatch):
    client = _client(monkeypatch, (ROOMS[:1], None))
    client.post("/control/start", json=ROUTERS)
    assert _login(client, ROUTER) == 200
    assert _login(client, ROUTERS["sensors"][1]["sensorId"]) == 404


def test_a_router_answers_its_count(client):
    client.post("/control/start", json=ROUTERS)
    _, answer = _call(client, ROUTER, [_token(client, ROUTER), "file", "exec", api.STATUS_CALL])
    status, payload = answer["result"]
    assert status == 0
    assert "num_sta[0]=" in payload["stdout"]


@pytest.mark.parametrize(
    "call",
    [
        ["hostapd.wlan0", "get_clients", {}],
        ["iwinfo", "assoclist", {"device": "wlan0"}],
        ["file", "exec", {"command": "/usr/sbin/hostapd_cli", "params": ["all_sta"]}],
    ],
)
def test_a_router_refuses_every_call_that_lists_phones(client, call):
    client.post("/control/start", json=ROUTERS)
    _, answer = _call(client, ROUTER, [_token(client, ROUTER), *call])
    assert answer["result"] == [6]


def test_a_killed_router_is_unreachable_until_revived(client):
    client.post("/control/start", json=ROUTERS)
    client.post(f"/debug/kill/{ROUTER}")
    assert _login(client, ROUTER) == 503
    client.post(f"/debug/revive/{ROUTER}")
    assert _login(client, ROUTER) == 200


def test_ground_truth_is_served_per_building(client):
    client.post("/control/start", json=ROUTERS)
    truth = client.get("/debug/ground-truth", params={"buildingId": BUILDING}).json()
    assert set(truth) == {"phones"}
    assert client.get("/debug/ground-truth", params={"buildingId": "ghost"}).status_code == 404
