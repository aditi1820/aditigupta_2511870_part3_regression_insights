# Model Equations

## Simple Regression Model 1

### Model

Monthly Sales = 560800 + 2.1296 × Marketing Spend

### Interpretation

For every 1 unit increase in marketing spend, monthly sales increase by approximately 2.13 units on average.

### Model Performance

- R-squared: 0.167
- P-value: < 0.001

### Business Insight

Marketing spend has a positive relationship with sales, but by itself explains only a limited portion of sales variation.

---

## Simple Regression Model 2

### Model

Monthly Sales = 446400 + 35.678 × Footfall

### Interpretation

For every additional customer visit, monthly sales increase by approximately 35.68 units on average.

### Model Performance

- R-squared: 0.736
- P-value: < 0.001

### Business Insight

Footfall is a strong predictor of monthly sales and explains a significant portion of sales variation.

---

## Multiple Regression Model

### Model

Monthly Sales =
84620
+ (1.20 × Marketing Spend)
+ (33.86 × Footfall)
+ (1112 × Customer Rating)
+ (2944.95 × Inventory Availability %)
+ (8756.46 × Region West)

### Coefficient Interpretation

#### Marketing Spend

A one-unit increase in marketing spend is associated with an increase of approximately 1.20 units in monthly sales.

#### Footfall

Each additional customer visit is associated with approximately 33.86 additional units of monthly sales.

#### Customer Rating

An increase of one rating point is associated with approximately 1112 additional units of monthly sales.

#### Inventory Availability %

An increase of 1% inventory availability is associated with approximately 2944.95 additional units of monthly sales.

#### Region West

Stores in the West region are estimated to generate approximately 8756 more sales units than non-West stores, although this variable was not statistically significant.

---

## Dummy Variable Approach

### Dummy Variable Used

- region_west

### Reference Category

- Non-West Regions

### Meaning

- region_west = 1 → Store belongs to West region
- region_west = 0 → Store belongs to any other region

The reference category is all non-West regions combined.

---

## Final Model Selected

### Selected Model

Multiple Regression Model

### Reason for Selection

- Highest R-squared value (0.809)
- Multiple statistically significant predictors
- Strongest explanatory power
- Most useful for business decision making
- Captures marketing, operational, and customer-related drivers simultaneously