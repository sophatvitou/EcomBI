select
    u.gender,
    count(distinct u.user_id)               as total_customers,
    count(distinct c.cart_id)               as total_orders,
    round(sum(c.total_amount)::numeric, 2)  as total_spent,
    round(avg(c.total_amount)::numeric, 2)  as avg_order_value,
    round(sum(c.discounted_amount)::numeric, 2) as total_after_discount
from {{ ref('stg_users') }} u
left join {{ ref('stg_carts') }} c
    on u.user_id = c.user_id
group by u.gender
order by total_spent desc
