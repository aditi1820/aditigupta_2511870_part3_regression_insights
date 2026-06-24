# Part 3: Regression-Based Business Insights & Model Interpretation

## Business Problem Summary

The objective of this analysis is to identify the factors most strongly associated with monthly sales performance across retail stores. Leadership wants to understand which business levers can help improve sales and support better decision-making.

---

## Dataset Description

Dataset: business_regression_data.xlsx

The dataset contains store-level information including:

- Store ID
- Region
- Store Type
- Marketing Spend
- Footfall
- Average Discount Percentage
- Staff Count
- Inventory Availability Percentage
- Competitor Distance
- Holiday Flag
- Customer Rating
- Monthly Sales
- Monthly Profit

---

## Dependent Variable

- monthly_sales

---

## Independent Variables

Numerical Variables:

- marketing_spend
- footfall
- avg_discount_pct
- staff_count
- inventory_availability_pct
- competitor_distance_km
- customer_rating

Categorical Variables:

- region
- store_type

---

## Regression Approach

The analysis included:

1. Data review and preparation
2. Missing value handling
3. Dummy variable creation
4. Simple regression models
5. Multiple regression model
6. Residual analysis
7. Model comparison

---

## Dummy Variable Approach

Dummy Variable Used:

- region_west

Reference Category:

- Non-West regions

The dummy variable was included in the multiple regression model to evaluate regional effects.

---

## Model Comparison Summary

### Model 1

Monthly Sales ~ Marketing Spend

- R² = 0.167

### Model 2

Monthly Sales ~ Footfall

- R² = 0.736

### Model 3

Multiple Regression Model

Variables:

- marketing_spend
- footfall
- customer_rating
- inventory_availability_pct
- region_west

- R² = 0.809

Selected as final model.

---

## Final Model Selected

Multiple Regression Model

Reason:

- Highest R-squared
- Multiple significant predictors
- Strongest business usefulness

---

## Business Recommendation

Leadership should focus on:

- Increasing customer footfall
- Maintaining inventory availability
- Improving customer experience
- Optimizing marketing investments

These factors showed the strongest positive association with monthly sales.

---

## Assumptions and Limitations

- Regression measures association, not causation.
- External factors may influence sales.
- Historical data may not capture all business conditions.
- Some unexplained variation remains.

---

## Screenshots Included

- simple_regression_output.png
- multiple_regression_output.png
- residuals_preview.png
- model_comparison_preview.png