begin;

-- Upgrade batas perangkat per token: tepat 2 perangkat aktif.
-- Idempoten: aman dijalankan ulang di Supabase SQL Editor produksi.
-- Baris license_devices dan device_binding_id yang sudah ada TIDAK diubah,
-- sehingga sesi 1-device pengguna aktif tetap berlaku tanpa login ulang.

lock table public.licenses, public.license_devices in access exclusive mode;

-- Lepas slot tunggal 0003 (unique per lisensi) agar perangkat kedua bisa masuk.
alter table public.license_devices
  drop constraint if exists license_devices_license_id_key;

-- Pastikan pasangan (license_id, device_id) tetap unik (sudah ada sejak 0001).
do $$
begin
  if not exists (
    select from pg_catalog.pg_constraint
    where conrelid = 'public.license_devices'::pg_catalog.regclass
      and conname = 'license_devices_license_id_device_id_key'
  ) then
    alter table public.license_devices
      add constraint license_devices_license_id_device_id_key
      unique (license_id, device_id);
  end if;
end
$$;

-- Kuota tepat 2 untuk semua lisensi (lama maupun baru).
alter table public.licenses
  drop constraint if exists licenses_max_devices_check,
  alter column max_devices set default 2;

update public.licenses set max_devices = 2 where max_devices <> 2;

alter table public.licenses
  add constraint licenses_max_devices_check check (max_devices = 2);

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

  -- Baris lisensi terkunci (for update), jadi hitungan perangkat bebas race:
  -- perangkat terdaftar selalu boleh masuk lagi; perangkat baru hanya bila
  -- slot aktif masih di bawah kuota tepat 2.
  if not exists (
    select from public.license_devices
    where license_id = v_license.id and device_id = p_device_id
  ) and (
    select count(*) from public.license_devices where license_id = v_license.id
  ) >= v_license.max_devices then
    raise exception 'device_limit';
  end if;

  insert into public.license_devices as d (license_id, device_id, user_agent, first_seen, last_seen)
  values (v_license.id, p_device_id, p_user_agent, pg_catalog.clock_timestamp(), pg_catalog.clock_timestamp())
  on conflict (license_id, device_id) do update
  set last_seen = excluded.last_seen, user_agent = excluded.user_agent;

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

revoke all on function public.redeem_license(text, text, text, text, text),
  public.reset_license_devices(uuid, text)
  from public, anon, authenticated;

grant execute on function public.redeem_license(text, text, text, text, text),
  public.reset_license_devices(uuid, text)
  to service_role;

commit;
