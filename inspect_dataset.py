import pandas as pd

# Load the hotel booking dataset
df = pd.read_csv("data/raw/hotel_booking.csv")

# Display dataset information
print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nCOLUMN INFORMATION:")
print(df.info())

print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check missing values
print("\nMISSING VALUES SUMMARY:")
print(df.isnull().sum().sort_values(ascending=False))

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Check data types
print("\nDATA TYPES:")
print(df.dtypes)



# Calculate missing value percentages

missing_summary = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (
        df.isnull().sum() / len(df)
    ) * 100
})

missing_summary = missing_summary.sort_values(
    by="Missing_Percentage",
    ascending=False
)

print("\nCOMPLETE MISSING VALUE ANALYSIS:")
print(missing_summary)


df.isnull().sum() / len(df) * 100


print("\nMISSING VALUE PERCENTAGES:")
print((df.isnull().sum() / len(df)) * 100)


# Investigate missing values

print("\nCOMPANY MISSING VALUE ANALYSIS:")
print(df["company"].isnull().value_counts())

print("\nAGENT MISSING VALUE ANALYSIS:")
print(df["agent"].isnull().value_counts())

print("\nCOUNTRY MISSING VALUE ANALYSIS:")
print(df["country"].isnull().value_counts())



# Company information by hotel type

print("\nCOMPANY DATA BY HOTEL TYPE:")

company_analysis = df.groupby("hotel").agg(
    total_bookings=("hotel", "count"),
    missing_company=("company", lambda x: x.isnull().sum()),
    available_company=("company", lambda x: x.notnull().sum())
)

company_analysis["missing_percentage"] = (
    company_analysis["missing_company"]
    / company_analysis["total_bookings"]
) * 100

print(company_analysis)



# MISSING VALUES BY HOTEL TYPE

print("\nMISSING VALUES BY HOTEL TYPE:")

missing_by_hotel = df.groupby("hotel")[
    ["company", "agent", "country", "children"]
].agg(lambda x: x.isnull().sum())

print("\nMISSING VALUE COUNTS:")
print(missing_by_hotel)

# Calculate missing percentages

hotel_totals = df.groupby("hotel").size()

missing_percentages = (
    missing_by_hotel
    .div(hotel_totals, axis=0)
    * 100
)

print("\nMISSING VALUE PERCENTAGES BY HOTEL:")
print(missing_percentages.round(2))


import matplotlib.pyplot as plt
import seaborn as sns




# COMPANY INFORMATION BY MARKET SEGMENT

print("\nCOMPANY MISSING VALUES BY MARKET SEGMENT:")

segment_analysis = df.groupby("market_segment").agg(
    total_bookings=("market_segment", "count"),
    missing_company=("company", lambda x: x.isnull().sum()),
    available_company=("company", lambda x: x.notnull().sum())
)

segment_analysis["missing_percentage"] = (
    segment_analysis["missing_company"]
    / segment_analysis["total_bookings"]
) * 100

print(segment_analysis.sort_values(
    by="total_bookings",
    ascending=False
).round(2))



# COMPANY INFORMATION BY MARKET SEGMENT

print("\nCOMPANY MISSING VALUES BY MARKET SEGMENT:")

segment_analysis = df.groupby("market_segment").agg(
    total_bookings=("market_segment", "count"),
    missing_company=("company", lambda x: x.isnull().sum()),
    available_company=("company", lambda x: x.notnull().sum())
)

segment_analysis["missing_percentage"] = (
    segment_analysis["missing_company"]
    / segment_analysis["total_bookings"]
) * 100

print(
    segment_analysis.sort_values(
        by="total_bookings",
        ascending=False
    ).round(2)
)

# AGENT INFORMATION BY MARKET SEGMENT

print("\nAGENT MISSING VALUES BY MARKET SEGMENT:")

agent_analysis = df.groupby("market_segment").agg(
    total_bookings=("market_segment", "count"),
    missing_agent=("agent", lambda x: x.isnull().sum()),
    available_agent=("agent", lambda x: x.notnull().sum())
)

agent_analysis["missing_percentage"] = (
    agent_analysis["missing_agent"]
    / agent_analysis["total_bookings"]
) * 100

print(agent_analysis.sort_values(
    by="total_bookings",
    ascending=False
).round(2))


# CANCELLATION ANALYSIS BY MARKET SEGMENT

print("\nCANCELLATION ANALYSIS BY MARKET SEGMENT:")

cancellation_analysis = df.groupby("market_segment").agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

cancellation_analysis["cancellation_rate"] *= 100

print(cancellation_analysis.sort_values(
    by="cancellation_rate",
    ascending=False
).round(2))



# CANCELLATION ANALYSIS BY HOTEL TYPE

print("\nCANCELLATION ANALYSIS BY HOTEL TYPE:")

hotel_cancellation = df.groupby("hotel").agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

hotel_cancellation["cancellation_rate"] *= 100

print(hotel_cancellation.round(2))


# CANCELLATION ANALYSIS BY LEAD TIME

print("\nCANCELLATION ANALYSIS BY LEAD TIME:")

df["lead_time_group"] = pd.cut(
    df["lead_time"],
    bins=[-1, 7, 30, 90, 180, 365, float("inf")],
    labels=[
        "0-7 days",
        "8-30 days",
        "31-90 days",
        "91-180 days",
        "181-365 days",
        "Over 365 days"
    ]
)

lead_time_analysis = df.groupby(
    "lead_time_group",
    observed=False
).agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

lead_time_analysis["cancellation_rate"] *= 100

print(lead_time_analysis.round(2))


# LEAD TIME CANCELLATION BY HOTEL TYPE

print("\nLEAD TIME CANCELLATION BY HOTEL TYPE:")

hotel_lead_analysis = df.groupby(
    ["hotel", "lead_time_group"],
    observed=False
).agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

hotel_lead_analysis["cancellation_rate"] *= 100

print(hotel_lead_analysis.round(2))

# CANCELLATION ANALYSIS BY DEPOSIT TYPE

print("\nCANCELLATION ANALYSIS BY DEPOSIT TYPE:")

deposit_analysis = df.groupby("deposit_type").agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

deposit_analysis["cancellation_rate"] *= 100

print(deposit_analysis.sort_values(
    by="cancellation_rate",
    ascending=False
).round(2))


# CANCELLATION ANALYSIS BY CUSTOMER TYPE

print("\nCANCELLATION ANALYSIS BY CUSTOMER TYPE:")

customer_analysis = df.groupby("customer_type").agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

customer_analysis["cancellation_rate"] *= 100

print(customer_analysis.sort_values(
    by="cancellation_rate",
    ascending=False
).round(2))


# CANCELLATION ANALYSIS BY CUSTOMER TYPE

print("\nCANCELLATION ANALYSIS BY CUSTOMER TYPE:")

customer_analysis = df.groupby("customer_type").agg(
    total_bookings=("is_canceled", "count"),
    canceled_bookings=("is_canceled", "sum"),
    cancellation_rate=("is_canceled", "mean")
)

customer_analysis["cancellation_rate"] *= 100

print(customer_analysis.sort_values(
    by="cancellation_rate",
    ascending=False
).round(2))


# AVERAGE DAILY RATE BY HOTEL TYPE

print("\nAVERAGE DAILY RATE BY HOTEL TYPE:")

adr_analysis = df.groupby("hotel").agg(
    total_bookings=("adr", "count"),
    average_adr=("adr", "mean"),
    minimum_adr=("adr", "min"),
    maximum_adr=("adr", "max")
)

print(adr_analysis.round(2))


# ADR DATA QUALITY INVESTIGATION

print("\nADR DATA QUALITY INVESTIGATION:")

print("Negative ADR values:", (df["adr"] < 0).sum())

print("Zero ADR values:", (df["adr"] == 0).sum())

print("ADR above 500:", (df["adr"] > 500).sum())

print("\nUNUSUAL ADR RECORDS:")

print(
    df.loc[
        (df["adr"] < 0) | (df["adr"] > 500),
        ["hotel", "adr", "is_canceled", "market_segment"]
    ].head(10)
)



# ZERO ADR ANALYSIS BY HOTEL AND MARKET SEGMENT

print("\nZERO ADR ANALYSIS:")

zero_adr_analysis = df[df["adr"] == 0].groupby(
    ["hotel", "market_segment"]
).size().reset_index(name="zero_adr_bookings")

print(zero_adr_analysis.sort_values(
    by="zero_adr_bookings",
    ascending=False
))



# INVESTIGATE NEGATIVE ADR RECORD

print("\nNEGATIVE ADR RECORD:")

negative_adr = df[df["adr"] < 0]

print(
    negative_adr[
        [
            "hotel",
            "adr",
            "is_canceled",
            "market_segment",
            "customer_type",
            "deposit_type",
            "total_of_special_requests"
        ]
    ].to_string(index=False)
)


# INVESTIGATE HIGH ADR RECORDS

print("\nHIGH ADR RECORDS:")

high_adr = df[df["adr"] > 500]

print(
    high_adr[
        [
            "hotel",
            "adr",
            "is_canceled",
            "market_segment",
            "customer_type",
            "deposit_type"
        ]
    ].to_string(index=False)
)


# INVESTIGATE EXTREME ADR RECORD

print("\nEXTREME ADR RECORD DETAILS:")

extreme_adr = df[df["adr"] == 5400]

columns_to_check = [
    "hotel",
    "adr",
    "is_canceled",
    "lead_time",
    "stays_in_weekend_nights",
    "stays_in_week_nights",
    "adults",
    "children",
    "babies",
    "market_segment",
    "customer_type",
    "deposit_type"
]

print(extreme_adr[columns_to_check].to_string(index=False))


# COMPARE HIGH ADR RECORDS

print("\nHIGH ADR RECORD COMPARISON:")

high_adr_comparison = df[df["adr"] > 500].copy()

high_adr_comparison["total_nights"] = (
    high_adr_comparison["stays_in_weekend_nights"]
    + high_adr_comparison["stays_in_week_nights"]
)

columns = [
    "hotel",
    "adr",
    "is_canceled",
    "total_nights",
    "adults",
    "market_segment",
    "deposit_type"
]

print(high_adr_comparison[columns].to_string(index=False))