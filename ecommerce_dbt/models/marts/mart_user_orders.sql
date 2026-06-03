select
    u.user_id,
    u.first_name,
    u.last_name,
    u.city,
    u.state,
    u.gender,
    count(c.cart_id) as total_orders,
    round(sum(c.total_amount)::numeric, 2) as total_spent,
    round(sum(c.discounted_amount)::numeric, 2) as total_after_discount
from {{ ref('stg_users') }} u
left join {{ ref('stg_carts') }} c on u.user_id = c.user_id
group by
    u.user_id, u.first_name, u.last_name,
    u.city, u.state, u.gender
order by total_spent desc
