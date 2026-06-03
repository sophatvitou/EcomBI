select
    cart_id,
    product_id,
    unit_price,
    quantity
from {{ source('raw', 'cart_items') }}
