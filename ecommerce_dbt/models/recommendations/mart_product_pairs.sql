with product_pairs as (
    select
        a.product_id                    as product_a_id,
        b.product_id                    as product_b_id,
        count(distinct a.cart_id)       as times_bought_together
    from {{ ref('stg_cart_items') }} a
    join {{ ref('stg_cart_items') }} b
        on a.cart_id = b.cart_id
        and a.product_id < b.product_id
    group by a.product_id, b.product_id
),

product_totals as (
    select
        product_id,
        count(distinct cart_id) as total_carts
    from {{ ref('stg_cart_items') }}
    group by product_id
)

select
    pp.product_a_id,
    pa.title                                as product_a_name,
    pa.category                             as product_a_category,
    pp.product_b_id,
    pb.title                                as product_b_name,
    pb.category                             as product_b_category,
    pp.times_bought_together,
    pt.total_carts                          as product_a_total_carts,
    round((100.0 * pp.times_bought_together / 
           nullif(pt.total_carts, 0))::numeric, 2) as confidence_score
from product_pairs pp
join {{ ref('stg_products') }} pa on pp.product_a_id = pa.product_id
join {{ ref('stg_products') }} pb on pp.product_b_id = pb.product_id
join product_totals pt on pp.product_a_id = pt.product_id
where pp.times_bought_together >= 1
order by confidence_score desc
