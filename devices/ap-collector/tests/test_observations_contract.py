"""The tick this collector POSTs is hand-built here and parsed by telemetry in Rust.
`schemas/fixtures/wifi-observations.json` is the only thing holding the two to one shape.
"""

import json
from pathlib import Path

import pytest

from app.observations import observations_batch

_FIXTURES = Path(__file__).resolve().parents[3] / "schemas" / "fixtures"
_FIXTURE = json.loads((_FIXTURES / "wifi-observations.json").read_text())
_CASES = [case for case in _FIXTURE["cases"] if case["producer"] == "ap-collector"]


@pytest.mark.parametrize("case", _CASES, ids=[case["name"] for case in _CASES])
def test_the_batch_is_exactly_the_fixture_body(case):
    body = case["body"]

    batch = observations_batch(
        body["buildingId"], body["tick"], body["connected"], body.get("devicesPerPerson")
    )

    assert batch == body
