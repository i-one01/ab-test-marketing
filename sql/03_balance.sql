-- 03. Баланс групп по дню недели и часу
-- Доля каждого дня (часа) внутри своей группы. SUM(...) OVER (PARTITION BY ...)
-- считает итог по группе и оставляет все строки на месте.

-- 3.1 По дням
WITH counts AS (
    SELECT day, test_group, COUNT(*) AS users
    FROM marketing_ab
    GROUP BY day, test_group
)
SELECT day, test_group, users,
       ROUND(100.0 * users / SUM(users) OVER (PARTITION BY test_group), 2) AS pct_in_group
FROM counts
ORDER BY day, test_group;

-- 3.2 По часам
WITH counts AS (
    SELECT hour, test_group, COUNT(*) AS users
    FROM marketing_ab
    GROUP BY hour, test_group
)
SELECT hour, test_group, users,
       ROUND(100.0 * users / SUM(users) OVER (PARTITION BY test_group), 2) AS pct_in_group
FROM counts
ORDER BY hour, test_group;
