"""Validate synthetic retail orders and export KPI summaries."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "generated" / "retail_orders.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
if not SOURCE.exists():
    raise SystemExit("Run: python src/generate_data.py")

df = pd.read_csv(SOURCE, parse_dates=["order_date"])
checks = {
    "row_count": len(df),
    "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
    "missing_cells": int(df.isna().sum().sum()),
    "non_positive_amounts": int((df["order_amount"] <= 0).sum()),
    "unknown_statuses": int((~df["status"].isin(["Delivered", "Returned", "Cancelled", "Pending"])).sum()),
}
if checks["duplicate_order_ids"] or checks["missing_cells"] or checks["non_positive_amounts"] or checks["unknown_statuses"]:
    raise ValueError(f"Data quality checks failed: {checks}")

df["month"] = df["order_date"].dt.to_period("M").astype(str)
monthly = df.groupby("month").apply(lambda g: pd.Series({
    "total_orders": len(g),
    "delivered_orders": int((g.status == "Delivered").sum()),
    "returned_orders": int((g.status == "Returned").sum()),
    "cancelled_orders": int((g.status == "Cancelled").sum()),
    "pending_orders": int((g.status == "Pending").sum()),
    "delivered_revenue": round(g.loc[g.status == "Delivered", "order_amount"].sum(), 2),
}), include_groups=False).reset_index()
monthly["delivered_aov"] = (monthly.delivered_revenue / monthly.delivered_orders).round(2)
monthly["return_rate"] = (monthly.returned_orders / (monthly.returned_orders + monthly.delivered_orders)).round(4)
monthly["cancellation_rate"] = (monthly.cancelled_orders / monthly.total_orders).round(4)
monthly["pending_rate"] = (monthly.pending_orders / monthly.total_orders).round(4)
monthly.to_csv(OUT / "monthly_kpis.csv", index=False)

customer = df.groupby("customer_id").agg(
    orders=("order_id", "count"),
    delivered_revenue=("order_amount", lambda s: round(s[df.loc[s.index, "status"].eq("Delivered")].sum(), 2)),
    last_order_date=("order_date", "max"),
).reset_index()
customer.to_csv(OUT / "customer_summary.csv", index=False)
pd.DataFrame([checks]).to_csv(OUT / "data_quality_checks.csv", index=False)
print("PASS — synthetic retail dataset validated")
print(monthly.tail(3).to_string(index=False))
print(f"Outputs: {OUT}")
