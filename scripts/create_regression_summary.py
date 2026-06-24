import pandas as pd

summary = pd.DataFrame({
    "Model":[
        "Marketing Spend",
        "Footfall",
        "Multiple Regression"
    ],
    "Variables":[
        "marketing_spend",
        "footfall",
        "marketing_spend, footfall, customer_rating, inventory_availability_pct, region_west"
    ],
    "R_Squared":[
        0.167,
        0.736,
        0.809
    ],
    "Business_Usefulness":[
        "Low",
        "High",
        "Highest"
    ]
})

summary.to_excel(
    "outputs/regression_summary.xlsx",
    index=False
)

print("regression_summary.xlsx created successfully")