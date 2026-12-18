-- 02. Первичный анализ

-- 2.1 Размеры групп, число конверсий, конверсия в процентах
SELECT test_group,
       COUNT(*)                          AS users,
       SUM(converted)                    AS conversions,
       ROUND(AVG(converted) * 100, 3)    AS cr_pct
FROM marketing_ab
GROUP BY test_group;

-- 2.2 Дубликаты пользователей
SELECT COUNT(*)                AS total_rows,
       COUNT(DISTINCT user_id) AS unique_users
FROM marketing_ab;

-- 2.3 Пропуски
SELECT SUM(converted IS NULL) AS null_conv,
       SUM(total IS NULL)     AS null_ads,
       SUM(day IS NULL)       AS null_day,
       SUM(hour IS NULL)      AS null_hour
FROM marketing_ab;
