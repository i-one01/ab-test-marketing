import sqlite3
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

conn = sqlite3.connect("ab_test1.db")
df = pd.read_sql("SELECT * FROM marketing_ab", conn)
conn.close()
df = df.drop(columns=["field1"])
df["converted"] = df["converted"].astype(int)

# числа по группам
ad = df[df["test_group"] == "ad"]["converted"]
psa = df[df["test_group"] == "psa"]["converted"]

conversions = [ad.sum(), psa.sum()]
users = [len(ad), len(psa)]

p_ad = conversions[0] / users[0]
p_psa = conversions[1] / users[1]
print(f"Конверсия ad:  {p_ad:.4%}")
print(f"Конверсия psa: {p_psa:.4%}")
print(f"Разница (ad - psa): {(p_ad - p_psa) * 100:.3f} п.п.")

# z-тест
z, p_value = proportions_ztest(conversions, users, alternative="two-sided")
print(f"\nz-статистика: {z:.3f}")
print(f"p-value: {p_value:.2e}")

# доверительный интервал для разницы
low, high = confint_proportions_2indep(
    conversions[0], users[0], conversions[1], users[1],
    method="wald", compare="diff", alpha=0.05
)
print(f"95% ДИ для разницы: [{low * 100:.3f}; {high * 100:.3f}] п.п.")