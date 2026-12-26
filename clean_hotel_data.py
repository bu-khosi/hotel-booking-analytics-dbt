# HOTEL BOOKING ANALYTICS
# DATA CLEANING PIPELINE

import pandas as pd

# LOAD RAW DATASET

df = pd.read_csv("data/raw/hotel_booking.csv")

print("RAW DATASET LOADED SUCCESSFULLY")

print("Dataset shape:", df.shape)

print("\nFirst 5 records:")

print(df.head())


# IDENTIFY SENSITIVE INFORMATION

sensitive_columns = [
    "name",
    "email",
    "phone-number",
    "credit_card"
]

print("\nSENSITIVE COLUMNS IDENTIFIED:")

print(sensitive_columns)

print("\nCONFIRMING WHICH COLUMNS EXIST:")

for column in sensitive_columns:
    print(column, ":", column in df.columns)


    # REMOVE SENSITIVE INFORMATION

df_clean = df.drop(columns=sensitive_columns)

print("\nSENSITIVE COLUMNS REMOVED")

print("Original dataset shape:", df.shape)

print("Clean dataset shape:", df_clean.shape)

print("\nCONFIRMING REMOVAL:")

print(
    set(sensitive_columns).intersection(df_clean.columns)
)

# DUPLICATE RECORD INVESTIGATION

print("\nDUPLICATE RECORD INVESTIGATION:")

duplicate_count = df_clean.duplicated().sum()

print("Duplicate records found:", duplicate_count)

print(
    "Dataset shape before duplicate removal:",
    df_clean.shape
)


# VERIFY ORIGINAL DATASET DUPLICATES

print("\nORIGINAL DATASET DUPLICATE CHECK:")

original_duplicates = df.duplicated().sum()

print("Original exact duplicates:", original_duplicates)

print("Original dataset rows:", len(df))

print("Analytical dataset rows:", len(df_clean))


# MISSING VALUE INVESTIGATION

print("\nMISSING VALUE ANALYSIS:")

missing_analysis = pd.DataFrame({
    "missing_count": df_clean.isnull().sum(),
    "missing_percentage": (
        df_clean.isnull().mean() * 100
    )
})

print(
    missing_analysis[
        missing_analysis["missing_count"] > 0
    ].sort_values(
        by="missing_percentage",
        ascending=False
    ).round(2)
)

# COMPANY MISSING VALUES BY HOTEL TYPE

print("\nCOMPANY MISSING VALUES BY HOTEL TYPE:")

company_analysis = df_clean.groupby("hotel").agg(
    total_bookings=("hotel", "count"),
    missing_company=("company", lambda x: x.isnull().sum())
)

company_analysis["missing_percentage"] = (
    company_analysis["missing_company"]
    / company_analysis["total_bookings"]
) * 100

print(company_analysis.round(2))




# AGENT MISSING VALUES BY HOTEL TYPE

print("\nAGENT MISSING VALUES BY HOTEL TYPE:")

agent_analysis = df_clean.groupby("hotel").agg(
    total_bookings=("hotel", "count"),
    missing_agent=("agent", lambda x: x.isnull().sum())
)

agent_analysis["missing_percentage"] = (
    agent_analysis["missing_agent"]
    / agent_analysis["total_bookings"]
) * 100

print(agent_analysis.round(2))


# COUNTRY MISSING VALUES BY HOTEL TYPE

print("\nCOUNTRY MISSING VALUES BY HOTEL TYPE:")

country_analysis = df_clean.groupby("hotel").agg(
    total_bookings=("hotel", "count"),
    missing_country=("country", lambda x: x.isnull().sum())
)

country_analysis["missing_percentage"] = (
    country_analysis["missing_country"]
    / country_analysis["total_bookings"]
) * 100

print(country_analysis.round(2))


# INVESTIGATE MISSING CHILDREN VALUES

print("\nRECORDS WITH MISSING CHILDREN VALUES:")

missing_children = df_clean[
    df_clean["children"].isnull()
]

print(missing_children[
    [
        "hotel",
        "adults",
        "babies",
        "children",
        "customer_type",
        "market_segment",
        "is_canceled"
    ]
])

print("\nTOTAL MISSING CHILDREN RECORDS:")
print(len(missing_children))


# HANDLE MISSING CHILDREN VALUES

print("\nCLEANING MISSING CHILDREN VALUES:")

# Record which values were originally missing
df_clean["children_was_missing"] = (
    df_clean["children"].isnull()
)

# Replace missing children values with zero
df_clean["children"] = (
    df_clean["children"].fillna(0)
)

print("Missing children values after cleaning:")
print(df_clean["children"].isnull().sum())

print("\nRecords originally missing children:")
print(df_clean["children_was_missing"].sum())


# FINAL DATA QUALITY CHECK

print("\nFINAL DATA QUALITY REPORT:")

print("Dataset shape:", df_clean.shape)

print("\nMissing values by column:")
print(df_clean.isnull().sum().sort_values(ascending=False))

print("\nDuplicate records:")
print(df_clean.duplicated().sum())

print("\nChildren missing-value flags:")
print(df_clean["children_was_missing"].value_counts())


# CREATE MISSING VALUE INDICATORS

df_clean["company_was_missing"] = df_clean["company"].isnull()

df_clean["agent_was_missing"] = df_clean["agent"].isnull()

df_clean["country_was_missing"] = df_clean["country"].isnull()

print("\nMISSING VALUE TRACKING:")

print("Company missing:", df_clean["company_was_missing"].sum())
print("Agent missing:", df_clean["agent_was_missing"].sum())
print("Country missing:", df_clean["country_was_missing"].sum())


# FINAL CLEAN DATASET VERIFICATION

print("\nFINAL CLEAN DATASET SUMMARY")

print("Total records:", len(df_clean))
print("Total columns:", len(df_clean.columns))

print("\nSensitive columns remaining:")

sensitive_columns = [
    "name",
    "email",
    "phone-number",
    "credit_card"
]

print([
    col for col in sensitive_columns
    if col in df_clean.columns
])

print("\nMissing-value indicators:")

print(df_clean[
    [
        "children_was_missing",
        "company_was_missing",
        "agent_was_missing",
        "country_was_missing"
    ]
].sum())


import os

# CREATE PROCESSED DATA FOLDER
os.makedirs("data/processed", exist_ok=True)

# SAVE CLEAN DATASET
df_clean.to_csv(
    "data/processed/hotel_booking_clean.csv",
    index=False
)

print("\nCLEAN DATASET SAVED SUCCESSFULLY!")