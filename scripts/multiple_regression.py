import pandas as pd
import statsmodels.api as sm # type: ignore

df = pd.read_excel(
    "analysis/regression_workbook.xlsx",
    sheet_name="Dummy Variables"
)

# Independent Variables

X = df[
    [
        "marketing_spend",
        "footfall",
        "customer_rating",
        "inventory_availability_pct",
        "region_West"
    ]
].astype(float)

# Add intercept

X = sm.add_constant(X)

# Dependent Variable

y = df["monthly_sales"]

# Build model

model = sm.OLS(y, X).fit()

print("\n===== MULTIPLE REGRESSION MODEL =====")
print(model.summary())