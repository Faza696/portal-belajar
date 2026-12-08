create or replace function public.take_rate_event(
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
  if p_kind is null or p_kind not in ('order', 'redeem', 'admin_login', 'resend', 'status', 'leaderboard', 'leaderboard_ip')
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
