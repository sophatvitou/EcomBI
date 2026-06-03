select
    p.category,
    round(sum(ci.unit_price * ci.quantity)::numeric, 2)     as gross_revenue,
    round(sum(c.discounted_amount)::numeric, 2)             as net_revenue,
    round((sum(ci.unit_price * ci.quantity) - 
           sum(c.discounted_amount))::numeric, 2)           as total_discount_given,
    round((100 * (sum(ci.unit_price * ci.quantity) - 
           sum(c.discounted_amount)) / 
           nullif(sum(ci.unit_price * ci.quantity), 0))::numeric, 2) as discount_percentage
from {{ ref('stg_cart_items') }} ci
join {{ ref('stg_products') }} p on ci.product_id = p.product_id
join {{ ref('stg_carts') }} c on ci.cart_id = c.cart_id
group by p.category
order by total_discount_given desc
