WITH monthly AS (
    SELECT b.branch_name, d.month_no,
           count(*) AS visits, sum(f.revenue) AS revenue
    FROM fact_visit AS f
    JOIN dim_date AS d USING (date_key)
    JOIN dim_branch AS b USING (branch_key)
    GROUP BY b.branch_name, d.month_no
)
SELECT * FROM monthly
ORDER BY branch_name, month_no