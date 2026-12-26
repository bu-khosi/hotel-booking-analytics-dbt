import pandas as pd

# Load the cleaned hotel booking dataset
df = pd.read_csv("data/processed/hotel_booking_clean.csv")

# Check dataset dimensions
print("Dataset shape:", df.shape)
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# Check missing values in each column
print("\nMissing values per column:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:", df.duplicated().sum())

# Investigate duplicate records
duplicates = df[df.duplicated(keep=False)]

print("\nTotal rows involved in duplicates:", len(duplicates))

print("\nFirst 10 duplicate records:")
print(duplicates.head(10))

print("\nNumber of unique duplicate groups:")
print(duplicates.drop_duplicates().shape[0])

original_duplicates = df.duplicated().sum()

print("Original exact duplicates:", original_duplicates)