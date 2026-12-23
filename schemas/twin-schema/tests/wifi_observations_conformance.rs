use twin_schema::WifiObservations;

const FIXTURE: &str = include_str!("../../fixtures/wifi-observations.json");

#[test]
fn every_tick_round_trips_through_the_type_unchanged() {
    for case in cases("cases") {
        let tick: WifiObservations = serde_json::from_value(case["body"].clone())
            .unwrap_or_else(|error| panic!("{}: {error}", case["name"]));

        assert_eq!(
            serde_json::to_value(&tick).expect("serialises"),
            case["body"],
            "{}",
            case["name"]
        );
    }
}

#[test]
fn every_tick_the_fixture_accepts_breaks_no_rule() {
    for case in cases("cases") {
        let tick: WifiObservations = serde_json::from_value(case["body"].clone()).expect("parses");

        assert_eq!(tick.problems(), Vec::<String>::new(), "{}", case["name"]);
    }
}

#[test]
fn every_tick_the_fixture_rejects_is_refused_by_the_type_or_its_rules() {
    for case in cases("rejected") {
        let refused = serde_json::from_value::<WifiObservations>(case["body"].clone())
            .map_or(true, |tick| !tick.problems().is_empty());

        assert!(
            refused,
            "{} accepted, but it must be refused: {}",
            case["name"], case["reason"]
        );
    }
}

fn cases(group: &str) -> Vec<serde_json::Value> {
    let fixture: serde_json::Value = serde_json::from_str(FIXTURE).expect("fixture parses");
    fixture[group]
        .as_array()
        .unwrap_or_else(|| panic!("the fixture has a {group} array"))
        .clone()
}
