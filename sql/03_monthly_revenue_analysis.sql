USE northwind_analytics;

-- 1. Monthly business performance
WITH monthly_performance AS (

    SELECT
        yearMonth,
        ROUND(SUM(netRevenue), 2) AS revenue,
        COUNT(DISTINCT orderID) AS totalOrders,
        COUNT(DISTINCT customerID) AS activeCustomers,
        SUM(quantity) AS unitsSold,

        ROUND(
            SUM(netRevenue) / COUNT(DISTINCT orderID),
            2
        ) AS averageOrderValue

    FROM vw_sales_analytics

    -- Exclude potentially incomplete boundary months
    WHERE orderDate >= '2013-08-01'
      AND orderDate < '2015-05-01'

    GROUP BY yearMonth
),

monthly_comparison AS (

    SELECT
        *,
        LAG(revenue) OVER (
            ORDER BY yearMonth
        ) AS previousRevenue

    FROM monthly_performance
)

SELECT
    yearMonth,
    revenue,
    previousRevenue,

    ROUND(
        revenue - previousRevenue, 2
    ) AS revenueChange,

    ROUND(
        (revenue - previousRevenue)
        / NULLIF(previousRevenue, 0) * 100,
        2
    ) AS growthPercentage,

    totalOrders,
    activeCustomers,
    unitsSold,
    averageOrderValue,

    CASE
        WHEN previousRevenue IS NULL THEN 'Baseline'
        WHEN revenue < previousRevenue THEN 'Decline'
        WHEN revenue > previousRevenue THEN 'Growth'
        ELSE 'Stable'
    END AS performanceStatus

FROM monthly_comparison

ORDER BY yearMonth;