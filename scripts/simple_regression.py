import pandas as pd
import statsmodels.api as sm # type: ignore

df = pd.read_excel(
    "analysis/regression_workbook.xlsx",
    sheet_name="Cleaned Data"
)

# Model 1
X1 = sm.add_constant(df["marketing_spend"])
y = df["monthly_sales"]

model1 = sm.OLS(y, X1).fit()

print("\n===== SIMPLE REGRESSION 1 =====")
print("monthly_sales ~ marketing_spend")
print(model1.summary())

# Model 2
X2 = sm.add_constant(df["footfall"])

model2 = sm.OLS(y, X2).fit()

print("\n===== SIMPLE REGRESSION 2 =====")
print("monthly_sales ~ footfall")
print(model2.summary())