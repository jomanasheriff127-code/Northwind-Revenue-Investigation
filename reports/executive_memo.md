# NORTHWIND TRADERS
## Revenue Decline Investigation — Executive Memo

**Prepared by:** Jomana Sherif  
**Project:** UneeQ Interns – Data Analysis, Task 3  
**Analysis Period:** October–November 2014  
**Historical Context:** August 2013–November 2014  
**Tools:** Python, Pandas, MySQL, Tableau Public

---

## 1. Executive Summary

Northwind Traders experienced a substantial decline in net revenue between October and November 2014. Revenue decreased from 66,749.23 to 43,533.81, representing a month-over-month decline of 34.78% and a total revenue reduction of 23,215.42.

The investigation identified lower average order values and reduced order volume as the primary mathematical drivers of the decline. Revenue losses were concentrated among several major customer accounts, product categories and geographical markets.

Revenue decomposition attributed approximately 69.7% of the decline to lower average order values and 30.3% to fewer orders.

Management should prioritize recovering high-value customer accounts, investigating underperforming products and rebuilding average order value.

## 2. Business Objective

The objective of this investigation is to identify the principal contributors to the November 2014 revenue decline and translate analytical findings into actionable business recommendations.

The investigation addresses the following questions:

- How significant was the revenue decline?
- Was the decline driven by fewer orders or smaller order values?
- Which products, categories, customers and countries contributed most to the decline?
- How did customer purchasing activity change?
- What actions should management prioritize to support revenue recovery?

## 3. Data and Methodology

The analysis uses the Northwind relational dataset, consisting of seven source tables:

- Customers
- Orders
- Order details
- Products
- Categories
- Employees
- Shippers

The analytical workflow consisted of four stages.

### 3.1 Data Preparation and Validation

Python and Pandas were used to inspect, clean and validate source datasets. Validation procedures included primary key checks, foreign key checks, numerical validation and date consistency checks.

### 3.2 SQL Analysis

The cleaned datasets were imported into MySQL. A consolidated analytical view was created to support transaction-level sales analysis.

SQL queries were developed to calculate monthly performance and investigate revenue changes across customers, products, categories, geographical markets and customer activity groups.

### 3.3 Advanced Python Analysis

Python was used to perform revenue decomposition, country-category contribution analysis and analytical dataset preparation.

The complete analytical dataset contained 2,155 order-detail records. Ten analytical CSV datasets were generated to support reporting and visualization.

### 3.4 Business Intelligence Visualization

An executive dashboard was developed in Tableau Public using four KPI cards and seven analytical visualizations.

The dashboard presents historical revenue trends, revenue contributions, customer activity, revenue decomposition and management recommendations.

## 4. Key Performance Indicators

| Metric | October 2014 | November 2014 | Change |
|---|---:|---:|---:|
| Net Revenue | 66,749.23 | 43,533.81 | -34.78% |
| Total Orders | 38 | 34 | -10.53% |
| Active Customers | 28 | 27 | -3.57% |
| Units Sold | 2,679 | 1,856 | -30.72% |
| Average Order Value | 1,756.56 | 1,280.41 | -27.11% |
| Units per Order | 70.50 | 54.59 | -22.57% |
| Effective Discount Rate | 5.09% | 5.18% | +0.09 percentage points |

The results indicate that the decline was not primarily explained by a substantial reduction in the number of active customers. Smaller order sizes and lower average order values were more significant contributors.

## 5. Revenue Decomposition

The total revenue change was decomposed into two components using the relationship:

Revenue = Number of Orders × Average Order Value

| Component | Revenue Impact | Share of Decline |
|---|---:|---:|
| Order Volume Effect | -7,026.23 | 30.3% |
| Order Value Effect | -16,189.18 | 69.7% |
| Total Revenue Change | -23,215.42 | 100.0% |

The volume effect measures the impact of changing order counts using October's average order value. The order value effect measures the impact of changing average order values using November's order count.

Lower average order values accounted for the larger share of the revenue decline under this decomposition method.

Minor differences in the displayed component totals arise from rounding.

## 6. Revenue Contribution Analysis

### 6.1 Product Categories

The largest negative category contributions were:

| Category | Revenue Change |
|---|---:|
| Meat & Poultry | -13,174.64 |
| Beverages | -4,523.90 |
| Produce | -3,891.69 |
| Condiments | -2,781.24 |
| Confections | -2,718.85 |

Meat & Poultry experienced the largest decline, with revenue decreasing from 14,203.64 to 1,029.00.

Positive contributions from Grains & Cereals, Seafood and Dairy Products partially offset these losses.

### 6.2 Geographical Markets

Germany and the USA experienced the largest negative revenue changes.

| Country | Revenue Change |
|---|---:|
| Germany | -17,439.63 |
| USA | -9,926.65 |
| Ireland | -3,100.98 |
| Brazil | -2,924.70 |
| Denmark | -2,424.60 |

Switzerland generated a positive contribution of 7,478.28, providing a significant offset to declining markets.

The country-category analysis identified Meat & Poultry in the USA and Germany as particularly important investigation areas.

### 6.3 Customer Accounts

| Customer | Revenue Change |
|---|---:|
| QUICK-Stop | -11,383.88 |
| Save-a-lot Markets | -7,415.75 |
| Königlich Essen | -3,463.00 |
| Ernst Handel | -3,436.44 |
| Hungry Owl All-Night Grocers | -3,100.98 |

QUICK-Stop and Save-a-lot Markets recorded a combined revenue reduction of 18,799.63.

These accounts represent important priorities for customer recovery initiatives.

### 6.4 Product Performance

| Product | Revenue Change |
|---|---:|
| Thüringer Rostbratwurst | -6,362.81 |
| Perth Pasties | -4,029.48 |
| Ipoh Coffee | -2,944.00 |
| Uncle Bob's Organic Dried Pears | -2,700.00 |
| Flotemysost | -2,214.50 |

Several leading loss-contributing products recorded October revenue but no November revenue.

Further investigation is required to determine whether these changes were associated with availability, demand, pricing or customer purchasing decisions.

## 7. Customer Activity Analysis

A total of 42 distinct customers were active in at least one of the two comparison months.

| Customer Status | Customers | Revenue Change |
|---|---:|---:|
| Retained | 13 | -25,548.57 |
| Inactive in November | 15 | -18,175.39 |
| Newly active in November | 14 | +20,508.55 |

Although newly active customers generated substantial revenue, this increase was insufficient to offset losses from inactive and retained customers.

The decline among retained customers demonstrates that customer retention alone is not sufficient. Purchasing frequency, order size and account value must also be monitored.

## 8. Strategic Recommendations

### Priority 1 — Recover High-Value Customer Accounts

Contact QUICK-Stop and Save-a-lot Markets to investigate their reduced purchasing activity. Develop account-specific recovery plans and evaluate opportunities to restore previous order volumes.

### Priority 2 — Investigate Product Availability and Demand

Review inventory availability, pricing, customer demand and product performance within Meat & Poultry, particularly Thüringer Rostbratwurst and Perth Pasties.

### Priority 3 — Rebuild Average Order Value

Introduce targeted product bundles, complementary product recommendations and cross-selling initiatives. Monitor average order value and units per order to evaluate effectiveness.

### Priority 4 — Prioritize Regional Recovery

Investigate declining performance in Germany and the USA while maintaining positive momentum in Switzerland and other growing markets.

### Priority 5 — Strengthen Customer Monitoring

Develop recurring customer activity reports to identify inactive accounts, declining purchasing behavior and revenue concentration risks.

## 9. Limitations

- The investigation uses a historical sample dataset rather than live operational business data.
- Month-over-month comparisons may be influenced by seasonality or normal purchasing variability.
- Revenue contributions identify where losses occurred but do not independently establish their underlying causes.
- Inventory availability, competitor activity, marketing campaigns and customer feedback were not available for causal verification.
- Customer inactivity during November does not necessarily represent permanent customer churn.
- Revenue decomposition is an arithmetic attribution method, and the allocation between components depends on the calculation convention.
- Customer, product, category and geographical contributions overlap and should not be added together as independent losses.

## 10. Conclusion

Northwind Traders' November 2014 revenue decline was associated with fewer orders, smaller order values and concentrated losses across important customers, product categories and geographical markets.

The most significant mathematical contributor was lower average order value, accounting for approximately 69.7% of the total decline under the selected decomposition method.

Management should focus on recovering high-value customer accounts, investigating underperforming products and improving purchasing value through targeted commercial initiatives.

The combined Python, MySQL and Tableau workflow provides a reproducible analytical foundation for business performance monitoring and data-driven decision-making.

## 11. Interactive Executive Dashboard

[View the Northwind Revenue Decline Investigation on Tableau Public](https://public.tableau.com/app/profile/jomana.sherif/viz/Northwind_Revenue_Investigation/NorthwindExecutiveIntelligence)

![Northwind Executive Dashboard](../screenshots/Northwind_Executive_Dashboard.png)

---

*Prepared as part of the UneeQ Interns Data Analysis Internship — December 2026.*