begin;

update public.products
set price_idr = 5000
where slug in ('paket-statistika', 'paket-umum');

commit;
