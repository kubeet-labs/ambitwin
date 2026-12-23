"""What an OpenWrt router puts on the wire: ubus JSON-RPC envelopes and `hostapd_cli status`.

Shapes follow rpcd's `file.c` and hostapd's `ctrl_iface_ap.c`, not the collector's parser.
"""

from __future__ import annotations

from typing import Any

NULL_SESSION = "00000000000000000000000000000000"
UBUS_OK = 0
UBUS_PERMISSION_DENIED = 6


def envelope(request_id: Any, status: int, payload: dict | None = None) -> dict:
    result: list[Any] = [status] if payload is None else [status, payload]
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def error_envelope(request_id: Any, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": -32000, "message": message}}


def hostapd_status(iface: str, connected: int) -> dict:
    """`hostapd_cli status` run through rpcd's `file exec`: text, with the count the router keeps."""
    lines = (
        "state=ENABLED",
        "phy=phy0",
        "num_sta_non_erp=0",
        f"bss[0]={iface}",
        "bssid[0]=02:00:00:00:00:00",
        "ssid[0]=Ambitwin",
        f"num_sta[0]={connected}",
    )
    return {"code": 0, "stdout": "\n".join(lines) + "\n"}
