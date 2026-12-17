-- Ən çox dəyişikliyi olan şəxs(lər)in bütün versiyaları
WITH counts AS (
    SELECT person_id, count(*) AS versions
    FROM dim_person
    GROUP BY person_id
)
SELECT p.person_id, p.person_key, p.branch, p.plan_name,
       p.valid_from, p.valid_to, p.is_current
FROM dim_person AS p
JOIN counts AS c USING (person_id)
WHERE c.versions = (SELECT max(versions) FROM counts)
ORDER BY p.person_id, p.valid_from