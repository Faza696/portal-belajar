begin;

-- Pause license writes and redemptions until the existing associations are reduced.
lock table public.licenses, public.license_devices in access exclusive mode;

with ranked_devices as (
  select id, row_number() over (partition by license_id order by first_seen, id) as position
  from public.license_devices
)
delete from public.license_devices as d
using ranked_devices as r
where d.id = r.id and r.position > 1;

update public.licenses set max_devices = 1 where max_devices <> 1;

alter table public.licenses
  drop constraint licenses_max_devices_check,
  alter column max_devices set default 1,
  add constraint licenses_max_devices_check check (max_devices = 1),
  add column device_binding_id uuid;

-- Existing licenses keep a null binding until reset so the retained device stays signed in.
alter table public.licenses
  alter column device_binding_id set default pg_catalog.gen_random_uuid();

alter table public.license_devices
  add constraint license_devices_license_id_key unique (license_id);

create or replace function public.redeem_license(
  p_site text, p_email text, p_code text, p_device_id text, p_user_agent text
)
returns jsonb
language plpgsql
security invoker
set search_path = ''
as $$
declare
  v_license public.licenses;
begin
  select l.* into v_license
  from public.licenses as l
  join public.products as p on p.id = l.product_id
  where p.site = p_site and pg_catalog.lower(l.email) = pg_catalog.lower(pg_catalog.btrim(p_email))
    and pg_catalog.translate(pg_catalog.upper(l.code), ' -', '') =
      pg_catalog.translate(pg_catalog.upper(p_code), ' -', '')
  for update of l;

  if not found or v_license.status <> 'active'
    or v_license.expires_at <= pg_catalog.clock_timestamp() then
    raise exception 'invalid_license';
  end if;

  insert into public.license_devices as d (license_id, device_id, user_agent, first_seen, last_seen)
  values (v_license.id, p_device_id, p_user_agent, pg_catalog.clock_timestamp(), pg_catalog.clock_timestamp())
  on conflict (license_id) do update
  set last_seen = excluded.last_seen, user_agent = excluded.user_agent
  where d.device_id = excluded.device_id;
  if not found then
    raise exception 'device_limit';
  end if;

  return pg_catalog.to_jsonb(v_license);
end;
$$;

create or replace function public.reset_license_devices(p_license_id uuid, p_site text)
returns boolean
language plpgsql
security invoker
set search_path = ''
as $$
begin
  update public.licenses as l
  set device_binding_id = pg_catalog.gen_random_uuid()
  from public.products as p
  where l.id = p_license_id and l.product_id = p.id and p.site = p_site;
  if not found then
    return false;
  end if;

  delete from public.license_devices where license_id = p_license_id;
  return true;
end;
$$;

commit;
