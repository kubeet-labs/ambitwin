import threading

import pytest

from app.collector import (
    build_sessions,
    poll_aps,
    poll_one,
    run,
    sync_state,
    tick,
)
from app.config import AccessPoint, Building, Config
from app.ubus import ApSession, UbusError


class _FakeSession:
    def __init__(self, result: int = 0, error: Exception | None = None) -> None:
        self._result = result
        self._error = error

    def connected(self) -> int:
        if self._error is not None:
            raise self._error
        return self._result


def test_poll_one_returns_the_routers_count():
    assert poll_one("ap-a", _FakeSession(result=12)) == 12


def test_poll_one_reports_a_failed_router_and_returns_none(capsys):
    assert poll_one("ap-a", _FakeSession(error=UbusError("boom"))) is None
    assert "ap-a: not counted: boom" in capsys.readouterr().err


def test_poll_one_does_not_swallow_unrelated_exceptions():
    class _BoomError(Exception):
        pass

    session = _FakeSession(error=_BoomError("not a ubus error"))

    with pytest.raises(_BoomError):
        poll_one("ap-a", session)


def test_poll_aps_keeps_a_zero_and_leaves_a_failed_router_out():
    sessions = {
        "ap-a": _FakeSession(result=12),
        "ap-b": _FakeSession(error=UbusError("ap-b down")),
        "ap-c": _FakeSession(result=0),
    }

    assert poll_aps(sessions) == {"ap-a": 12, "ap-c": 0}


def test_poll_aps_polls_every_ap_at_once():
    """Polled in sequence, N unreachable APs cost N * requestTimeoutS and push a tick past
    its interval. The barrier only releases if all four are in flight together, so a serial
    implementation deadlocks it and fails here rather than in a building at 3am."""
    barrier = threading.Barrier(4, timeout=5)

    class _BarrierSession:
        def connected(self) -> int:
            barrier.wait()
            return 0

    result = poll_aps({f"ap-{i}": _BarrierSession() for i in range(4)})

    assert list(result) == ["ap-0", "ap-1", "ap-2", "ap-3"]


def test_poll_aps_with_no_sessions_returns_nothing():
    assert poll_aps({}) == {}


def _ap(**overrides):
    fields = {
        "name": "ap-a",
        "url": "http://x",
        "username": "u",
        "password": "p",
        "ifaces": ["wlan0"],
    }
    fields.update(overrides)
    return AccessPoint(**fields)


def test_tick_processes_every_building_independently():
    config = Config(
        [Building(name="b1", ap=[_ap(name="ap-a")]), Building(name="b2", ap=[_ap(name="ap-x")])]
    )
    sessions_by_building = {
        "b1": {"ap-a": _FakeSession(result=12)},
        "b2": {"ap-x": _FakeSession(result=3)},
    }

    results = tick(config, sessions_by_building)

    assert results == {"b1": {"ap-a": 12}, "b2": {"ap-x": 3}}


def test_build_sessions_creates_one_session_per_ap_grouped_by_building():
    building1 = Building(name="b1", ap=[_ap(name="ap-a")])
    building2 = Building(name="b2", ap=[_ap(name="ap-x")])
    config = Config([building1, building2])

    sessions = build_sessions(config, timeout=3)

    assert set(sessions) == {"b1", "b2"}
    assert set(sessions["b1"]) == {"ap-a"}
    session = sessions["b1"]["ap-a"]
    assert isinstance(session, ApSession)
    assert session.ap is building1.ap[0]
    assert session.timeout == 3


def _run_harness():
    config = Config([Building(name="b1", ap=[_ap(name="ap-a")])])
    sessions = {"b1": {"ap-a": _FakeSession()}}
    return config, sessions


def test_run_stops_after_max_ticks_and_calls_on_tick_each_time():
    config, sessions = _run_harness()
    collected = []

    run(
        config,
        sessions,
        interval_s=5.0,
        on_tick=collected.append,
        max_ticks=3,
        now=lambda: 0.0,
        sleep=lambda _s: None,
    )

    assert len(collected) == 3


def test_run_schedules_against_a_fixed_anchor_so_tick_duration_does_not_drift():
    config, sessions = _run_harness()
    clock = {"t": 0.0}
    slept = []

    def on_tick(_results):
        clock["t"] += 2.0  # this tick "took" 2s of wall time

    def sleep(seconds):
        slept.append(seconds)
        clock["t"] += seconds

    run(
        config,
        sessions,
        interval_s=5.0,
        on_tick=on_tick,
        max_ticks=3,
        now=lambda: clock["t"],
        sleep=sleep,
    )

    # Anchored at 0, 5, 10, ...: each 2s of "processing" is compensated by sleeping only 3s,
    # not the full 5s -- a naive sleep(interval_s)-after-tick loop would drift to 0, 7, 14.
    assert slept == [3.0, 3.0]


def test_run_does_not_sleep_negative_when_a_tick_overruns_the_interval():
    config, sessions = _run_harness()
    clock = {"t": 0.0}
    slept = []

    def on_tick(_results):
        clock["t"] += 10.0  # longer than the 5s interval

    def sleep(seconds):
        slept.append(seconds)
        clock["t"] += seconds

    run(
        config,
        sessions,
        interval_s=5.0,
        on_tick=on_tick,
        max_ticks=2,
        now=lambda: clock["t"],
        sleep=sleep,
    )

    assert slept == [0.0]


def _router(name: str, url: str | None = None) -> AccessPoint:
    return AccessPoint.from_json(
        {
            "name": name,
            "url": url or f"http://{name}.example/ubus",
            "username": "collector",
            "password": "collector",
            "ifaces": ["wlan0"],
        }
    )


def test_a_new_router_list_keeps_what_stayed_and_adds_and_drops_the_rest():
    config = Config(
        [
            Building("b1", [_router("r1"), _router("r2")]),
            Building("b2", [_router("r9")]),
        ]
    )
    sessions = build_sessions(config, timeout=3)
    kept_session = sessions["b1"]["r1"]

    config.buildings = [
        Building(
            "b1",
            [
                _router("r1"),
                _router("r2", url="http://moved.example/ubus"),
                _router("r3"),
            ],
        ),
        Building("b3", [_router("r7")]),
    ]
    sync_state(config, sessions, timeout=3)

    assert sessions["b1"]["r1"] is kept_session
    assert sessions["b1"]["r2"].ap.url == "http://moved.example/ubus"
    assert set(sessions["b1"]) == {"r1", "r2", "r3"}
    assert set(sessions) == {"b1", "b3"}
