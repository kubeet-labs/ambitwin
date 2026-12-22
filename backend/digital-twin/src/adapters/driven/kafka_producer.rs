use std::time::Duration;

use crate::adapters::topics::{
    BUILDING_REGISTRATION_COMPLETED_TOPIC, BUILDING_REGISTRATION_REQUESTED_TOPIC,
};
use crate::domain::{Building, normalize_room_name};
use crate::service::ports::RegistrationEvents;
use async_trait::async_trait;
use rdkafka::ClientConfig;
use rdkafka::admin::{AdminClient, AdminOptions, NewTopic, TopicReplication};
use rdkafka::producer::{FutureProducer, FutureRecord};
use twin_schema::{RegistrationRequest, RegistrationRoom};

// max wait in the local send queue, not the broker ack
const PRODUCE_TIMEOUT: Duration = Duration::from_secs(5);

pub struct KafkaEventProducer {
    producer: FutureProducer,
}

async fn ensure_topics(brokers: &str) -> anyhow::Result<()> {
    let admin: AdminClient<_> = ClientConfig::new()
        .set("bootstrap.servers", brokers)
        .create()?;
    let topics = [
        NewTopic::new(
            BUILDING_REGISTRATION_REQUESTED_TOPIC,
            1,
            TopicReplication::Fixed(1),
        ),
        NewTopic::new(
            BUILDING_REGISTRATION_COMPLETED_TOPIC,
            1,
            TopicReplication::Fixed(1),
        ),
    ];
    for result in admin.create_topics(&topics, &AdminOptions::new()).await? {
        if let Err((topic, code)) = result {
            log::info!("topic {topic} not created ({code:?}); assumed to already exist");
        }
    }
    Ok(())
}

impl KafkaEventProducer {
    pub async fn new(brokers: &str) -> anyhow::Result<Self> {
        ensure_topics(brokers).await?;
        let producer = ClientConfig::new()
            .set("bootstrap.servers", brokers)
            .create()?;
        Ok(Self { producer })
    }
}

#[async_trait]
impl RegistrationEvents for KafkaEventProducer {
    async fn publish_building_registration_request(
        &self,
        building: &Building,
    ) -> anyhow::Result<()> {
        let payload = serde_json::to_string(&RegistrationRequest {
            building_id: Some(building.id.clone()),
            name: building.name.clone(),
            max_temperature: None,
            rooms: building
                .rooms
                .iter()
                .map(|room| RegistrationRoom {
                    id: room.id.clone(),
                    name: normalize_room_name(Some(&room.name), &room.id),
                })
                .collect(),
        })
        .expect("a registration request always serialises");

        self.producer
            .send(
                FutureRecord::to(BUILDING_REGISTRATION_REQUESTED_TOPIC)
                    .key(&building.id)
                    .payload(&payload),
                PRODUCE_TIMEOUT,
            )
            .await
            .map_err(|(e, _)| anyhow::anyhow!(e))?;
        Ok(())
    }
}
