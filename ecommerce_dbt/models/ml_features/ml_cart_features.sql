{{ config(materialized='table') }}

SELECT 
    c.cart_id,
    c.user_id,
    -- Crushes the product IDs into a single string: "14, 55, 12"
    STRING_AGG(CAST(ci.product_id AS VARCHAR), ', ') AS basket_items_string,
    
    -- Counts items to filter out single-item carts
    COUNT(ci.product_id) AS total_items
    
FROM {{ ref('stg_carts') }} c
JOIN {{ ref('stg_cart_items') }} ci ON c.cart_id = ci.cart_id

GROUP BY 
    c.cart_id, 
    c.user_id

-- ML models cannot find pairs if the cart only has 1 item
HAVING COUNT(ci.product_id) > 1