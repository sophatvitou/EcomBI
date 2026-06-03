select
    user_id,
    first_name,
    last_name,
    age,
    gender,
    city,
    state
from {{ source('raw', 'users') }}
