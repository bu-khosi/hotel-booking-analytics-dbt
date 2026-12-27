# Hotel Booking Analytics - Data Architecture

This diagram illustrates the end-to-end data engineering and analytics workflow used in this project.

[![Data Architecture](Screenshots/hotel_booking_architecture.png)](https://github.com/bu-khosi/hotel-booking-analytics-dbt/blob/master/Screenshots/hotel_booking_architecture.png.png)

## Pipeline

Hotel Booking CSV -> Python Cleaning -> Cleaned Dataset -> DuckDB Warehouse -> dbt Transformations -> Staging Models -> Intermediate Models -> Business Marts -> Power BI

## Power BI Dashboards

- Booking Performance
- Cancellation Insights
- Customer Behaviour
