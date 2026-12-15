-- One row per order, with clean types and a surrogate key from dbt_utils.
select
    {{ dbt_utils.generate_surrogate_key(['order_id']) }} as order_key,
    cast(order_id as integer) as order_id,
    cast(customer_id as integer) as customer_id,
    cast(order_date as date) as order_date,
    lower(status) as status,
    cast(amount_eur as numeric(10, 2)) as amount_eur
from {{ ref('raw_orders') }}
