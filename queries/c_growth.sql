WITH monthly AS (
    SELECT b.branch_name, d.month_no, sum(f.revenue) AS revenue
    FROM fact_visit AS f
    JOIN dim_date AS d USING (date_key)
    JOIN dim_branch AS b USING (branch_key)
    GROUP BY b.branch_name, d.month_no
),
with_prev AS (
    SELECT *, lag(revenue) OVER (PARTITION BY branch_name ORDER BY month_no) AS prev_revenue
    FROM monthly
)
SELECT branch_name, month_no, revenue, prev_revenue,
       round(100.0 * (revenue - prev_revenue) / prev_revenue, 2) AS growth_pct
FROM with_prev
ORDER BY branch_name, month_no