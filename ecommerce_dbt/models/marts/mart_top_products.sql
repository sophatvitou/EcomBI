select
    p.product_id,
    p.title,
    p.category,
    p.brand,
    p.price,
    p.rating,
    p.stock_level,
    coalesce(sum(ci.quantity), 0) as total_quantity_sold,
    coalesce(round(sum(ci.unit_price * ci.quantity)::numeric, 2), 0) as total_revenue
from {{ ref('stg_products') }} p
left join {{ ref('stg_cart_items') }} ci on p.product_id = ci.product_id
group by
    p.product_id, p.title, p.category,
    p.brand, p.price, p.rating, p.stock_level
order by total_revenue desc
