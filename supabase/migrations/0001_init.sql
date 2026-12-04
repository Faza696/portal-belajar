begin;

create extension if not exists pgcrypto;

create table public.products (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  site text unique not null check (site in ('statistika','umum')),
  name text not null,
  price_idr integer not null check (price_idr >= 0),
  code_prefix text not null,
  is_active boolean not null default true,
  created_at timestamptz not null default now()
);

create table public.orders (
  id uuid primary key default gen_random_uuid(),
  public_id text unique not null,
  product_id uuid not null references public.products(id),
  email text not null,
  full_name text not null,
  whatsapp text,
  amount_idr integer not null check (amount_idr >= 0),
  proof_path text unique,
  idempotency_key uuid unique not null,
  transaction_reference text unique,
  status text not null default 'pending' check (status in ('pending','approved','rejected')),
  reject_reason text,
  payment_method text not null default 'manual_qris',
  ip text,
  user_agent text,
  created_at timestamptz not null default now(),
  reviewed_at timestamptz
);
create index orders_status_created_idx on public.orders (status, created_at desc);
create index orders_email_idx on public.orders (lower(email));

create table public.licenses (
  id uuid primary key default gen_random_uuid(),
  order_id uuid unique references public.orders(id) on delete set null,
  product_id uuid not null references public.products(id),
  email text not null,
  code text unique not null,
  status text not null default 'active' check (status in ('active','revoked')),
  max_devices integer not null default 3 check (max_devices > 0),
  expires_at timestamptz,
  note text,
  email_sent_at timestamptz,
  resend_count integer not null default 0 check (resend_count >= 0),
  full_name text,
  created_at timestamptz not null default now()
);
create index licenses_email_idx on public.licenses (lower(email));

create table public.license_devices (
  id uuid primary key default gen_random_uuid(),
  license_id uuid not null references public.licenses(id) on delete cascade,
  device_id text not null,
  user_agent text,
  first_seen timestamptz not null default now(),
  last_seen timestamptz not null default now(),
  unique (license_id, device_id)
);

create table public.rate_events (
  id bigserial primary key,
  kind text not null,          -- 'order' | 'redeem' | 'admin_login' | 'resend' | 'status'
  key text not null,           -- IP atau ID lisensi
  created_at timestamptz not null default now()
);
create index rate_events_idx on public.rate_events (kind, key, created_at desc);

alter table public.products enable row level security;
alter table public.orders enable row level security;
alter table public.licenses enable row level security;
alter table public.license_devices enable row level security;
alter table public.rate_events enable row level security;
-- Sengaja TANPA policy: anon/authenticated tidak bisa membaca apa pun.
-- Semua akses lewat server dengan service role key.

insert into public.products (slug, site, name, price_idr, code_prefix) values
  ('paket-statistika', 'statistika', 'Paket Statistika (Kalkulus I, Aljabar Linier, MSP)', 2000, 'ST'),
  ('paket-umum', 'umum', 'Paket Mata Kuliah Umum', 2000, 'UM');

create index orders_pending_email_idx on public.orders (product_id, lower(email), created_at desc)
  where status = 'pending';
create index orders_proofs_due_idx on public.orders (product_id, reviewed_at)
  where proof_path is not null and status in ('approved', 'rejected');
create unique index licenses_normalized_code_idx on public.licenses (translate(upper(code), ' -', ''));

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('payment-proofs', 'payment-proofs', false, 5242880, array['image/webp'])
on conflict (id) do update
  set public = excluded.public,
      file_size_limit = excluded.file_size_limit,
      allowed_mime_types = excluded.allowed_mime_types;

-- Explicit grants work with or without Supabase's default Data API grants.
revoke all on public.products, public.orders, public.licenses, public.license_devices, public.rate_events
  from public, anon, authenticated;
revoke all on sequence public.rate_events_id_seq from public, anon, authenticated;
grant select on public.products to service_role;
grant select, insert, update on public.orders, public.licenses to service_role;
grant select, insert, update, delete on public.license_devices to service_role;
grant select, insert, delete on public.rate_events to service_role;
grant usage on sequence public.rate_events_id_seq to service_role;

create function public.take_rate_event(
  p_kind text, p_key text, p_limit integer, p_window_seconds integer
)
returns boolean
language plpgsql
security invoker
set search_path = ''
as $$
declare
  v_cutoff timestamptz;
begin
  if p_kind is null or p_kind not in ('order', 'redeem', 'admin_login', 'resend', 'status')
    or p_key is null or p_key = '' or p_limit is null or p_limit < 1
    or p_window_seconds is null or p_window_seconds < 1 then
    raise exception 'invalid_rate_limit';
  end if;

  perform pg_catalog.pg_advisory_xact_lock(
    pg_catalog.hashtextextended(p_kind || ':' || p_key, 0)
  );
  v_cutoff := pg_catalog.clock_timestamp() - pg_catalog.make_interval(secs => p_window_seconds);
  delete from public.rate_events where kind = p_kind and key = p_key and created_at <= v_cutoff;
  if (select count(*) from public.rate_events where kind = p_kind and key = p_key) >= p_limit then
    return false;
  end if;

  insert into public.rate_events (kind, key, created_at)
  values (p_kind, p_key, pg_catalog.clock_timestamp());
  return true;
end;
$$;

create function public.create_order(
  p_public_id text, p_site text, p_email text, p_full_name text, p_whatsapp text,
  p_proof_path text, p_ip text, p_user_agent text, p_idempotency_key uuid
)
returns jsonb
language plpgsql
security invoker
set search_path = ''
as $$
declare
  v_order public.orders;
  v_product public.products;
  v_email text := pg_catalog.lower(pg_catalog.btrim(p_email));
begin
  perform pg_catalog.pg_advisory_xact_lock(
    pg_catalog.hashtextextended(p_idempotency_key::text, 1)
  );

  select o.* into v_order from public.orders as o
  where o.idempotency_key = p_idempotency_key;
  if found then
    if v_order.email = v_email and exists (
      select from public.products as p where p.id = v_order.product_id and p.site = p_site
    ) then
      return pg_catalog.to_jsonb(v_order);
    end if;
    raise exception 'idempotency_conflict';
  end if;

  select p.* into v_product from public.products as p
  where p.site = p_site and p.is_active;
  if not found then
    raise exception 'product_unavailable';
  end if;

  perform pg_catalog.pg_advisory_xact_lock(
    pg_catalog.hashtextextended(p_site || ':' || v_email, 2)
  );
  if exists (
    select from public.orders as o
    where o.product_id = v_product.id and pg_catalog.lower(o.email) = v_email
      and o.status = 'pending' and o.created_at > pg_catalog.clock_timestamp() - interval '10 minutes'
  ) then
    raise exception 'recent_pending_order';
  end if;

  insert into public.orders (
    public_id, product_id, email, full_name, whatsapp, amount_idr, proof_path,
    ip, user_agent, idempotency_key, created_at
  ) values (
    p_public_id, v_product.id, v_email, p_full_name, p_whatsapp, v_product.price_idr,
    p_proof_path, p_ip, p_user_agent, p_idempotency_key, pg_catalog.clock_timestamp()
  ) returning * into v_order;
  return pg_catalog.to_jsonb(v_order);
end;
$$;

create function public.approve_order(p_order_id uuid, p_code text, p_transaction_reference text)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_order public.orders;
  v_license public.licenses;
  v_reference text := pg_catalog.upper(pg_catalog.btrim(p_transaction_reference));
begin
  if v_reference is null or v_reference = '' then
    raise exception 'transaction_reference_required';
  end if;

  update public.orders set
    status = 'approved',
    reviewed_at = pg_catalog.clock_timestamp(),
    transaction_reference = v_reference
  where id = p_order_id and status = 'pending'
  returning * into v_order;
  if not found then
    raise exception 'order_not_pending';
  end if;

  insert into public.licenses (order_id, product_id, email, full_name, code)
  values (v_order.id, v_order.product_id, v_order.email, v_order.full_name, p_code)
  returning * into v_license;
  return pg_catalog.to_jsonb(v_license);
end;
$$;

create function public.redeem_license(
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

  if not exists (
    select from public.license_devices where license_id = v_license.id and device_id = p_device_id
  ) and (
    select count(*) from public.license_devices where license_id = v_license.id
  ) >= v_license.max_devices then
    raise exception 'device_limit';
  end if;

  insert into public.license_devices (license_id, device_id, user_agent, first_seen, last_seen)
  values (v_license.id, p_device_id, p_user_agent, pg_catalog.clock_timestamp(), pg_catalog.clock_timestamp())
  on conflict (license_id, device_id) do update
  set last_seen = excluded.last_seen, user_agent = excluded.user_agent;
  return pg_catalog.to_jsonb(v_license);
end;
$$;

create function public.reset_license_devices(p_license_id uuid, p_site text)
returns boolean
language plpgsql
security invoker
set search_path = ''
as $$
begin
  perform l.id from public.licenses as l
  join public.products as p on p.id = l.product_id
  where l.id = p_license_id and p.site = p_site
  for update of l;
  if not found then
    return false;
  end if;

  delete from public.license_devices where license_id = p_license_id;
  return true;
end;
$$;

revoke all on function public.take_rate_event(text, text, integer, integer),
  public.create_order(text, text, text, text, text, text, text, text, uuid),
  public.approve_order(uuid, text, text), public.redeem_license(text, text, text, text, text),
  public.reset_license_devices(uuid, text)
  from public, anon, authenticated;

grant execute on function public.take_rate_event(text, text, integer, integer),
  public.create_order(text, text, text, text, text, text, text, text, uuid),
  public.approve_order(uuid, text, text), public.redeem_license(text, text, text, text, text),
  public.reset_license_devices(uuid, text)
  to service_role;

commit;
