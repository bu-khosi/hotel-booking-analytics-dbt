WITH booking_data AS (

    SELECT *
    FROM {{ ref('stg_hotel_bookings') }}

),

booking_metrics AS (

    SELECT
        hotel,
        COUNT(*) AS total_bookings,
        SUM(COALESCE(cancellation_status, 0)) AS cancelled_bookings,
        ROUND(
    SUM(COALESCE(cancellation_status, 0)) * 100.0 / COUNT(*),
    2
) AS cancellation_rate,

        COUNT(*) - SUM(COALESCE(cancellation_status, 0))
            AS confirmed_bookings,

        ROUND(AVG(booking_lead_time), 2)
            AS average_lead_time,

        ROUND(
            AVG(stays_in_week_nights + stays_in_weekend_nights),
            2
        ) AS average_length_of_stay

    FROM booking_data
    GROUP BY hotel

)

SELECT *
FROM booking_metrics

