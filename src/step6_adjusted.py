import sqlite3
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

conn = sqlite3.connect("ab_test1.db")
df = pd.read_sql("SELECT * FROM marketing_ab", conn)
conn.close()
df = df.drop(columns=["field1"])
df["converted"] = df["converted"].astype(int)
df["ad"] = (df["test_group"] == "ad").astype(int)

m0 = smf.logit("converted ~ ad", df).fit(disp=0)
m1 = smf.logit("converted ~ ad + C(day) + C(hour)", df).fit(disp=0)

for name, m in [("без поправки", m0), ("с поправкой на день и час", m1)]:
    coef = m.params["ad"]
    lo, hi = m.conf_int().loc["ad"]
    print(f"{name}: OR={np.exp(coef):.3f}, "
          f"95% ДИ [{np.exp(lo):.3f}; {np.exp(hi):.3f}], "
          f"p={m.pvalues['ad']:.2e}")