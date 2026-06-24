import pandas as pd

df = pd.read_excel(
    "data/business_regression_data.xlsx",
    sheet_name="store_performance"
)

print("\n===== SHAPE =====")
print(df.shape)

print("\n===== COLUMNS =====")
print(df.columns.tolist())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== REGION COUNTS =====")
print(df["region"].value_counts())

print("\n===== STORE TYPE COUNTS =====")
print(df["store_type"].value_counts())