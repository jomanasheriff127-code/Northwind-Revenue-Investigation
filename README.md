# Northwind Traders | Revenue Decline Investigation

An end-to-end business intelligence and root-cause investigation of the November 2014 revenue decline using Python, MySQL and Tableau.

**UneeQ Interns — Data Analysis Internship | Task 3**

![Python](https://img.shields.io/badge/Python-Data%20Analysis-3776AB)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1)
![Tableau](https://img.shields.io/badge/Tableau-Business%20Intelligence-E97627)
![Status](https://img.shields.io/badge/Status-Completed-23483B)

## Executive Dashboard

[View the Interactive Tableau Dashboard](https://public.tableau.com/app/profile/jomana.sherif/viz/Northwind_Revenue_Investigation/NorthwindExecutiveIntelligence)

![Executive Dashboard](screenshots/Northwind_Executive_Dashboard.png)

## Business Problem

Northwind Traders experienced a 34.78% decline in net revenue between October and November 2014.

This project investigates the financial and operational contributors to the decline, identifies underperforming business segments and develops actionable management recommendations.

## Project Objectives

- Validate and prepare relational business data.
- Build a structured MySQL analytical database.
- Evaluate historical revenue performance.
- Identify revenue losses across customers, products, categories and countries.
- Investigate changes in customer purchasing activity.
- Decompose revenue changes into order volume and order value effects.
- Develop an executive business intelligence dashboard.
- Translate analytical findings into strategic recommendations.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and advanced analysis |
| Pandas | Data cleaning, transformation and aggregation |
| NumPy | Numerical calculations |
| Matplotlib | Analytical visualizations |
| MySQL | Relational database and SQL analysis |
| Tableau Public | Interactive business intelligence dashboard |
| VS Code | Project development |
| Git and GitHub | Version control and project documentation |

## Dataset

The project uses the historical Northwind relational sample dataset.

| Table | Records |
|---|---:|
| Categories | 8 |
| Customers | 91 |
| Employees | 9 |
| Order Details | 2,155 |
| Orders | 830 |
| Products | 77 |
| Shippers | 3 |
| **Total** | **3,173** |

The dataset supports transaction-level analysis across customer accounts, product portfolios, geographical markets and sales performance.

## Analytical Workflow

### 1. Data Inspection and Cleaning

- Dataset inspection and structural validation
- Primary key validation
- Foreign key integrity checks
- Missing value analysis
- Numerical validation
- Date consistency checks
- Cleaned dataset preparation

### 2. MySQL Database Development

- Relational database creation
- Table creation and data import
- Analytical view development
- Monthly performance analysis
- Revenue contribution analysis
- Customer activity segmentation

### 3. Advanced Python Analysis

- Revenue decomposition
- Customer revenue contribution
- Product revenue contribution
- Country-category contribution analysis
- Customer activity classification
- Analytical chart generation
- Export of ten Tableau-ready analytical datasets

### 4. Tableau Business Intelligence

The executive dashboard contains four KPI cards and seven analytical visualizations:

- Monthly Revenue Trend
- Category Revenue Impact
- Country Revenue Impact
- Customer Revenue Impact
- Product Revenue Impact
- Customer Activity Analysis
- Revenue Decomposition

The dashboard also presents strategic business recommendations.

## Key Performance Indicators

| Metric | October 2014 | November 2014 | Change |
|---|---:|---:|---:|
| Net Revenue | 66,749.23 | 43,533.81 | -34.78% |
| Total Orders | 38 | 34 | -10.53% |
| Active Customers | 28 | 27 | -3.57% |
| Units Sold | 2,679 | 1,856 | -30.72% |
| Average Order Value | 1,756.56 | 1,280.41 | -27.11% |

**Total Revenue Decline: 23,215.42**

## Key Analytical Findings

### Revenue Decomposition

| Driver | Revenue Impact | Contribution |
|---|---:|---:|
| Fewer Orders | -7,026.23 | 30.3% |
| Lower Average Order Value | -16,189.18 | 69.7% |

Lower average order values accounted for the largest share of the revenue decline under the selected decomposition method.

### Product Category Performance

Meat & Poultry experienced the largest category revenue decline of 13,174.64.

### Geographical Performance

Germany and the USA recorded the largest negative revenue contributions:

- Germany: -17,439.63
- USA: -9,926.65

Switzerland partially offset these losses with revenue growth of 7,478.28.

### Customer Revenue Concentration

QUICK-Stop and Save-a-lot Markets experienced a combined revenue reduction of 18,799.63.

### Customer Activity

| Customer Status | Count |
|---|---:|
| Retained | 13 |
| Inactive in November | 15 |
| Newly Active in November | 14 |

Newly active customers generated additional revenue, but this was insufficient to offset losses from retained and inactive customers.

## Business Recommendations

1. Recover high-value customer accounts through targeted outreach.
2. Investigate product availability and demand within Meat & Poultry.
3. Improve average order value through product bundling and cross-selling.
4. Prioritize revenue recovery in Germany and the USA.
5. Establish recurring customer activity and performance monitoring.

## Project Structure

```text
UneeQ-Task-3/
├── dashboard/
│   └── Northwind_Revenue_Investigation.twbx
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
│   ├── figures/
│   ├── data_quality_report.txt
│   ├── python_analysis.txt
│   ├── root_cause_analysis.txt
│   └── executive_memo.md
├── screenshots/
│   └── Northwind_Executive_Dashboard.png
├── scripts/
│   ├── 01_data_inspection.py
│   ├── 02_data_cleaning.py
│   ├── 03_import_mysql.py
│   └── 04_advanced_analysis.py
├── sql/
├── .gitignore
├── requirements.txt
└── README.md
```

## Project Documentation

- [Executive Investigation Memo](reports/executive_memo.md)
- [Data Quality Report](reports/data_quality_report.txt)
- [SQL Root-Cause Analysis](reports/root_cause_analysis.txt)
- [Advanced Python Analysis](reports/python_analysis.txt)
- [Download Tableau Workbook](dashboard/Northwind_Revenue_Investigation.twbx)

## Running the Project

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Run the data inspection and cleaning scripts:

```bash
python scripts/01_data_inspection.py
python scripts/02_data_cleaning.py
```

Configure your local MySQL connection and execute the database creation script before importing the cleaned datasets.

```bash
python scripts/03_import_mysql.py
```

Execute the remaining SQL analytical scripts in numerical order.

Run the advanced analysis:

```bash
python scripts/04_advanced_analysis.py
```

Open the packaged Tableau workbook using Tableau Public Desktop, or access the published interactive dashboard.

## Limitations

- The analysis is based on a historical sample dataset.
- Revenue contributions identify analytical drivers but do not independently establish underlying business causes.
- Inventory availability, competitor activity and customer feedback were unavailable.
- Monthly customer inactivity does not necessarily represent permanent churn.
- Revenue decomposition results depend on the selected calculation convention.

## Skills Demonstrated

- Data cleaning and validation
- Relational database management
- SQL querying
- Exploratory data analysis
- Revenue decomposition
- Business performance analysis
- Data visualization
- Executive reporting
- Business intelligence
- Strategic recommendation development

## Author

**Jomana Sherif**

Business Informatics Student — German International University (GIU)

UneeQ Interns | Data Analysis Internship | Batch 36

December 2026

---

Developed as part of the UneeQ Interns Data Analysis Internship.