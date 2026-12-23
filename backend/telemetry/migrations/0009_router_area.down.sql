-- Lossy: areas and per-router counts are gone.
drop table router_counts;
alter table sensors drop constraint sensors_area_key;
alter table sensors drop constraint sensors_area_only_on_routers;
alter table sensors drop column area;
