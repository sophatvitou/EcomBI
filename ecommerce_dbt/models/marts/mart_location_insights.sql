select
    u.state,
    u.city,
    count(distinct u.user_id)               as total_customers,
    count(distinct c.cart_id)               as total_orders,
    round(sum(c.total_amount)::numeric, 2)  as total_revenue,
    round(avg(c.total_amount)::numeric, 2)  as avg_order_value
from {{ ref('stg_users') }} u
left join {{ ref('stg_carts') }} c
    on u.user_id = c.user_id
group by u.state, u.city
order by total_revenue desc
