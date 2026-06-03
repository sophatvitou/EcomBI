select
    product_id,
    title,
    category,
    price,
    brand,
    rating,
    stock_level
from {{ source('raw', 'products') }}
