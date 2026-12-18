import sqlite3
import pandas as pd
from scipy.stats import chi2_contingency

conn = sqlite3.connect("ab_test1.db")
df = pd.read_sql("SELECT * FROM marketing_ab", conn)
conn.close()
df = df.drop(columns=["field1"])
df["converted"] = df["converted"].astype(int)

# таблица сопряжённости: группа x конверсия
table = pd.crosstab(df["test_group"], df["converted"])
print(table)

chi2, p_value, dof, expected = chi2_contingency(table, correction=False)
print(f"\nхи-квадрат: {chi2:.2f}")
print(f"p-value: {p_value:.2e}")
print(f"степени свободы: {dof}")
print("\nОжидаемые значения при H0:")
print(pd.DataFrame(expected, index=table.index, columns=table.columns).round(1))
