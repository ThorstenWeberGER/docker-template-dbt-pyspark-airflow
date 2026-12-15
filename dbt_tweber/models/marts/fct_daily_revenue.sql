-- Revenue per day from completed orders.
select
    order_date,
    count(*) as completed_orders,
    sum(amount_eur) as revenue_eur
from {{ ref('stg_orders') }}
where status = 'completed'
group by order_date
