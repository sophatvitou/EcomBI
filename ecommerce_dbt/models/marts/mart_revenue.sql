select
    c.cart_id,
    c.user_id,
    c.total_items,
    c.total_amount,
    c.discounted_amount,
    round((c.total_amount - c.discounted_amount)::numeric, 2) as discount_savings
from {{ ref('stg_carts') }} c
