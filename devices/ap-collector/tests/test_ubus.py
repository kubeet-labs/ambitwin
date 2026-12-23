import json

import pytest

from app.config import AccessPoint
from app.ubus import (
    NULL_SESSION,
    ApSession,
    UbusError,
    UbusState,
    UbusStatusError,
    connected_count,
    login,
)

URL = "http://ap-a.example/ubus"


class _FakeResponse:
    def __init__(self, body: bytes):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _ok(payload=None):
    result = [0] if payload is None else [0, payload]
    return json.dumps({"jsonrpc": "2.0", "id": 1, "result": result}).encode()


def _status(code):
    return json.dumps({"jsonrpc": "2.0", "id": 1, "result": [code]}).encode()


def _mock_urlopen(monkeypatch, body: bytes | None = None, raise_error: Exception | None = None):
    captured = {}

    def fake(request, timeout=None):
        captured["request"] = request
        captured["timeout"] = timeout
        if raise_error is not None:
            raise raise_error
        return _FakeResponse(body or b"")

    monkeypatch.setattr("urllib.request.urlopen", fake)
    return captured


def _mock_sequence(monkeypatch, *responses):
    """Each item is either response bytes or an Exception, consumed in call order."""
    calls = []

    def fake(request, timeout=None):
        calls.append(request)
        item = responses[len(calls) - 1]
        if isinstance(item, Exception):
            raise item
        return _FakeResponse(item)

    monkeypatch.setattr("urllib.request.urlopen", fake)
    return calls


def _method_of(request) -> str:
    return json.loads(request.data)["params"][2]


def _ap(**overrides) -> AccessPoint:
    fields = {
        "name": "ap-a",
        "url": URL,
        "username": "collector",
        "password": "collector",
        "ifaces": ["wlan0"],
    }
    fields.update(overrides)
    return AccessPoint(**fields)


def _status_of(*networks: tuple[str, int]) -> bytes:
    """`hostapd_cli status` as rpcd's `file exec` wraps it: one block per network on the radio."""
    lines = ["state=ENABLED", "phy=phy0", "num_sta_non_erp=0"]
    for i, (iface, count) in enumerate(networks):
        lines += [f"bss[{i}]={iface}", f"bssid[{i}]=02:00:00:00:00:0{i}", f"ssid[{i}]=Office"]
        lines.append(f"num_sta[{i}]={count}")
    return _ok({"code": 0, "stdout": "\n".join(lines) + "\n"})


def test_login_returns_token_on_success(monkeypatch):
    _mock_urlopen(monkeypatch, body=_ok({"ubus_rpc_session": "tok123"}))

    token = login(URL, "collector", "collector", timeout=3)

    assert token == "tok123"


def test_login_sends_null_session_and_correct_params(monkeypatch):
    captured = _mock_urlopen(monkeypatch, body=_ok({"ubus_rpc_session": "tok123"}))

    login(URL, "alice", "s3cret", timeout=3)

    request = captured["request"]
    assert request.get_method() == "POST"
    assert request.full_url == URL
    assert captured["timeout"] == 3
    body = json.loads(request.data)
    assert body["method"] == "call"
    assert body["params"] == [
        NULL_SESSION,
        "session",
        "login",
        {"username": "alice", "password": "s3cret"},
    ]


def test_login_wrong_password_raises_permission_denied(monkeypatch):
    _mock_urlopen(monkeypatch, body=_status(UbusState.UBUS_STATUS_PERMISSION_DENIED.value))

    with pytest.raises(UbusStatusError) as exc_info:
        login(URL, "collector", "wrong", timeout=3)

    assert exc_info.value.status == UbusState.UBUS_STATUS_PERMISSION_DENIED


def test_login_missing_token_raises(monkeypatch):
    _mock_urlopen(monkeypatch, body=_ok({}))

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_login_unknown_status_code_raises_ubus_error_not_status_error(monkeypatch):
    _mock_urlopen(monkeypatch, body=_status(99))

    with pytest.raises(UbusError) as exc_info:
        login(URL, "collector", "collector", timeout=3)

    assert not isinstance(exc_info.value, UbusStatusError)


def test_login_top_level_json_rpc_error_raises(monkeypatch):
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "error": {"code": -32000, "message": "boom"}}
    ).encode()
    _mock_urlopen(monkeypatch, body=body)

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_login_malformed_json_raises(monkeypatch):
    _mock_urlopen(monkeypatch, body=b"not json")

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_login_response_with_no_result_or_error_raises(monkeypatch):
    body = json.dumps({"jsonrpc": "2.0", "id": 1}).encode()
    _mock_urlopen(monkeypatch, body=body)

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_login_unreachable_ap_raises(monkeypatch):
    import urllib.error

    _mock_urlopen(monkeypatch, raise_error=urllib.error.URLError("connection refused"))

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_login_timeout_raises(monkeypatch):
    _mock_urlopen(monkeypatch, raise_error=TimeoutError())

    with pytest.raises(UbusError):
        login(URL, "collector", "collector", timeout=3)


def test_connected_count_asks_the_router_for_a_number_and_nothing_else(monkeypatch):
    captured = _mock_urlopen(monkeypatch, body=_status_of(("wlan0", 12)))

    assert connected_count(URL, "tok", "wlan0", timeout=3) == 12
    assert json.loads(captured["request"].data)["params"] == [
        "tok",
        "file",
        "exec",
        {"command": "/usr/sbin/hostapd_cli", "params": ["-i", "wlan0", "status"]},
    ]


def test_connected_count_ignores_the_radios_other_networks(monkeypatch):
    _mock_urlopen(monkeypatch, body=_status_of(("wlan0", 12), ("wlan0-guest", 30)))

    assert connected_count(URL, "tok", "wlan0-guest", timeout=3) == 30


@pytest.mark.parametrize(
    "body",
    [
        _status_of(("wlan1", 12)),
        _ok({"code": 255, "stderr": "Failed to connect to hostapd"}),
        _ok({"code": 0, "stdout": "bss[0]=wlan0\n"}),
        _ok({"code": 0, "stdout": "bss[0]=wlan0\nnum_sta[0]=many\n"}),
        _ok({}),
    ],
    ids=["other-interface", "hostapd-down", "no-count", "not-a-number", "empty"],
)
def test_connected_count_without_a_count_raises_rather_than_reading_zero(monkeypatch, body):
    _mock_urlopen(monkeypatch, body=body)

    with pytest.raises(UbusError):
        connected_count(URL, "tok", "wlan0", timeout=3)


def test_session_logs_in_once_and_reuses_cached_token(monkeypatch):
    calls = _mock_sequence(
        monkeypatch,
        _ok({"ubus_rpc_session": "tok1"}),
        _status_of(("wlan0", 12)),
        _status_of(("wlan0", 13)),
    )
    session = ApSession(_ap(), timeout=3)

    assert [session.connected(), session.connected()] == [12, 13]
    assert sum(1 for c in calls if _method_of(c) == "login") == 1


def test_session_retries_once_on_expired_session(monkeypatch):
    calls = _mock_sequence(
        monkeypatch,
        _ok({"ubus_rpc_session": "tok1"}),
        _status(UbusState.UBUS_STATUS_PERMISSION_DENIED.value),
        _ok({"ubus_rpc_session": "tok2"}),
        _status_of(("wlan0", 12)),
    )
    session = ApSession(_ap(), timeout=3)

    assert session.connected() == 12
    assert sum(1 for c in calls if _method_of(c) == "login") == 2


def test_session_raises_after_second_consecutive_permission_denied(monkeypatch):
    calls = _mock_sequence(
        monkeypatch,
        _ok({"ubus_rpc_session": "tok1"}),
        _status(UbusState.UBUS_STATUS_PERMISSION_DENIED.value),
        _ok({"ubus_rpc_session": "tok2"}),
        _status(UbusState.UBUS_STATUS_PERMISSION_DENIED.value),
    )
    session = ApSession(_ap(), timeout=3)

    with pytest.raises(UbusStatusError):
        session.connected()

    assert len(calls) == 4


def test_session_does_not_retry_on_transport_failure(monkeypatch):
    import urllib.error

    calls = _mock_sequence(
        monkeypatch,
        _ok({"ubus_rpc_session": "tok1"}),
        urllib.error.URLError("connection refused"),
    )
    session = ApSession(_ap(), timeout=3)

    with pytest.raises(UbusError):
        session.connected()

    assert len(calls) == 2


def test_session_adds_up_its_interfaces_even_on_one_radio(monkeypatch):
    radio = _status_of(("wlan0", 12), ("wlan0-guest", 30))
    _mock_sequence(monkeypatch, _ok({"ubus_rpc_session": "tok1"}), radio, radio)
    session = ApSession(_ap(ifaces=["wlan0", "wlan0-guest"]), timeout=3)

    assert session.connected() == 42
