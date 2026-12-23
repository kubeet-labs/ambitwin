# telemetry

Rust / Axum / Postgres+Timescale / Kafka / Redis. Ingests sensor readings, owns thresholds,
sensors and device actions, fans out to dashboard and raises alerts. Routes `/telemetry/*`
gated at the edge; `/telemetry/ingest`, `/telemetry/collector` and `/telemetry/observations` ungated and
HMAC-verified in-service.
Docs: [docs/architecture/telemetry-architecture.qd](https://github.com/kubeet-labs/ambitwin-docs/blob/master/docs/architecture/telemetry-architecture.qd),
[docs/design/telemetry-storage.qd](https://github.com/kubeet-labs/ambitwin-docs/blob/master/docs/design/telemetry-storage.qd).

## Layout

Hexagon + microkernel, enforced by `tests/architecture.rs` — read it before restructuring.

| Path | Holds | Must not import |
|---|---|---|
| `src/types/` | Plain shapes: reading, sensor, threshold, plugin specs, errors. | anything else in the crate, any IO crate |
| `src/kernel/` | Use cases: `ingest`, `observations`, `readings`, `thresholds`, `sensors`, `actions`, `registration`, `simulation`, `authz`, `registry` + `ports.rs`. | `crate::plugins`, `crate::adapters`, IO crates |
| `src/plugins/` | One file per metric: `temperature`, `people_count`, `co2`, `indoor_aqi`, `humidity`, `device_count`. | `crate::kernel`, `crate::adapters`, IO crates, **any sibling plugin** |
| `src/adapters/` | Postgres, Kafka, Redis fanout, twin directory, simulators, threshold cache, ingest auth, HTTP API. | — |

IO crates the core may never name: `sqlx`, `redis`, `rdkafka`, `axum`, `reqwest`, `prometheus`.

## Invariants

**A building tick is one message end to end.** `/telemetry/ingest` accepts **only** a batch
`{buildingId, readings[]}`; a lone device sends one reading in the array. All-or-nothing:
one bad reading rejects the whole batch, an empty batch is rejected, and a batch over
`MAX_BATCH_READINGS` (500) is rejected before any work. The batch's `buildingId` is stamped
onto every reading; a reading naming another building is rejected.

**One route, not two.** The edge ungates the exact path `/telemetry/ingest`, so a `/batch`
sub-path would 401 for gateways.

**`buildingId` rides on the batch, never on a reading.** aq-simulator (Python) and
sensor-simulator (TypeScript) build this body by hand, and `kernel/observations.rs` builds the
device-count case from a Wi-Fi tick; no Rust type describes it, so `schemas/fixtures/ingest-batch.json`
pins it — `tests/api.rs` posts every case and every rejection. A reading naming another
building is still refused; producers just stop sending the field that could disagree.

**One envelope per tick** on `telemetry_schema::RAW_CHANNEL`, shape
`telemetry_schema::TelemetryEnvelope` — never a hand-rolled `json!`. Channel names come from
`filtered_channel` / `RAW_CHANNEL`, topics from `adapters/topics.rs` (re-exported
`twin_schema` / `telemetry_schema` constants).

**A sensor is a device, not a metric.** `sensor_type` holds a device kind from
`plugins::devices()`; a router reports `total_device_count` and `ratio_device_count`; the `air_quality` station reports `co2`, `indoor_aqi` and `humidity`, one reading each. Every metric
belongs to exactly one device — `DeviceCatalog::new` refuses to start otherwise. Served on
`GET /devices`, kept out of `/contracts` because dashboard parses that shape too. A sensor's
actions are the union of its device's metrics' actions.

**Adding a metric = a plugin file plus its line in `plugins::all()` and a device in
`plugins::devices()`.** A plugin with a limit also
joins `telemetry_schema::ALERTABLE_METRICS` (test-enforced) — that is its delivery path in
notification. A plugin is data: a `MetricDescriptor` (`key`, `label`, `interface_name`, `unit`, `aggregation`,
`value_kind`, `limit: LimitSpec`) in one generic `Metric` (`types/plugin.rs`), plus optional
`actions`; `PluginRegistry::new` rejects two plugins sharing a key. Plugins never import each other. `/contracts` serves what the registry holds, and dashboard parses that
same `telemetry_schema` definition, so a rename is a compile error rather than an empty
catalog at runtime.

**Every breach in a tick raises its own alert** to the `alerts` Kafka topic
(`telemetry_schema::{ALERTS_TOPIC, AlertEvent}`). Fan-out to dashboard stays on Redis.
A reading is one metric and one number, so `validate_reading` checks every reading the same
way (`buildingId`, `roomId`, `timestamp`, `value`) and refuses any other key. A limit is
`{"min"?, "max"?}`; a room's end wins over the building's one end at a time, and a reading
breaches at most once (above `max` is checked before below `min`).
Each alert carries the building and room names from the registration projection
(`BuildingStore::names_of`, cached by `CachedBuildings`); an unregistered room is named by its id.

**Ingest auth is device-facing and separate from the gateway JWT**
(`adapters/ingest_auth.rs`): `x-signature`, lowercase-hex SHA-256 HMAC over the body, secret
≥32 bytes, constant-time compare, body capped at 1 MiB. Signatures are pinned to
`schemas/fixtures/internal-signature.json`, the same golden vectors ap-collector asserts —
changing the scheme breaks both sides at once, by design. The Go services' internal signature is a different scheme.

**A Wi-Fi tick is checked, counted, then dropped.** `POST /telemetry/observations` parses
`twin_schema::WifiObservations`, refuses unknown fields and anything `problems()` names (`400`,
nothing stored), stores each known router's count in `router_counts` (by sensor id, so a renamed
`area` keeps its history; kept 14 days), then adds the routers' counts up per room into `total_device_count` /
`ratio_device_count` through `Ingest` (a router that answered with nobody connected is `0`, one that
failed is absent and reports nothing). Same signature check as ingest. No phone identity arrives, so
a phone still listed by the router it left counts twice until that router drops it.

**Room thresholds are written as a batch.** `PATCH /thresholds/{sensorType}/buildings/{id}/rooms`
takes `{roomId: {"max": n}}` and validates every entry before writing any, so one bad end rejects
the set. The per-room route stays for single edits. This mirrors ingest: the operation that
naturally arrives as a set is accepted as a set, all-or-nothing. The writes are still one upsert
per room — `ThresholdStore` has no transactional bulk write, and a retry converges.

**Sensors are written as a batch.** `POST /sensors/buildings/{id}` takes `{create, update,
delete}`, validates every item before writing, returns `422` with per-item `{ref, field,
message}` and writes nothing if any item is bad, else applies all in one transaction. Ids are server-generated UUIDs;
`room_id` null = outdoors. Positions live in digital-twin, never here. Actions find the
device by `(building_id, sensor_id)` — never by room, or an outdoor or moved sensor is
unreachable. A router must name the `area` it covers, unique in its building; no other device has one.

**Simulators are told what to simulate at start, and only then.** `PUT /simulation/buildings/{id}`
reads the building's sensors and sends each simulator in `SIMULATORS` the ones whose kind it
claims (body: `schemas/fixtures/simulation-start.json`). Every simulator is told, even with an
empty list — empty means stop, so a removed sensor stops being simulated. Kinds no simulator
claims, and outdoor sensors, are never sent; a router always is, without its room. Calls run concurrently with a 5 s timeout, all
are tried, then any failure is `502`. `Simulation::new` refuses a kind that is not a device, or
one claimed twice (doubled readings). No simulator configured → `404`. The body never
carries coordinates: positions are digital-twin's, not telemetry's.

**Registration**: telemetry consumes `building-registration-requested` and answers
`building-registration-completed` (both from `twin_schema`). `maxTemperature` is read here
but never sent by twin, which syncs thresholds over HTTP — keep the field optional, don't
delete it. Only an invalid request is answered `failed` (twin then deletes the upload); a
store error is retried, never answered — so anything Postgres would refuse (NUL) is validated first.

## Tests

```bash
just test telemetry               # unit, in-module #[cfg(test)]
just test telemetry-integration   # tests/*.rs against a throwaway TimescaleDB, composed
```

`tests/` covers `api`, `persistence`, `fanout`, `alerts`, `registration`, `architecture`.
Migrations live in `migrations/`. The test Postgres runs with `timescaledb.max_background_workers=0`:
policy jobs would start in each fresh database mid-migration and deadlock with it, so a test
that needs the hourly rollup calls `refresh_continuous_aggregate` itself.

**Device keys are derived, never stored.** A building's key is `HMAC(TELEMETRY_DEVICE_MASTER_KEY,
"{buildingId}:{epoch}")`; `buildings.device_key_epoch` is the only state, bumped by
`POST /device-keys/buildings/{id}` to revoke. Read uncached, so a rotation holds on every replica.
`TELEMETRY_INGEST_SECRET` is the optional shared key that signs for any building — dev only.

**A building's connected devices are summed here, never by a client.** `Readings::connected_total`
sums `router_counts` at the building's newest tick, every router, in a room or not
(`GET /connected-devices/buildings/{id}`). The per-room metrics leave out a router with no room.
