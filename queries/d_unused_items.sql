-- Anti-join: heç bir ziyarətdə olmayan məşqlər
SELECT i.item_id, i.title
FROM dim_item AS i
ANTI JOIN fact_visit AS f ON f.item_key = i.item_key
ORDER BY i.item_id