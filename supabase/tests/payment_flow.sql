-- Run against a disposable Supabase database after applying the migration.
-- All test rows are rolled back, including on assertion failure.
begin;

do $test$
begin
  if exists (
    select from pg_catalog.pg_class
    where relnamespace = 'public'::regnamespace
      and relname in ('products', 'orders', 'licenses', 'license_devices', 'rate_events')
      and not relrowsecurity
  ) then
    raise exception 'Portal table without row-level security';
  end if;

  if exists (
    select from storage.buckets
    where id = 'payment-proofs' and public
  ) or not exists (
    select from storage.buckets
    where id = 'payment-proofs' and file_size_limit = 5242880
      and allowed_mime_types = array['image/webp']
  ) then
    raise exception 'Proof bucket missing required privacy or limits';
  end if;

  if exists (
    select from (values ('anon'), ('authenticated')) as r(role_name)
    cross join (values
      ('public.take_rate_event(text,text,integer,integer)'),
      ('public.create_order(text,text,text,text,text,text,text,text,uuid)'),
      ('public.approve_order(uuid,text,text)'),
      ('public.redeem_license(text,text,text,text,text)'),
      ('public.reset_license_devices(uuid,text)'),
      ('public.admin_order_stats(uuid)')
    ) as f(function_name)
    where pg_catalog.has_function_privilege(r.role_name, f.function_name, 'EXECUTE')
  ) then
    raise exception 'Public role has access to a portal RPC';
  end if;
end;
$test$;

set local role service_role;

do $test$
declare
  v_attempt uuid := pg_catalog.gen_random_uuid();
  v_order public.orders;
  v_replay public.orders;
  v_other public.orders;
  v_license public.licenses;
  v_email text := 'sql-' || v_attempt::text || '@example.test';
  v_reference text := 'test-' || v_attempt::text;
  v_before jsonb;
  v_after jsonb;
  v_binding uuid;
  v_code text := 'ST-' || pg_catalog.replace(v_attempt::text, '-', '');
begin
  v_order := pg_catalog.jsonb_populate_record(null::public.orders, public.create_order('TEST-' || v_attempt, 'statistika', upper(v_email),
    'SQL test', null, 'statistika/test/' || v_attempt || '.webp', null, null, v_attempt));
  if v_order.amount_idr <> 5000 or v_order.email <> v_email then
    raise exception 'Order did not use database price or normalized email';
  end if;

  v_replay := pg_catalog.jsonb_populate_record(null::public.orders, public.create_order('UNUSED-' || v_attempt, 'statistika', v_email,
    'SQL replay', null, 'unused.webp', null, null, v_attempt));
  if v_order.id is distinct from v_replay.id or v_order.proof_path is distinct from v_replay.proof_path then
    raise exception 'Idempotency changed the original order';
  end if;

  begin
    perform public.create_order('UNUSED-' || v_attempt, 'statistika', 'other-' || v_email,
      'SQL replay', null, 'unused.webp', null, null, v_attempt);
    raise exception 'Expected idempotency_conflict';
  exception when raise_exception then
    if sqlerrm <> 'idempotency_conflict' then raise; end if;
  end;

  begin
    perform public.create_order('UNUSED-' || v_attempt, 'statistika', v_email,
      'SQL pending', null, 'unused.webp', null, null, pg_catalog.gen_random_uuid());
    raise exception 'Expected recent_pending_order';
  exception when raise_exception then
    if sqlerrm <> 'recent_pending_order' then raise; end if;
  end;

  v_before := public.admin_order_stats(v_order.product_id);
  v_license := pg_catalog.jsonb_populate_record(null::public.licenses, public.approve_order(v_order.id, v_code, v_reference));
  v_after := public.admin_order_stats(v_order.product_id);
  if (v_after->>'pending')::bigint is distinct from (v_before->>'pending')::bigint - 1
    or (v_after->>'approved')::bigint is distinct from (v_before->>'approved')::bigint + 1
    or (v_after->>'recentBuyers')::bigint is distinct from (v_before->>'recentBuyers')::bigint + 1
    or (v_after->>'revenue')::bigint is distinct from (v_before->>'revenue')::bigint + v_order.amount_idr then
    raise exception 'Dashboard statistics did not reflect order approval';
  end if;
  if v_license.order_id is distinct from v_order.id then
    raise exception 'Approval returned the wrong license';
  end if;
  if v_license.max_devices is distinct from 1 or v_license.device_binding_id is null then
    raise exception 'Approval did not issue a single-device license with a binding ID';
  end if;

  begin
    update public.licenses set max_devices = 2 where id = v_license.id;
    raise exception 'Expected max_devices check constraint to fail';
  exception when check_violation then null;
  end;

  begin
    perform public.approve_order(v_order.id, v_code, v_reference);
    raise exception 'Expected order_not_pending';
  exception when raise_exception then
    if sqlerrm <> 'order_not_pending' then raise; end if;
  end;

  v_other := pg_catalog.jsonb_populate_record(null::public.orders, public.create_order('OTHER-' || v_attempt, 'statistika', 'other-' || v_email,
    'SQL other order', null, 'statistika/test/other-' || v_attempt || '.webp',
    null, null, pg_catalog.gen_random_uuid()));

  begin
    perform public.approve_order(v_other.id, v_code || 'X', ' ' || upper(v_reference) || ' ');
    raise exception 'Expected duplicate transaction reference to fail';
  exception when unique_violation then
    if not exists (select from public.orders where id = v_other.id and status = 'pending') then
      raise exception 'Duplicate reference changed the pending order';
    end if;
  end;

  begin
    perform public.approve_order(v_other.id, lower(v_code), v_reference || '-other');
    raise exception 'Expected code collision to fail';
  exception when unique_violation then
    if not exists (select from public.orders where id = v_other.id and status = 'pending') then
      raise exception 'Code collision changed the pending order';
    end if;
  end;

  perform public.redeem_license('statistika', upper(v_email), v_code, 'device-1', 'first agent');
  v_binding := (public.redeem_license('statistika', v_email, v_code, 'device-1', 'returning agent')->>'device_binding_id')::uuid;
  if v_binding is distinct from v_license.device_binding_id or not exists (
    select from public.license_devices where license_id = v_license.id
      and device_id = 'device-1' and user_agent = 'returning agent'
  ) then
    raise exception 'Returning device did not refresh its existing binding';
  end if;

  begin
    perform public.redeem_license('statistika', v_email, v_code, 'device-2', null);
    raise exception 'Expected device_limit';
  exception when raise_exception then
    if sqlerrm <> 'device_limit' then raise; end if;
  end;

  begin
    insert into public.license_devices (license_id, device_id) values (v_license.id, 'device-2');
    raise exception 'Expected one-device unique constraint to fail';
  exception when unique_violation then null;
  end;

  if public.reset_license_devices(v_license.id, 'umum') then
    raise exception 'Reset allowed a license from another site';
  end if;
  if not exists (
    select from public.licenses where id = v_license.id and device_binding_id = v_binding
  ) then
    raise exception 'Reset affected a license from another site';
  end if;
  if not public.reset_license_devices(v_license.id, 'statistika') then
    raise exception 'Reset did not accept the license site';
  end if;
  if exists (
    select from public.license_devices where license_id = v_license.id
  ) then
    raise exception 'Reset did not release the bound device';
  end if;
  v_binding := (public.redeem_license('statistika', v_email, v_code, 'device-2', null)->>'device_binding_id')::uuid;
  if v_binding is null or v_binding = v_license.device_binding_id then
    raise exception 'Replacement device did not receive a new binding ID';
  end if;

  for i in 1..3 loop
    if not public.take_rate_event('resend', v_license.id::text, 3, 86400) then
      raise exception 'Resend slot incorrectly denied';
    end if;
  end loop;
  if public.take_rate_event('resend', v_license.id::text, 3, 86400) then
    raise exception 'Resend slot incorrectly allowed';
  end if;
end;
$test$;

rollback;
