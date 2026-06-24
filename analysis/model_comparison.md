# Model Comparison

## Model 1: Marketing Spend Model

Dependent Variable:

* monthly_sales

Independent Variable:

* marketing_spend

R-squared:

* 0.167

Coefficient:

* 2.1296

P-value:

* 0.000

Business Interpretation:
Marketing spend has a positive and statistically significant relationship with monthly sales. However, it explains only a small portion of sales variation.

Business Usefulness:
Useful for measuring marketing effectiveness but not sufficient as a standalone forecasting model.

---

## Model 2: Footfall Model

Dependent Variable:

* monthly_sales

Independent Variable:

* footfall

R-squared:

* 0.736

Coefficient:

* 35.678

P-value:

* 0.000

Business Interpretation:
Footfall is strongly associated with monthly sales. Higher customer traffic generally leads to higher revenue.

Business Usefulness:
Very useful for understanding store performance and demand generation.

---

## Model 3: Multiple Regression Model

Dependent Variable:

* monthly_sales

Independent Variables:

* marketing_spend
* footfall
* customer_rating
* inventory_availability_pct
* region_west

R-squared:

* 0.809

Significant Variables:

* marketing_spend
* footfall
* customer_rating
* inventory_availability_pct

Statistically Weak Variable:

* region_west (p-value > 0.05)

Business Interpretation:
The model captures multiple business drivers and explains approximately 80.9% of sales variation.

Business Usefulness:
Most useful model for decision-making because it combines customer, operational, and marketing factors.

---

## Final Model Selected

Selected Model:

* Multiple Regression Model

Reason:

* Highest R-squared
* Multiple significant predictors
* Better explanatory power
* Strongest business relevance

## Limitations

* Regression measures association, not causation.
* External factors such as economic conditions and local competition may not be fully captured.
* Results depend on the quality of historical data.
