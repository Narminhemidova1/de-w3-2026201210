WITH item_month AS (
    SELECT d.month_no, i.title, sum(f.revenue) AS revenue
    FROM fact_visit AS f
    JOIN dim_date AS d USING (date_key)
    JOIN dim_item AS i USING (item_key)
    GROUP BY d.month_no, i.title
)
SELECT month_no, title, revenue,
       rank() OVER (PARTITION BY month_no ORDER BY revenue DESC) AS place
FROM item_month
QUALIFY place <= 3
ORDER BY month_no, place, title