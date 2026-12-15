-- Fails if any day shows negative revenue.
select *
from {{ ref('fct_daily_revenue') }}
where revenue_eur < 0
