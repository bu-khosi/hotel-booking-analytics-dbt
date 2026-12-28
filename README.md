## Hotel Booking Analytics | Data Engineering & Business Intelligence.

An end-to-end hotel booking analytics project built using Python, DuckDB, dbt and Microsoft Power BI. This project demonstrates how raw booking data can be cleaned, transformed, tested and modelled into business-ready insights to support hotel performance analysis and decision-making.

⸻

1. ## Project Overview

## Key Findings

- **Cancellation gap by hotel type**: City Hotel cancelled at **41.73%**, compared with **27.76%** for Resort Hotel, a difference of almost 14 percentage points.
- **Highest-risk customer segment**: Transient customers had the highest cancellation rate at **40.75%**, making them the key segment for cancellation-reduction efforts.
- **Pricing difference**: City Hotel achieved a higher average daily rate (**ADR 106**) than Resort Hotel (**ADR approximately 95**), despite its higher cancellation rate.
- **Lead time risk**: Bookings were made approximately **104 days** in advance on average, and longer lead times were associated with higher cancellation behaviour.

The hospitality industry relies on accurate booking information to understand customer behaviour, monitor cancellations, evaluate revenue opportunities and improve operational performance.

This project analyses hotel booking data from City Hotels and Resort Hotels to explore booking patterns, cancellation behaviour, market segments, customer preferences and estimated room revenue.

The solution combines Python-based data preparation, DuckDB for analytical storage, dbt for modular data transformation and Power BI for business intelligence reporting.

2. ## Business Objectives

The main objectives are to:

* Analyse booking volumes across City Hotels and Resort Hotels.
* Measure booking cancellations and confirmation rates.
* Identify customer and market-segment booking patterns.
* Evaluate average booking lead time and length of stay.
* Analyse average daily rates (ADR).
* Estimate room revenue using ADR and booked nights.
* Identify trends that can support hotel revenue and operational planning.

3. ## Technology Stack

Technology	Purpose
Python	Data cleaning and preparation
Pandas	Data manipulation and validation
DuckDB	Analytical database
dbt	Data transformation, modelling and testing
SQL	Analytical queries and business logic
Microsoft Power BI	Interactive dashboards and reporting
Git & GitHub	Version control and project documentation
Visual Studio Code	Development environment



 4. ## Data Pipeline Architecture

The project follows an end-to-end data engineering and analytics workflow, from raw data preparation to business intelligence reporting.

View the complete visual architecture here:

[View Hotel Booking Analytics – Data Architecture](DATA_ARCHITECTURE.md)

| Technology | Purpose |
| --- | --- |
| Python | Data cleaning and preparation |
| DuckDB | Analytical database |
| dbt | Data transformation, modelling and testing |
| Microsoft Power BI | Interactive dashboards and reporting |
---



5. ## Data Preparation

Python was used to prepare the hotel booking dataset before analytical modelling.

Key activities included:

* Inspecting the dataset structure and data types.
* Removing personal information fields, including names, email addresses, phone numbers and credit card details.
* Investigating missing values.
* Creating missing-value indicator columns for selected fields.
* Handling missing children values.
* Checking duplicate records and validating the cleaned dataset.

The original booking records were retained during duplicate investigation rather than removing records solely because they appeared identical after personal information was excluded.

Data privacy: Raw and processed CSV files and local DuckDB databases are excluded from this public repository.

6. ## dbt Data Modelling

The project uses dbt to organise SQL transformations into logical modelling layers.

Staging

* stg_hotel_bookings.sql

Prepares the source booking data for downstream transformations.

Intermediate

* int_hotel_booking_metrics.sql
* int_cancellation_by_segment.sql

Develops reusable analytical logic for booking performance and cancellation analysis.

Marts

* mart_hotel_performance.sql
* mart_market_segment_performance.sql

Produces business-ready datasets for hotel-level and market-segment performance reporting.

Data Testing

dbt tests were executed to validate the analytical models.

Latest recorded validation result: 20 tests passed.

7. ## Power BI Dashboard

The Power BI reporting layer combines the cleaned booking data and dbt analytical models.

The report contains three analytical pages:

Booking Performance

* Total bookings.
* Cancelled bookings.
* Confirmed bookings.
* Cancellation rate.
* Booking volumes by hotel.
* Average length of stay.
* Average daily rate.
* Estimated room revenue.

Cancellation Insights

* Cancellation behaviour.
* Cancellation rates by hotel and market segment.
* Cancellation patterns by deposit type.

Customer Behaviour

* Booking volume by customer type.
* Average booking lead time.
* New versus returning guests.
* Guest meal preferences.
* Guest booking countries.
* Special requests.

The estimated room revenue metric is calculated using ADR multiplied by the number of booked nights for non-cancelled records. It is an analytical estimate, not audited or realised revenue.

## Dashboard Screenshots

 1. ## Booking Performance
![Booking Performance](./Screenshots/booking_perfomance.png)

 2. ## Cancellation Insights
![Cancellation Insights](https://raw.githubusercontent.com/bu-khosi/hotel-booking-analytics-dbt/master/Screenshots/cancellation_insights.png)

 3. ## Customer Behaviour
![Customer Behaviour](https://raw.githubusercontent.com/bu-khosi/hotel-booking-analytics-dbt/master/Screenshots/customer_behaviour.png)

---
## Data Architecture

The project follows an end-to-end analytics pipeline:


    
    
8. ## Repository Structure

hotel-booking-analytics-dbt/
│
├── analyses/
│   └── inspect_dataset.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── macros/
│
├── models/
│   ├── example/
│   ├── staging/
│   │   └── stg_hotel_bookings.sql
│   ├── intermediate/
│   │   ├── int_hotel_booking_metrics.sql
│   │   └── int_cancellation_by_segment.sql
│   ├── marts/
│   │   ├── mart_hotel_performance.sql
│   │   └── mart_market_segment_performance.sql
│   └── schema.yml
│
├── seeds/
├── snapshots/
├── tests/
│
├── clean_hotel_data.py
├── inspect_dataset.py
├── dbt_project.yml
├── README.md
└── .gitignore

9. ## Getting Started

Prerequisites

* Python
* DuckDB
* dbt with the DuckDB adapter (dbt-duckdb)
* Git
* Microsoft Power BI Desktop (for dashboard reporting)

Clone the repository

git clone https://github.com/bu-khosi/hotel-booking-analytics-dbt.git
cd hotel-booking-analytics-dbt

Create a virtual environment

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install the required Python packages

pip install pandas duckdb dbt-duckdb

Configure the data source

Obtain the hotel booking dataset from its original source and place it in:

data/raw/hotel_booking.csv

The dataset is intentionally not included in this repository.

Configure the dbt DuckDB connection in your local profiles.yml before running dbt commands.

Run the Python cleaning script

python clean_hotel_data.py

Run dbt transformations

dbt debug
dbt run
dbt test

10. ## Key Analytical Considerations

* Missing values are investigated rather than automatically treated as errors.
* Repeated records are assessed in the context of the removal of personal identifiers.
* Estimated room revenue is distinguished from actual realised revenue.
* Sensitive personal information is excluded from the cleaned analytical dataset.
* Database files and source datasets are kept outside the public repository.

11. ## Future Improvements

Potential extensions include:

* Monthly and seasonal booking trend analysis.
* Hotel cancellation forecasting using machine learning.
* Customer segmentation.
* Revenue forecasting.
* Automated data quality checks.
* Scheduled pipeline execution and reporting.

12. ## Author

Golden Gabula

IT & Data Analytics Professional | Data Engineering | Business Intelligence | Python | SQL | Machine Learning |

GitHub: bu-khosi

Project Repository: Hotel Booking Analytics – dbt

⸻

This project is part of my practical data analytics and engineering portfolio, demonstrating the application of Python, SQL, DuckDB, dbt and Power BI to a real-world hospitality analytics use case.


