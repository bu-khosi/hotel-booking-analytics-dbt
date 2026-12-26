SELECT
    hotel,
    total_bookings,
    cancelled_bookings,
    cancellation_rate,
    confirmed_bookings,
    average_lead_time,
    average_length_of_stay,

   

    ROUND(
        confirmed_bookings * 100.0 / total_bookings,
        2
    ) AS confirmation_rate_percentage

FROM {{ ref('int_hotel_booking_metrics') }}