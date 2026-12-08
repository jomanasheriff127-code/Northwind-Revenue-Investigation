USE northwind_analytics;

SET @previous_month = '2014-10';
SET @current_month = '2014-11';


-- 1. Compare overall business performance

SELECT
    yearMonth,
    COUNT(DISTINCT orderID) AS totalOrders,
    COUNT(DISTINCT customerID) AS activeCustomers,
    SUM(quantity) AS unitsSold,

    ROUND(SUM(grossRevenue), 2) AS grossRevenue,
    ROUND(SUM(discountAmount), 2) AS discounts,
    ROUND(SUM(netRevenue), 2) AS netRevenue,

    ROUND(
        SUM(netRevenue) / COUNT(DISTINCT orderID),
        2
    ) AS averageOrderValue,

    ROUND(
        SUM(discountAmount) /
        NULLIF(SUM(grossRevenue), 0) * 100,
        2
    ) AS effectiveDiscountRate,

    ROUND(
        SUM(quantity) / COUNT(DISTINCT orderID),
        2
    ) AS unitsPerOrder

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY yearMonth
ORDER BY yearMonth;


-- 2. Product category contribution

SELECT
    categoryName,

    ROUND(SUM(CASE
        WHEN yearMonth = @previous_month
        THEN netRevenue ELSE 0
    END), 2) AS octoberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE 0
    END), 2) AS novemberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE -netRevenue
    END), 2) AS revenueChange

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY categoryName
ORDER BY revenueChange ASC;


-- 3. Country contribution

SELECT
    customerCountry,

    ROUND(SUM(CASE
        WHEN yearMonth = @previous_month
        THEN netRevenue ELSE 0
    END), 2) AS octoberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE 0
    END), 2) AS novemberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE -netRevenue
    END), 2) AS revenueChange

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY customerCountry
ORDER BY revenueChange ASC;


-- 4. Top 10 products contributing to the decline

SELECT
    productID,
    productName,
    categoryName,

    ROUND(SUM(CASE
        WHEN yearMonth = @previous_month
        THEN netRevenue ELSE 0
    END), 2) AS octoberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE 0
    END), 2) AS novemberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE -netRevenue
    END), 2) AS revenueChange

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY productID, productName, categoryName

HAVING revenueChange < 0

ORDER BY revenueChange ASC

LIMIT 10;


-- 5. Top 10 customers contributing to the decline

SELECT
    customerID,
    customerName,
    customerCountry,

    ROUND(SUM(CASE
        WHEN yearMonth = @previous_month
        THEN netRevenue ELSE 0
    END), 2) AS octoberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE 0
    END), 2) AS novemberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE -netRevenue
    END), 2) AS revenueChange

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY customerID, customerName, customerCountry

HAVING revenueChange < 0

ORDER BY revenueChange ASC

LIMIT 10;


-- 6. Employee sales performance

SELECT
    employeeID,
    employeeName,

    ROUND(SUM(CASE
        WHEN yearMonth = @previous_month
        THEN netRevenue ELSE 0
    END), 2) AS octoberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE 0
    END), 2) AS novemberRevenue,

    ROUND(SUM(CASE
        WHEN yearMonth = @current_month
        THEN netRevenue ELSE -netRevenue
    END), 2) AS revenueChange

FROM vw_sales_analytics

WHERE yearMonth IN (
    @previous_month, @current_month
)

GROUP BY employeeID, employeeName
ORDER BY revenueChange ASC;


-- 7. Customer activity analysis

WITH customer_activity AS (

    SELECT
        customerID,

        MAX(CASE
            WHEN yearMonth = @previous_month
            THEN 1 ELSE 0
        END) AS octoberActive,

        MAX(CASE
            WHEN yearMonth = @current_month
            THEN 1 ELSE 0
        END) AS novemberActive,

        SUM(CASE
            WHEN yearMonth = @previous_month
            THEN netRevenue ELSE 0
        END) AS octoberRevenue,

        SUM(CASE
            WHEN yearMonth = @current_month
            THEN netRevenue ELSE 0
        END) AS novemberRevenue

    FROM vw_sales_analytics

    WHERE yearMonth IN (
        @previous_month, @current_month
    )

    GROUP BY customerID
),

customer_segments AS (

    SELECT
        *,

        CASE
            WHEN octoberActive = 1
             AND novemberActive = 1
                THEN 'Retained customers'

            WHEN octoberActive = 1
             AND novemberActive = 0
                THEN 'Inactive in November'

            WHEN octoberActive = 0
             AND novemberActive = 1
                THEN 'Newly active in November'

        END AS customerStatus

    FROM customer_activity
)

SELECT
    customerStatus,
    COUNT(*) AS customerCount,

    ROUND(SUM(octoberRevenue), 2)
        AS octoberRevenue,

    ROUND(SUM(novemberRevenue), 2)
        AS novemberRevenue,

    ROUND(
        SUM(novemberRevenue - octoberRevenue),
        2
    ) AS revenueChange

FROM customer_segments

GROUP BY customerStatus
ORDER BY revenueChange ASC;