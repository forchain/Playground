-- Find the latest sale date so the "last week" is defined relative to the data, not a fixed calendar.
WITH last_date AS (SELECT MAX(sale_date) AS d FROM sales), totals AS (
  -- Aggregate only sales that fall within the 7-day window ending at the latest date.
  SELECT product, store_id, SUM(quantity) AS total_sales FROM sales, last_date
  WHERE sale_date >= date(d, '-6 days') AND sale_date <= d GROUP BY product, store_id
), ranked AS (
  -- DENSE_RANK keeps every store that ties for first place within each product.
  SELECT *, DENSE_RANK() OVER (PARTITION BY product ORDER BY total_sales DESC) AS rn FROM totals
)
SELECT product, store_id, total_sales FROM ranked WHERE rn = 1 ORDER BY product, store_id;
