from pathlib import Path
from getpass import getpass

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[1]

PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

FIGURES.mkdir(parents=True, exist_ok=True)

# 1. Connect to MySQL
password = getpass("Enter MySQL root password: ")

url = URL.create(
    "mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="northwind_analytics"
)

engine = create_engine(url)

# 2. Load the analytical view
df = pd.read_sql(
    "SELECT * FROM vw_sales_analytics",
    engine
)

engine.dispose()

df["orderDate"] = pd.to_datetime(df["orderDate"])

# Shipped date measures dispatch, not actual delivery
df = df.rename(columns={
    "deliveryPerformance": "shippingTimeliness"
})

print("Total records loaded:", len(df))

assert len(df) == 2155
assert df["orderID"].nunique() == 830

# 3. Define investigation period
previous_month = "2014-10"
current_month = "2014-11"

case = df[
    df["yearMonth"].isin([
        previous_month,
        current_month
    ])
].copy()

# Use only information available by November 2014
historical = df[
    (df["orderDate"] >= "2013-08-01") &
    (df["orderDate"] < "2014-12-01")
].copy()

# 4. Monthly performance
monthly = historical.groupby("yearMonth").agg(
    revenue=("netRevenue", "sum"),
    orders=("orderID", "nunique"),
    customers=("customerID", "nunique"),
    unitsSold=("quantity", "sum"),
    grossRevenue=("grossRevenue", "sum"),
    discounts=("discountAmount", "sum")
).reset_index()

monthly["averageOrderValue"] = (
    monthly["revenue"] / monthly["orders"]
)

monthly["growthPercentage"] = (
    monthly["revenue"].pct_change() * 100
)

monthly["effectiveDiscountRate"] = (
    monthly["discounts"] /
    monthly["grossRevenue"] * 100
)

# 5. Revenue decomposition
october = monthly[
    monthly["yearMonth"] == previous_month
].iloc[0]

november = monthly[
    monthly["yearMonth"] == current_month
].iloc[0]

volume_effect = (
    november["orders"] - october["orders"]
) * october["averageOrderValue"]

order_value_effect = (
    november["averageOrderValue"] -
    october["averageOrderValue"]
) * november["orders"]

total_change = (
    november["revenue"] - october["revenue"]
)

print("\nREVENUE DECOMPOSITION")
print("=" * 55)

print(f"Order volume effect: {volume_effect:,.2f}")
print(f"Order value effect: {order_value_effect:,.2f}")
print(f"Total revenue change: {total_change:,.2f}")

assert np.isclose(
    volume_effect + order_value_effect,
    total_change
)

# 6. Revenue contribution function
def contribution(columns):

    result = case.pivot_table(
        index=columns,
        columns="yearMonth",
        values="netRevenue",
        aggfunc="sum",
        fill_value=0
    )

    result = result.reindex(
        columns=[previous_month, current_month],
        fill_value=0
    ).reset_index()

    result = result.rename(columns={
        previous_month: "octoberRevenue",
        current_month: "novemberRevenue"
    })

    result["revenueChange"] = (
        result["novemberRevenue"] -
        result["octoberRevenue"]
    )

    return result.sort_values("revenueChange")


categories = contribution(["categoryName"])

countries = contribution(["customerCountry"])

products = contribution([
    "productID",
    "productName",
    "categoryName"
])

customers = contribution([
    "customerID",
    "customerName",
    "customerCountry"
])

# 7. Deeper analysis: country and product category
country_category = contribution([
    "customerCountry",
    "categoryName"
])

print("\nTOP COUNTRY-CATEGORY REVENUE LOSSES")
print("=" * 55)

print(
    country_category.head(10)
    .round(2)
    .to_string(index=False)
)

# 8. Customer purchasing activity
activity = case.groupby(
    ["customerID", "customerName", "yearMonth"]
)["netRevenue"].sum().unstack(fill_value=0)

activity = activity.reindex(
    columns=[previous_month, current_month],
    fill_value=0
)

activity = activity.reset_index()

activity = activity.rename(columns={
    previous_month: "octoberRevenue",
    current_month: "novemberRevenue"
})

presence = pd.crosstab(
    case["customerID"],
    case["yearMonth"]
).reindex(
    columns=[previous_month, current_month],
    fill_value=0
)

oct_active = activity["customerID"].map(
    presence[previous_month]
).gt(0)

nov_active = activity["customerID"].map(
    presence[current_month]
).gt(0)

activity["customerStatus"] = np.select(
    [
        oct_active & nov_active,
        oct_active & ~nov_active
    ],
    [
        "Retained",
        "Inactive in November"
    ],
    default="Newly active in November"
)

activity["revenueChange"] = (
    activity["novemberRevenue"] -
    activity["octoberRevenue"]
)

# 9. Export Tableau-ready datasets
exports = {
    "sales_analytics": df,
    "historical_sales": historical,
    "monthly_performance": monthly,
    "case_period_sales": case,
    "category_contribution": categories,
    "country_contribution": countries,
    "product_contribution": products,
    "customer_contribution": customers,
    "country_category_contribution": country_category,
    "customer_activity": activity
}

print("\nEXPORTING ANALYTICAL DATASETS")

for name, data in exports.items():

    data.to_csv(
        PROCESSED / f"{name}.csv",
        index=False
    )

    print(f"Saved {name}.csv: {len(data)} rows")

# 10. Visualization: monthly revenue trend
plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(14, 6))

ax.plot(
    monthly["yearMonth"],
    monthly["revenue"],
    marker="o",
    color="#2563EB",
    linewidth=2.5
)

ax.scatter(
    current_month,
    november["revenue"],
    color="#DC2626",
    s=120,
    zorder=5
)

ax.set_title(
    "Northwind Traders - Monthly Revenue Trend",
    fontsize=16,
    fontweight="bold"
)

ax.set_ylabel("Net Revenue")
ax.set_xlabel("Month")

plt.xticks(rotation=45)
plt.tight_layout()

fig.savefig(
    FIGURES / "monthly_revenue_trend.png",
    dpi=300
)

plt.close(fig)

# 11. Revenue contribution visualizations
def contribution_chart(data, label, title, filename):

    chart = data.sort_values("revenueChange")

    colors = [
        "#DC2626" if value < 0 else "#16A34A"
        for value in chart["revenueChange"]
    ]

    fig, ax = plt.subplots(figsize=(12, 7))

    ax.barh(
        chart[label],
        chart["revenueChange"],
        color=colors
    )

    ax.axvline(0, color="black", linewidth=0.8)

    ax.set_title(
        title,
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Net Revenue Change")

    plt.tight_layout()

    fig.savefig(
        FIGURES / filename,
        dpi=300
    )

    plt.close(fig)


contribution_chart(
    categories,
    "categoryName",
    "Revenue Change by Product Category",
    "category_revenue_change.png"
)

contribution_chart(
    countries,
    "customerCountry",
    "Revenue Change by Country",
    "country_revenue_change.png"
)

contribution_chart(
    customers.head(10),
    "customerName",
    "Top 10 Customer Revenue Losses",
    "customer_revenue_loss.png"
)

print("\nADVANCED ANALYSIS COMPLETED")
print("Tableau datasets and charts generated.")