-- Filial = üzvün filialı. SCD2: ziyarət anındakı, SCD1: cari filial
WITH scd2 AS (
    SELECT p.branch, sum(f.revenue) AS revenue
    FROM fact_visit AS f
    JOIN dim_person AS p USING (person_key)
    GROUP BY p.branch
),
scd1 AS (
    SELECT cur.branch, sum(f.revenue) AS revenue
    FROM fact_visit AS f
    JOIN dim_person AS old USING (person_key)
    JOIN dim_person AS cur ON cur.person_id = old.person_id AND cur.is_current
    GROUP BY cur.branch
)
SELECT branch,
       scd2.revenue AS scd2_revenue,
       scd1.revenue AS scd1_revenue,
       scd1.revenue - scd2.revenue AS difference
FROM scd2
JOIN scd1 USING (branch)
ORDER BY branch