SELECT

    market_segment,
    total_bookings,
    cancelled_bookings,
    confirmed_bookings,
    cancellation_rate_percentage,
    confirmation_rate_percentage

FROM {{ ref('int_cancellation_by_segment') }}