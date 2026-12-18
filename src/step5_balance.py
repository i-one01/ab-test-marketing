import sqlite3
import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency

conn = sqlite3.connect("ab_test1.db")
df = pd.read_sql("SELECT * FROM marketing_ab", conn)
conn.close()
df = df.drop(columns=["field1"])
df["converted"] = df["converted"].astype(int)

def check_balance(col):
    table = pd.crosstab(df[col], df["test_group"])
    chi2, p, dof, _ = chi2_contingency(table)
    n = table.to_numpy().sum()
    # Cramer's V: сила связи от 0 до 1
    v = np.sqrt(chi2 / (n * (min(table.shape) - 1)))
    print(f"{col}: хи-квадрат={chi2:.1f}, p-value={p:.2e}, df={dof}, Cramér's V={v:.4f}")

check_balance("day")
check_balance("hour")