import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(99)
n = 1000

regions    = ["North", "South", "East", "West"]
products   = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
salespersons = ["Alice", "Bob", "Carol", "David", "Emma"]

start = datetime(2023, 1, 1)
dates = [start + timedelta(days=int(d)) for d in np.random.randint(0, 365, n)]

df = pd.DataFrame({
    "OrderID":      range(10001, 10001 + n),
    "Date":         dates,
    "Region":       np.random.choice(regions, n),
    "Product":      np.random.choice(products, n),
    "Salesperson":  np.random.choice(salespersons, n),
    "UnitsSold":    np.random.randint(1, 20, n),
    "UnitPrice":    np.random.choice([299, 599, 999, 1299, 49], n),
    "Discount":     np.round(np.random.choice([0, 0.05, 0.10, 0.15], n), 2),
    "CustomerAge":  np.random.randint(20, 65, n),
    "ReturnFlag":   np.random.choice([0, 1], n, p=[0.92, 0.08]),
})

df["Revenue"] = np.round(df["UnitsSold"] * df["UnitPrice"] * (1 - df["Discount"]), 2)
df["Month"]   = df["Date"].dt.month
df["Quarter"] = df["Date"].dt.quarter
df["Date"]    = df["Date"].dt.strftime("%Y-%m-%d")

df.to_csv("data/sales.csv", index=False)
print(f"Generated {n} sales records → data/sales.csv")
print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
