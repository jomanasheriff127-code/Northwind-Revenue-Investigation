USE northwind_analytics;

CREATE OR REPLACE VIEW vw_sales_analytics AS

SELECT
    o.orderID,
    o.orderDate,
    YEAR(o.orderDate) AS orderYear,
    MONTH(o.orderDate) AS orderMonth,
    DATE_FORMAT(o.orderDate, '%Y-%m') AS yearMonth,

    c.customerID,
    c.companyName AS customerName,
    c.city AS customerCity,
    c.country AS customerCountry,

    p.productID,
    p.productName,
    cat.categoryID,
    cat.categoryName,
    p.discontinued,

    e.employeeID,
    e.employeeName,

    s.shipperID,
    s.companyName AS shipperName,

    od.unitPrice,
    od.quantity,
    od.discount,

    od.unitPrice * od.quantity AS grossRevenue,

    od.unitPrice * od.quantity * od.discount
        AS discountAmount,

    od.unitPrice * od.quantity * (1 - od.discount)
        AS netRevenue,

    o.requiredDate,
    o.shippedDate,
    o.shippingStatus,

    DATEDIFF(o.shippedDate, o.orderDate)
        AS shippingDays,

    CASE
        WHEN o.shippedDate IS NULL THEN 'Unknown'
        WHEN o.shippedDate > o.requiredDate THEN 'Late'
        ELSE 'On Time'
    END AS deliveryPerformance

FROM order_details od

JOIN orders o
    ON od.orderID = o.orderID

JOIN customers c
    ON o.customerID = c.customerID

JOIN products p
    ON od.productID = p.productID

JOIN categories cat
    ON p.categoryID = cat.categoryID

JOIN employees e
    ON o.employeeID = e.employeeID

JOIN shippers s
    ON o.shipperID = s.shipperID;


-- Validate the analytical view
SELECT
    COUNT(*) AS totalOrderLines,
    COUNT(DISTINCT orderID) AS totalOrders,
    COUNT(DISTINCT customerID) AS activeCustomers,
    ROUND(SUM(grossRevenue), 2) AS grossRevenue,
    ROUND(SUM(discountAmount), 2) AS totalDiscounts,
    ROUND(SUM(netRevenue), 2) AS netRevenue
FROM vw_sales_analytics;