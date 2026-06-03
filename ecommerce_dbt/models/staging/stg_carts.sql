select
    cart_id,
    user_id,
    total_items,
    total_amount,
    discounted_amount
from {{ source('raw', 'carts') }}
