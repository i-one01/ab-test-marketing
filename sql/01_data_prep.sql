-- 01. Подготовка данных (DB Browser for SQLite)
-- Таблица marketing_ab импортирована из marketing_AB.csv
-- (File -> Import -> Table from CSV file, "Column names in first line").
--
-- Проблема 1: названия колонок в CSV содержали пробелы, запросы не выполнялись.
-- Колонки переименованы вручную в DB Browser (Modify Table) к виду:
--   user_id, test_group, converted, total, day, hour
-- Безымянная колонка с индексом строки импортировалась как field1 (в анализе не нужна).

-- Проблема 2: converted импортирован как текст 'True' / 'False'.
-- Проверяем значения:
SELECT converted, COUNT(*) FROM marketing_ab GROUP BY converted;

-- Переводим в 1/0 (после выполнения нажать Write Changes, Ctrl+S):
UPDATE marketing_ab
SET converted = CASE converted WHEN 'True' THEN 1 ELSE 0 END;

-- Примечание: колонка при импорте получила текстовый тип, поэтому значения
-- остались строками '0'/'1'. В Python они приводятся к int (src/common.py).
