import pandas as pd

df = pd.read_excel("E-Commerce DataSet.xlsx")
df.to_csv("orders.csv", index=False)

print("Rows:", len(df))

