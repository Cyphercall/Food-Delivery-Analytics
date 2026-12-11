CREATE TABLE IF NOT EXISTS food_delivery_orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_time TEXT,
    customer_id TEXT,
    city TEXT,
    area TEXT,
    restaurant TEXT,
    cuisine TEXT,
    order_status TEXT,
    payment_method TEXT,
    subtotal REAL,
    discount REAL,
    delivery_fee REAL,
    tax REAL,
    order_value REAL,
    delivery_minutes INTEGER,
    distance_km REAL,
    prep_minutes INTEGER,
    rating INTEGER
);

-- Example business questions:
-- 1. Monthly delivered revenue
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(order_value), 2) AS revenue
FROM food_delivery_orders
WHERE order_status = 'Delivered'
GROUP BY month ORDER BY month;

-- 2. Best-performing cuisines
SELECT cuisine, COUNT(*) AS delivered_orders,
       ROUND(SUM(order_value), 2) AS revenue
FROM food_delivery_orders
WHERE order_status = 'Delivered'
GROUP BY cuisine ORDER BY revenue DESC;

-- 3. Delivery performance by city
SELECT city, ROUND(AVG(delivery_minutes),1) AS avg_delivery_minutes,
       ROUND(AVG(rating),2) AS avg_rating
FROM food_delivery_orders
WHERE order_status = 'Delivered'
GROUP BY city ORDER BY avg_delivery_minutes;
