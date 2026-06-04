
-- 1. Find Top-Selling Food Items

SELECT
    fi.id,
    fi.name AS food_item,
    SUM(oi.quantity) AS total_quantity_sold
FROM food_items fi
JOIN order_items oi
    ON fi.id = oi.food_item_id
GROUP BY fi.id, fi.name
ORDER BY total_quantity_sold DESC;


-- 2. Calculate Total Revenue

SELECT
    SUM(total_amount) AS total_revenue
FROM orders
WHERE status <> 'Cancelled';


-- 3. List Customers With More Than 3 Orders

SELECT
    c.id,
    c.full_name,
    COUNT(o.id) AS total_orders
FROM customers c
JOIN orders o
    ON c.id = o.customer_id
GROUP BY c.id, c.full_name
HAVING COUNT(o.id) > 3
ORDER BY total_orders DESC;


-- 4. Find Most Popular Restaurant

SELECT
    r.id,
    r.name AS restaurant_name,
    COUNT(oi.id) AS total_items_ordered
FROM restaurants r
JOIN food_items fi
    ON r.id = fi.restaurant_id
JOIN order_items oi
    ON fi.id = oi.food_item_id
GROUP BY r.id, r.name
ORDER BY total_items_ordered DESC
LIMIT 1;


-- 5. Daily Order Report

SELECT
    DATE(o.id) AS order_date,
    COUNT(o.id) AS total_orders,
    SUM(o.total_amount) AS total_sales
FROM orders o
GROUP BY DATE(o.created_at)
ORDER BY order_date DESC;


-- 6. Rank Food Items By Sales


SELECT
    fi.id,
    fi.name AS food_item,
    SUM(oi.quantity) AS total_quantity_sold,

    RANK() OVER(
        ORDER BY SUM(oi.quantity) DESC
    ) AS sales_rank

FROM food_items fi
JOIN order_items oi
    ON fi.id = oi.food_item_id

GROUP BY
    fi.id,
    fi.name

ORDER BY sales_rank;