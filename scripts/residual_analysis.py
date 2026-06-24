import pandas as pd
import statsmodels.api as sm # type: ignore

df = pd.read_excel(
    "data/business_regression_data.xlsx"
)

# Fill missing values
df["customer_rating"] = df["customer_rating"].fillna(
    df["customer_rating"].median()
)

df["competitor_distance_km"] = df[
    "competitor_distance_km"
].fillna(
    df["competitor_distance_km"].median()
)

# Create dummy variable
df["region_west"] = (
    df["region"] == "West"
).astype(int)

# Model variables
X = df[
    [
        "marketing_spend",
        "footfall",
        "customer_rating",
        "inventory_availability_pct",
        "region_west"
    ]
].astype(float)

X = sm.add_constant(X)

y = df["monthly_sales"]

model = sm.OLS(y, X).fit()

# Predictions
df["predicted_sales"] = model.predict(X)

# Residuals
df["residual"] = (
    df["monthly_sales"]
    - df["predicted_sales"]
)

# Largest positive residuals
largest_positive = df.sort_values(
    by="residual",
    ascending=False
).head(5)

# Largest negative residuals
largest_negative = df.sort_values(
    by="residual"
).head(5)

print("\n===== LARGEST POSITIVE RESIDUALS =====")
print(
    largest_positive[
        [
            "store_id",
            "monthly_sales",
            "predicted_sales",
            "residual"
        ]
    ]
)

print("\n===== LARGEST NEGATIVE RESIDUALS =====")
print(
    largest_negative[
        [
            "store_id",
            "monthly_sales",
            "predicted_sales",
            "residual"
        ]
    ]
)

# Save file for screenshot
df.to_excel(
    "analysis/residuals_output.xlsx",
    index=False
)

print("\nResidual analysis completed")