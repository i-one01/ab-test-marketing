-- 04. Зависит ли конверсия от дня недели и часа?

-- 4.1 По дням
SELECT day,
       ROUND(AVG(converted) * 100, 3) AS cr_pct,
       COUNT(*)                       AS users
FROM marketing_ab
GROUP BY day
ORDER BY cr_pct DESC;

-- 4.2 По часам
SELECT hour,
       ROUND(AVG(converted) * 100, 3) AS cr_pct,
       COUNT(*)                       AS users
FROM marketing_ab
GROUP BY hour
ORDER BY hour;
