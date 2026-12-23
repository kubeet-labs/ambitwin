use crate::kernel::ingest::{Ingest, MAX_BATCH_READINGS};
use crate::kernel::ports::{ReadingStore, SensorStore};
use crate::kernel::sensors::ROUTER;
use crate::types::error::DomainError;
use crate::types::sensor::Sensor;
use serde_json::{Value, json};
use std::collections::{BTreeMap, HashMap};
use std::sync::Arc;
use twin_schema::WifiObservations;

pub const TOTAL_DEVICE_COUNT: &str = "total_device_count";
const RATIO_DEVICE_COUNT: &str = "ratio_device_count";

/// Checks a building's Wi-Fi tick, keeps each router's count and adds them up per room.
pub struct Observations {
    pub sensors: Arc<dyn SensorStore>,
    pub readings: Arc<dyn ReadingStore>,
    pub ingest: Arc<Ingest>,
}

impl Observations {
    pub async fn accept(&self, body: &[u8]) -> Result<(), DomainError> {
        let tick: WifiObservations = serde_json::from_slice(body)
            .map_err(|error| DomainError::Validation(format!("wifi observations: {error}.")))?;
        let problems = tick.problems();
        if !problems.is_empty() {
            return Err(DomainError::Validation(problems.join(" ")));
        }
        let sensors = self.sensors.by_building(&tick.building_id).await?;
        let counted = router_counts(&tick, &sensors);
        if !counted.is_empty() {
            self.readings
                .insert_router_counts(&tick.building_id, tick.tick as i64, &counted)
                .await?;
        }
        // a big building has more rooms than one batch may carry
        for batch in room_readings(&tick, &sensors).chunks(MAX_BATCH_READINGS) {
            self.ingest.accept(&tick.building_id, batch).await?;
        }
        Ok(())
    }
}

/// The tick's counts of this building's own routers; an id it does not know is dropped.
fn router_counts<'a>(tick: &WifiObservations, sensors: &'a [Sensor]) -> Vec<(&'a str, u32)> {
    sensors
        .iter()
        .filter(|sensor| sensor.sensor_type == ROUTER)
        .filter_map(|sensor| {
            let connected = tick.connected.get(&sensor.sensor_id)?;
            Some((sensor.sensor_id.as_str(), *connected))
        })
        .collect()
}

/// Phones per router room, as readings. A phone still listed by the router it left counts twice.
fn room_readings(tick: &WifiObservations, sensors: &[Sensor]) -> Vec<Value> {
    let rooms: HashMap<&str, &str> = sensors
        .iter()
        .filter(|sensor| sensor.sensor_type == ROUTER)
        .filter_map(|sensor| Some((sensor.sensor_id.as_str(), sensor.room_id.as_deref()?)))
        .collect();

    let mut counts: BTreeMap<&str, u64> = BTreeMap::new();
    for (router, connected) in &tick.connected {
        if let Some(&room) = rooms.get(router.as_str()) {
            *counts.entry(room).or_default() += u64::from(*connected);
        }
    }

    let reading = |metric: &str, room: &str, value: u64| json!({ "type": metric, "roomId": room, "timestamp": tick.tick, "value": value });
    let mut readings: Vec<Value> = counts
        .iter()
        .map(|(room, count)| reading(TOTAL_DEVICE_COUNT, room, *count))
        .collect();
    if let Some(factor) = tick.devices_per_person {
        // Rounds up: flooring 0.4 of a person would report an occupied room as empty.
        readings.extend(counts.iter().map(|(room, count)| {
            reading(
                RATIO_DEVICE_COUNT,
                room,
                (*count as f64 / factor).ceil() as u64,
            )
        }));
    }
    readings
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::kernel::fakes::{FakeReadings, FakeSensors, fake_ingest};

    const FIXTURE: &str = include_str!("../../../../schemas/fixtures/wifi-observations.json");

    fn cases(group: &str) -> Vec<Value> {
        let fixture: Value = serde_json::from_str(FIXTURE).expect("fixture parses");
        fixture[group].as_array().expect("fixture group").clone()
    }

    struct Harness {
        readings: Arc<FakeReadings>,
        observations: Observations,
    }

    fn harness_with(sensors: FakeSensors, readings: FakeReadings) -> Harness {
        let readings = Arc::new(readings);
        let ingest = fake_ingest(&[TOTAL_DEVICE_COUNT, RATIO_DEVICE_COUNT], readings.clone());
        let observations = Observations {
            sensors: Arc::new(sensors) as Arc<dyn SensorStore>,
            readings: readings.clone(),
            ingest: Arc::new(ingest),
        };
        Harness {
            readings,
            observations,
        }
    }

    fn harness(sensors: &[(&str, &str, Option<&str>)]) -> Harness {
        harness_with(building(sensors), FakeReadings::default())
    }

    /// Sensors of building b1, as (sensorId, sensorType, roomId).
    fn building(sensors: &[(&str, &str, Option<&str>)]) -> FakeSensors {
        let registered = sensors
            .iter()
            .map(|(id, kind, room)| Sensor {
                building_id: "b1".to_owned(),
                room_id: room.map(str::to_owned),
                sensor_id: (*id).to_owned(),
                name: (*id).to_owned(),
                sensor_type: (*kind).to_owned(),
                area: (*kind == ROUTER).then(|| (*id).to_owned()),
                driver: None,
                endpoint: None,
            })
            .collect();
        FakeSensors {
            registered: std::sync::Mutex::new(registered),
            ..Default::default()
        }
    }

    fn tick(connected: &[(&str, u32)], factor: Option<f64>) -> Vec<u8> {
        let tick = WifiObservations {
            building_id: "b1".to_owned(),
            tick: 1_761_300_000_000,
            connected: connected
                .iter()
                .map(|(router, count)| ((*router).to_owned(), *count))
                .collect(),
            devices_per_person: factor,
        };
        serde_json::to_vec(&tick).unwrap()
    }

    /// What reached the reading store, as (metric, room, value).
    fn stored(h: &Harness) -> Vec<(String, String, f64)> {
        let mut stored: Vec<_> = h
            .readings
            .inserted
            .lock()
            .unwrap()
            .iter()
            .map(|r| (r.metric.clone(), r.room_id.clone(), r.value))
            .collect();
        stored.sort_by(|a, b| a.partial_cmp(b).unwrap());
        stored
    }

    fn total(room: &str, value: f64) -> (String, String, f64) {
        (TOTAL_DEVICE_COUNT.to_owned(), room.to_owned(), value)
    }

    fn ratio(room: &str, value: f64) -> (String, String, f64) {
        (RATIO_DEVICE_COUNT.to_owned(), room.to_owned(), value)
    }

    #[tokio::test]
    async fn every_tick_the_fixture_accepts_is_accepted() {
        let h = harness(&[]);

        for case in cases("cases") {
            let body = case["body"].to_string();
            h.observations
                .accept(body.as_bytes())
                .await
                .unwrap_or_else(|error| panic!("{}: {error:?}", case["name"]));
        }
    }

    #[tokio::test]
    async fn every_tick_the_fixture_rejects_is_refused() {
        let h = harness(&[]);

        for case in cases("rejected") {
            let refused = h
                .observations
                .accept(case["body"].to_string().as_bytes())
                .await;

            assert!(
                matches!(refused, Err(DomainError::Validation(_))),
                "{}: {refused:?}",
                case["name"]
            );
        }
    }

    #[tokio::test]
    async fn a_body_that_is_not_json_is_a_validation_error() {
        let h = harness(&[]);

        let refused = h.observations.accept(b"not json").await;

        assert!(matches!(refused, Err(DomainError::Validation(_))));
    }

    #[tokio::test]
    async fn each_routers_count_lands_in_its_room() {
        let h = harness(&[("r1", ROUTER, Some("lobby")), ("r2", ROUTER, Some("hall"))]);

        h.observations
            .accept(&tick(&[("r1", 3), ("r2", 7)], None))
            .await
            .unwrap();

        assert_eq!(stored(&h), vec![total("hall", 7.0), total("lobby", 3.0)]);
    }

    #[tokio::test]
    async fn each_known_router_keeps_its_own_count_even_when_two_share_a_room() {
        let h = harness(&[
            ("r1", ROUTER, Some("lobby")),
            ("r2", ROUTER, Some("lobby")),
            ("out", ROUTER, None),
            ("t1", "thermometer", Some("lobby")),
        ]);

        let body = tick(
            &[("r1", 3), ("r2", 0), ("out", 5), ("t1", 1), ("nowhere", 1)],
            None,
        );
        h.observations.accept(&body).await.unwrap();

        let row = |router: &str, connected| {
            let (building, router) = ("b1".to_owned(), router.to_owned());
            (building, router, 1_761_300_000_000, connected)
        };
        assert_eq!(
            *h.readings.router_counts.lock().unwrap(),
            vec![row("r1", 3), row("r2", 0), row("out", 5)]
        );
    }

    #[tokio::test]
    async fn two_routers_in_one_room_add_up() {
        let h = harness(&[("r1", ROUTER, Some("lobby")), ("r2", ROUTER, Some("lobby"))]);

        h.observations
            .accept(&tick(&[("r1", 3), ("r2", 7)], None))
            .await
            .unwrap();

        assert_eq!(stored(&h), vec![total("lobby", 10.0)]);
    }

    // A failed router's room was not measured: a zero there would read as a fresh empty room.
    #[tokio::test]
    async fn an_answered_empty_room_reports_zero_and_a_failed_routers_room_reports_nothing() {
        let h = harness(&[("r1", ROUTER, Some("lobby")), ("r2", ROUTER, Some("hall"))]);

        h.observations
            .accept(&tick(&[("r1", 0)], None))
            .await
            .unwrap();

        assert_eq!(stored(&h), vec![total("lobby", 0.0)]);
    }

    #[tokio::test]
    async fn an_outdoor_unknown_or_non_router_sensor_is_not_counted() {
        let h = harness(&[
            ("r1", ROUTER, Some("lobby")),
            ("out", ROUTER, None),
            ("t1", "thermometer", Some("hall")),
        ]);

        let body = tick(&[("r1", 0), ("out", 1), ("nowhere", 1), ("t1", 1)], None);
        h.observations.accept(&body).await.unwrap();

        assert_eq!(stored(&h), vec![total("lobby", 0.0)]);
    }

    #[tokio::test]
    async fn a_site_factor_adds_a_people_estimate_rounded_up() {
        let h = harness(&[("r1", ROUTER, Some("lobby")), ("r2", ROUTER, Some("hall"))]);

        h.observations
            .accept(&tick(&[("r1", 3), ("r2", 0)], Some(2.5)))
            .await
            .unwrap();

        assert_eq!(
            stored(&h),
            vec![
                ratio("hall", 0.0),
                ratio("lobby", 2.0),
                total("hall", 0.0),
                total("lobby", 3.0),
            ]
        );
    }

    // aq-simulator and sensor-simulator build the same batch by hand; the fixture holds all three.
    #[test]
    fn the_counts_match_the_batch_the_ingest_fixture_pins() {
        let fixture: Value = serde_json::from_str(include_str!(
            "../../../../schemas/fixtures/ingest-batch.json"
        ))
        .unwrap();
        let pinned = fixture["cases"]
            .as_array()
            .unwrap()
            .iter()
            .find(|case| case["producer"] == "telemetry")
            .expect("a case telemetry produces");
        let readings = pinned["body"]["readings"].as_array().unwrap();
        let room = readings[0]["roomId"].as_str().unwrap();
        let tick: WifiObservations = serde_json::from_value(json!({
            "buildingId": pinned["body"]["buildingId"],
            "tick": readings[0]["timestamp"],
            "connected": { "r1": 47 },
            "devicesPerPerson": 2.0,
        }))
        .unwrap();
        let routers = building(&[("r1", ROUTER, Some(room))])
            .registered
            .into_inner()
            .unwrap();

        assert_eq!(&room_readings(&tick, &routers), readings);
    }

    #[tokio::test]
    async fn a_count_is_stamped_with_the_tick_and_its_building() {
        let h = harness(&[("r1", ROUTER, Some("lobby"))]);

        h.observations
            .accept(&tick(&[("r1", 1)], None))
            .await
            .unwrap();

        let inserted = h.readings.inserted.lock().unwrap();
        assert_eq!(inserted.len(), 1);
        assert_eq!(inserted[0].building_id, "b1");
        assert_eq!(inserted[0].ts_ms, 1_761_300_000_000);
    }

    #[tokio::test]
    async fn a_building_with_no_router_in_a_room_stores_nothing() {
        let h = harness(&[]);

        h.observations
            .accept(&tick(&[("r1", 1)], None))
            .await
            .unwrap();

        assert!(stored(&h).is_empty());
    }

    #[tokio::test]
    async fn a_count_that_cannot_be_stored_is_an_error() {
        for (sensors, readings) in [
            (
                FakeSensors {
                    refuse: true,
                    ..Default::default()
                },
                FakeReadings::default(),
            ),
            (
                building(&[("r1", ROUTER, Some("lobby"))]),
                FakeReadings {
                    refuse: true,
                    ..Default::default()
                },
            ),
        ] {
            let h = harness_with(sensors, readings);

            let refused = h.observations.accept(&tick(&[("r1", 0)], None)).await;

            assert!(
                matches!(refused, Err(DomainError::Internal(_))),
                "{refused:?}"
            );
        }
    }

    #[tokio::test]
    async fn a_building_with_more_rooms_than_one_batch_holds_is_still_counted() {
        let rooms = MAX_BATCH_READINGS + 1;
        let ids: Vec<(String, String)> = (0..rooms)
            .map(|n| (format!("ap{n}"), format!("room{n}")))
            .collect();
        let sensors: Vec<(&str, &str, Option<&str>)> = ids
            .iter()
            .map(|(router, room)| (router.as_str(), ROUTER, Some(room.as_str())))
            .collect();
        let connected: Vec<(&str, u32)> =
            ids.iter().map(|(router, _)| (router.as_str(), 0)).collect();
        let h = harness(&sensors);

        h.observations
            .accept(&tick(&connected, None))
            .await
            .unwrap();

        assert_eq!(stored(&h).len(), rooms);
    }
}
