WITH booking_data AS (

    SELECT *
    FROM {{ ref('stg_hotel_bookings') }}

),

segment_metrics AS (

    SELECT
        market_segment,

        COUNT(*) AS total_bookings,

        SUM(COALESCE(cancellation_status, 0)) AS cancelled_bookings,

        COUNT(*) - SUM(COALESCE(cancellation_status, 0))
            AS confirmed_bookings

    FROM booking_data

    GROUP BY market_segment

)

SELECT
    market_segment,
    total_bookings,
    cancelled_bookings,
    confirmed_bookings,

    ROUND(
        cancelled_bookings * 100.0 / total_bookings,
        2
    ) AS cancellation_rate_percentage,

    ROUND(
        confirmed_bookings * 100.0 / total_bookings,
        2
    ) AS confirmation_rate_percentage

FROM segment_metrics