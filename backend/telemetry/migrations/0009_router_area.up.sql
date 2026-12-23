-- A router names the area it covers; an existing one starts from its own name, numbered when taken.
alter table sensors add column area text;

do $$
declare
  router record;
  label  text;
  n      integer;
begin
  for router in
    select building_id, sensor_id, name from sensors
    where sensor_type = 'router' order by created_at, sensor_id
  loop
    label := router.name;
    n := 1;
    while exists (select 1 from sensors where building_id = router.building_id and area = label) loop
      n := n + 1;
      label := router.name || ' ' || n;
    end loop;
    update sensors set area = label where sensor_id = router.sensor_id;
  end loop;
end $$;

alter table sensors add constraint sensors_area_only_on_routers
  check ((sensor_type = 'router') = (area is not null));
-- Checked at commit, so one batch can swap two areas.
alter table sensors add constraint sensors_area_key
  unique (building_id, area) deferrable initially deferred;

-- Keyed by router, not by area: a renamed area keeps its history.
create table router_counts (
  building_id text not null,
  sensor_id   text not null,
  ts          timestamptz not null,
  connected   bigint not null,
  primary key (building_id, ts, sensor_id)
);
select create_hypertable('router_counts', by_range('ts'));
select add_retention_policy('router_counts', interval '14 days');
