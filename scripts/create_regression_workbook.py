import pandas as pd

df = pd.read_excel(
    "data/business_regression_data.xlsx",
    sheet_name="store_performance"
)

# Fill missing values
df["competitor_distance_km"] = (
    df["competitor_distance_km"]
    .fillna(df["competitor_distance_km"].median())
)

df["customer_rating"] = (
    df["customer_rating"]
    .fillna(df["customer_rating"].median())
)

# Create dummy variables
dummy_df = pd.get_dummies(
    df,
    columns=["region", "store_type"],
    drop_first=True
)

with pd.ExcelWriter(
    "analysis/regression_workbook.xlsx",
    engine="xlsxwriter"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Original Dataset",
        index=False
    )

    df.to_excel(
        writer,
        sheet_name="Cleaned Data",
        index=False
    )

    dummy_df.to_excel(
        writer,
        sheet_name="Dummy Variables",
        index=False
    )

print("regression_workbook.xlsx created successfully")