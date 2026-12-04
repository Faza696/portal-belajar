-- Use a fresh, disposable database named portal_migration_test with the
-- Supabase storage schema and roles installed, then drop the database after the run.
-- psql -X -d portal_migration_test -f supabase/tests/single_device_migration.sql
\set ON_ERROR_STOP on

do $test$
begin
  if current_database() <> 'portal_migration_test'
    or to_regclass('public.products') is not null
    or to_regclass('public.licenses') is not null
    or to_regclass('public.license_devices') is not null then
    raise exception 'Use a fresh disposable database named portal_migration_test';
  end if;
end;
$test$;

\ir ../migrations/0001_init.sql
\ir ../migrations/0002_admin_order_stats.sql

begin;
set local role service_role;

insert into public.licenses (id, product_id, email, code)
select '00000000-0000-0000-0000-000000000010', id, 'migration@example.test', 'ST-MIGRATION'
from public.products where site = 'statistika';

-- The later device has the lowest UUID overall. Of the two earliest devices,
-- the higher UUID was inserted first and has the older last_seen timestamp.
insert into public.license_devices (id, license_id, device_id, first_seen, last_seen)
values
  ('00000000-0000-0000-0000-000000000003', '00000000-0000-0000-0000-000000000010',
    'tied', '2025-01-01T00:00:00Z', '2025-01-01T00:00:00Z'),
  ('00000000-0000-0000-0000-000000000002', '00000000-0000-0000-0000-000000000010',
    'retained', '2025-01-01T00:00:00Z', '2025-01-03T00:00:00Z'),
  ('00000000-0000-0000-0000-000000000001', '00000000-0000-0000-0000-000000000010',
    'later', '2025-01-02T00:00:00Z', '2025-01-02T00:00:00Z');
commit;

\ir ../migrations/0003_single_device_licenses.sql

begin;
set local role service_role;

do $test$
declare
  v_license_id constant uuid := '00000000-0000-0000-0000-000000000010';
  v_license public.licenses;
  v_devices text[];
  v_rejected_device text;
  v_binding uuid;
begin
  select * into strict v_license from public.licenses where id = v_license_id;
  if v_license.max_devices <> 1 or v_license.device_binding_id is not null then
    raise exception 'Legacy license must have one device limit and keep a null binding';
  end if;

  select array_agg(device_id) into v_devices
  from public.license_devices where license_id = v_license_id;
  if v_devices is distinct from array['retained'] or not exists (
    select from public.license_devices where license_id = v_license_id
      and id = '00000000-0000-0000-0000-000000000002'
      and first_seen = '2025-01-01T00:00:00Z' and last_seen = '2025-01-03T00:00:00Z'
  ) then
    raise exception 'Migration did not retain the earliest device with the lower tied UUID';
  end if;

  v_license := jsonb_populate_record(null::public.licenses,
    public.redeem_license('statistika', 'migration@example.test', 'ST-MIGRATION', 'retained', 'returning agent'));
  if v_license.id is distinct from v_license_id or v_license.device_binding_id is not null or not exists (
    select from public.license_devices where license_id = v_license_id and device_id = 'retained'
      and user_agent = 'returning agent' and last_seen > '2025-01-03T00:00:00Z'
  ) then
    raise exception 'Retained device could not redeem and refresh its original association';
  end if;

  foreach v_rejected_device in array array['tied', 'later'] loop
    begin
      perform public.redeem_license('statistika', 'migration@example.test', 'ST-MIGRATION', v_rejected_device, null);
      raise exception 'Expected device_limit for %', v_rejected_device;
    exception when raise_exception then
      if sqlerrm <> 'device_limit' then raise; end if;
    end;
  end loop;

  if public.reset_license_devices(v_license_id, 'statistika') is distinct from true then
    raise exception 'Reset failed for a migrated license';
  end if;
  select device_binding_id into strict v_binding from public.licenses where id = v_license_id;
  if v_binding is null or exists (select from public.license_devices where license_id = v_license_id) then
    raise exception 'Reset failed to set a binding UUID and remove the retained device';
  end if;

  v_license := jsonb_populate_record(null::public.licenses,
    public.redeem_license('statistika', 'migration@example.test', 'ST-MIGRATION', 'replacement', null));
  select array_agg(device_id) into v_devices
  from public.license_devices where license_id = v_license_id;
  if v_license.id is distinct from v_license_id or v_license.device_binding_id is distinct from v_binding
    or v_devices is distinct from array['replacement'] then
    raise exception 'Replacement device did not claim the reset license';
  end if;
end;
$test$;

rollback;
