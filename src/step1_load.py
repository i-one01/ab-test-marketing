import sqlite3
import pandas as pd

conn = sqlite3.connect("ab_test1.db")
df = pd.read_sql("SELECT * FROM marketing_ab", conn)
conn.close()

# чистим: убираем лишний индекс и переводим converted в число
df = df.drop(columns=["field1"])
df["converted"] = df["converted"].astype(int)

print(df.shape)
print(df.dtypes)
print(df.groupby("test_group")["converted"].agg(["count", "sum", "mean"]))