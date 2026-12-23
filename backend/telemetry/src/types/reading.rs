/// One number for one metric, in one room, at one moment.
#[derive(Debug, Clone, PartialEq)]
pub struct Reading {
    pub building_id: String,
    pub room_id: String,
    pub metric: String,
    pub ts_ms: i64,
    pub value: f64,
}

/// Phones on all of a building's routers at its newest tick.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct ConnectedTotal {
    pub ts_ms: i64,
    pub connected: i64,
}
