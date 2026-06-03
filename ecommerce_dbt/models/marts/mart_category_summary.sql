select
    p.category,
    count(distinct p.product_id)        as total_products,
    round(avg(p.price)::numeric, 2)     as avg_price,
    round(avg(p.rating)::numeric, 2)    as avg_rating,
    sum(ci.quantity)                    as total_units_sold,
    round(sum(ci.unit_price * ci.quantity)::numeric, 2) as total_revenue
from {{ ref('stg_products') }} p
left join {{ ref('stg_cart_items') }} ci
    on p.product_id = ci.product_id
group by p.category
order by total_revenue desc
