begin;

create function public.admin_order_stats(p_product_id uuid)
returns jsonb
language sql
stable
security invoker
set search_path = ''
as $$
  select pg_catalog.jsonb_build_object(
    'pending', count(*) filter (where status = 'pending'),
    'approved', count(*) filter (where status = 'approved'),
    'rejected', count(*) filter (where status = 'rejected'),
    'revenue', coalesce(sum(amount_idr) filter (where status = 'approved'), 0),
    'recentBuyers', count(distinct pg_catalog.lower(email)) filter (
      where status = 'approved' and reviewed_at >= pg_catalog.now() - interval '7 days'
    )
  )
  from public.orders
  where product_id = p_product_id;
$$;

revoke all on function public.admin_order_stats(uuid) from public, anon, authenticated;
grant execute on function public.admin_order_stats(uuid) to service_role;

commit;
