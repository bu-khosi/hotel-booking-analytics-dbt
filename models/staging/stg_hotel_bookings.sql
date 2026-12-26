{{ config(materialized='table') }}

WITH source_data AS (

    SELECT *
    FROM read_csv_auto('data/processed/hotel_booking_clean.csv')

),

cleaned_data AS (

    SELECT
        *,

        CAST(is_canceled AS INTEGER) AS cancellation_status,

        CAST(lead_time AS INTEGER) AS booking_lead_time

    FROM source_data

)

SELECT *
FROM cleaned_data