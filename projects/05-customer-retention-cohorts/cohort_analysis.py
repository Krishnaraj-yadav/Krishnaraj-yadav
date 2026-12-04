"""Synthetic customer retention cohort analysis demo."""
import numpy as np
import pandas as pd

def make_data(seed=21, customers=240):
    rng = np.random.default_rng(seed)
    rows = []
    start = pd.Timestamp("2025-01-01")
    for cid in range(1, customers + 1):
        first_month = int(rng.integers(0, 8))
        orders = int(rng.integers(1, 9))
        for _ in range(orders):
            month = min(11, first_month + int(rng.integers(0, 5)))
            day = int(rng.integers(1, 27))
            rows.append({"customer_id": f"C{cid:04d}", "order_date": start + pd.DateOffset(months=month, days=day), "revenue": round(float(rng.uniform(250, 4500)), 2)})
    return pd.DataFrame(rows).sort_values("order_date")

def analyse(df):
    df = df.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["customer_id", "order_date", "revenue"])
    df = df[df["revenue"] > 0].drop_duplicates()
    df["order_month"] = df["order_date"].dt.to_period("M")
    first = df.groupby("customer_id")["order_month"].min().rename("cohort_month")
    df = df.join(first, on="customer_id")
    df["period_index"] = (df["order_month"].dt.year - df["cohort_month"].dt.year) * 12 + (df["order_month"].dt.month - df["cohort_month"].dt.month)
    cohort_counts = df.groupby(["cohort_month", "period_index"])["customer_id"].nunique().unstack(fill_value=0)
    cohort_size = cohort_counts.iloc[:, 0]
    retention = cohort_counts.div(cohort_size, axis=0).round(3)
    customer = df.groupby("customer_id").agg(orders=("order_date", "count"), revenue=("revenue", "sum"), first_order=("order_date", "min"), last_order=("order_date", "max"))
    customer["avg_order_value"] = (customer["revenue"] / customer["orders"]).round(2)
    return retention, customer.sort_values("revenue", ascending=False)

if __name__ == "__main__":
    transactions = make_data()
    matrix, customers = analyse(transactions)
    print("\nCOHORT RETENTION (fraction of original cohort)")
    print(matrix.to_string())
    print("\nTOP CUSTOMERS BY SYNTHETIC REVENUE")
    print(customers.head(10).round(2).to_string())
