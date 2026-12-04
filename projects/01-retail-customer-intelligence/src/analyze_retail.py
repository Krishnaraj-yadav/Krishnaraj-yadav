"""Validate synthetic retail orders and export KPI summaries."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "generated" / "retail_orders.csv"
OUT = ROOT / "outputs"
REQUIRED = {"order_id", "customer_id", "order_date", "order_amount", "status"}
VALID_STATUSES = {"Delivered", "Returned", "Cancelled", "Pending"}


def analyze(df):
    missing_columns = REQUIRED.difference(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing_columns))}")

    d = df.copy()
    d["order_date"] = pd.to_datetime(d["order_date"], errors="coerce")
    d["order_amount"] = pd.to_numeric(d["order_amount"], errors="coerce")
    checks = {
        "row_count": len(d),
        "duplicate_order_ids": int(d["order_id"].duplicated().sum()),
        "missing_required_values": int(d[list(REQUIRED)].isna().sum().sum()),
        "invalid_dates": int(d["order_date"].isna().sum()),
        "non_positive_amounts": int((d["order_amount"] <= 0).sum()),
        "unknown_statuses": int((~d["status"].isin(VALID_STATUSES)).sum()),
    }
    if d.empty:
        raise ValueError("Retail input contains no rows.")
    if any(checks[k] for k in checks if k != "row_count"):
        raise ValueError(f"Data quality checks failed: {checks}")

    d["month"] = d["order_date"].dt.to_period("M").astype(str)
    rows = []
    for month, group in d.groupby("month"):
        delivered = group["status"].eq("Delivered")
        returned = group["status"].eq("Returned")
        cancelled = group["status"].eq("Cancelled")
        pending = group["status"].eq("Pending")
        delivered_count = int(delivered.sum())
        returned_count = int(returned.sum())
        rows.append({
            "month": month,
            "total_orders": len(group),
            "delivered_orders": delivered_count,
            "returned_orders": returned_count,
            "cancelled_orders": int(cancelled.sum()),
            "pending_orders": int(pending.sum()),
            "delivered_revenue": round(float(group.loc[delivered, "order_amount"].sum()), 2),
            "delivered_aov": round(float(group.loc[delivered, "order_amount"].sum()) / delivered_count, 2) if delivered_count else 0.0,
            "return_rate": round(returned_count / (returned_count + delivered_count), 4) if returned_count + delivered_count else 0.0,
            "cancellation_rate": round(float(cancelled.mean()), 4),
            "pending_rate": round(float(pending.mean()), 4),
        })
    monthly = pd.DataFrame(rows)
    customer = d.assign(
        delivered_amount=d["order_amount"].where(d["status"].eq("Delivered"), 0)
    ).groupby("customer_id").agg(
        orders=("order_id", "nunique"),
        delivered_revenue=("delivered_amount", "sum"),
        last_order_date=("order_date", "max"),
    ).reset_index()
    return checks, monthly, customer


def main():
    if not SOURCE.exists():
        raise SystemExit("Run: python src/generate_data.py")
    OUT.mkdir(exist_ok=True)
    checks, monthly, customer = analyze(pd.read_csv(SOURCE))
    monthly.to_csv(OUT / "monthly_kpis.csv", index=False)
    customer.to_csv(OUT / "customer_summary.csv", index=False)
    pd.DataFrame([checks]).to_csv(OUT / "data_quality_checks.csv", index=False)
    print("PASS — synthetic retail dataset validated")
    print(monthly.tail(3).to_string(index=False))
    print(f"Outputs: {OUT}")


if __name__ == "__main__":
    main()
