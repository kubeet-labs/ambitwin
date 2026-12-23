from __future__ import annotations

import enum
import json
import urllib.error
import urllib.request
from typing import TYPE_CHECKING, Any, Protocol

if TYPE_CHECKING:
    from app.config import AccessPoint


class CountSource(Protocol):
    """Anything with a `.connected()`: an `ApSession`, or a test double with no network."""

    def connected(self) -> int: ...


HOSTAPD_CLI = "/usr/sbin/hostapd_cli"
NULL_SESSION: str = "0" * 32


class UbusState(enum.Enum):
    UBUS_STATUS_OK = 0
    UBUS_STATUS_INVALID_ARGUMENT = 1
    UBUS_STATUS_METHOD_NOT_FOUND = 2
    UBUS_STATUS_VERSION_MISMATCH = 3
    UBUS_STATUS_UNKNOWN_ERROR = 4
    UBUS_STATUS_CONNECTION_FAILED = 5
    UBUS_STATUS_PERMISSION_DENIED = 6
    UBUS_STATUS_TIMEOUT = 7
    UBUS_STATUS_NO_DATA = 8
    UBUS_STATUS_ILLEGAL_STATE = 9


class UbusError(RuntimeError):
    """Transport-level failure: the AP never answered, or answered nonsense."""


class UbusStatusError(UbusError):
    """The AP answered, but ubus itself reported a non-OK status."""

    def __init__(self, status: UbusState, detail: str = "") -> None:
        super().__init__(f"ubus status {status.name}{f': {detail}' if detail else ''}")
        self.status = status


def _rpc(url: str, timeout: int, params: list[Any]) -> dict[str, Any]:
    """POST one ubus call, return its payload dict, raise on any failure.

    Every ubus-over-HTTP response wraps its result as `result: [status, payload]` --
    a bare one-element list on failure, carrying no payload at all.
    """
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "call", "params": params}).encode()
    request = urllib.request.Request(  # noqa: S310
        url,
        data=body,
        headers={"content-type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310
            parsed = json.loads(response.read())
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
        raise UbusError(f"{url} unreachable: {error}") from error

    if "error" in parsed:
        raise UbusError(f"{url} returned a JSON-RPC error: {parsed['error']}")

    result = parsed.get("result")
    if not isinstance(result, list) or not result:
        raise UbusError(f"{url} returned an unexpected envelope: {parsed!r}")

    try:
        status = UbusState(result[0])
    except ValueError as error:
        raise UbusError(f"{url} returned unknown ubus status {result[0]!r}") from error

    if status != UbusState.UBUS_STATUS_OK:
        raise UbusStatusError(status)
    return result[1] if len(result) > 1 and isinstance(result[1], dict) else {}


def login(url: str, username: str, password: str, timeout: int) -> str:
    payload = _rpc(
        url,
        timeout,
        [NULL_SESSION, "session", "login", {"username": username, "password": password}],
    )
    token = payload.get("ubus_rpc_session")
    if not isinstance(token, str) or not token:
        raise UbusError(f"{url} login returned no session token")
    return token


def connected_count(url: str, token: str, iface: str, timeout: int) -> int:
    """How many phones `iface` serves, from `hostapd_cli status` run on the router.

    The router counts: `get_clients` and `assoclist` would send every phone's address here.
    """
    call = {"command": HOSTAPD_CLI, "params": ["-i", iface, "status"]}
    payload = _rpc(url, timeout, [token, "file", "exec", call])
    lines = str(payload.get("stdout", "")).splitlines()
    status = dict(line.split("=", 1) for line in lines if "=" in line)
    # One radio reports all its networks, so take the entry named after this interface.
    for key, value in status.items():
        if key.startswith("bss[") and value == iface:
            count = status.get(f"num_sta{key.removeprefix('bss')}", "")
            if count.isdecimal():
                return int(count)
    raise UbusError(f"{url} hostapd_cli gave no count for {iface} (exit {payload.get('code')})")


class ApSession:
    """One AP's session, re-established on demand.

    rpcd expires a session after inactivity, and an expired token is reported as
    permission-denied rather than as an authentication failure -- retrying once on
    that status is the difference between a collector that survives the night and
    one that raises on the first expiry.
    """

    def __init__(self, ap: AccessPoint, timeout: int) -> None:
        self.ap = ap
        self.timeout = timeout
        self._token: str | None = None

    def connected(self) -> int:
        """Phones connected to this router, over all its interfaces."""
        for attempt in (1, 2):
            try:
                token = self._session()
                return sum(
                    connected_count(self.ap.url, token, iface, self.timeout)
                    for iface in self.ap.ifaces
                )
            except UbusStatusError as error:
                if attempt == 2 or error.status != UbusState.UBUS_STATUS_PERMISSION_DENIED:
                    raise
                self._token = None
        raise AssertionError("unreachable")

    def _session(self) -> str:
        if self._token is None:
            self._token = login(self.ap.url, self.ap.username, self.ap.password, self.timeout)
        return self._token
