"""Synthetic supplier procurement KPI scorecard."""
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = {
    "po_id", "supplier_id", "order_date", "promised_date", "received_date",
    "ordered_units", "received_units", "rejected_units", "unit_price",
}


def generate_orders(seed=42, n=700):
    rng = np.random.default_rng(seed)
    suppliers = [f"SUP-{i:02d}" for i in range(1, 13)]
    order_date = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 300, n), unit="D")
    lead = rng.integers(3, 25, n)
    delay = rng.choice([-3, -1, 0, 2, 5, 10], n, p=[.12, .18, .28, .20, .15, .07])
    received = order_date + pd.to_timedelta(np.maximum(1, lead + delay), unit="D")
    qty = rng.integers(10, 500, n)
    rejected = np.array([rng.binomial(int(q), .025) for q in qty])
    return pd.DataFrame({
        "po_id": [f"PO-{i:05d}" for i in range(n)],
        "supplier_id": rng.choice(suppliers, n),
        "order_date": order_date,
        "promised_date": order_date + pd.to_timedelta(lead, unit="D"),
        "received_date": received,
        "ordered_units": qty,
        "received_units": qty,
        "rejected_units": rejected,
        "unit_price": rng.uniform(15, 900, n).round(2),
    })


def scorecard(df):
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    d = df.copy()
    for col in ["order_date", "promised_date", "received_date"]:
        d[col] = pd.to_datetime(d[col], errors="coerce")
    for col in ["ordered_units", "received_units", "rejected_units", "unit_price"]:
        d[col] = pd.to_numeric(d[col], errors="coerce")

    d = d.dropna(subset=[
        "po_id", "supplier_id", "order_date", "promised_date", "received_date",
        "ordered_units", "received_units", "rejected_units", "unit_price",
    ])
    d = d.drop_duplicates(subset=["po_id"])
    d = d[
        (d["ordered_units"] > 0)
        & (d["received_units"] > 0)
        & (d["rejected_units"] >= 0)
        & (d["rejected_units"] <= d["received_units"])
        & (d["unit_price"] >= 0)
        & (d["promised_date"] >= d["order_date"])
        & (d["received_date"] >= d["order_date"])
    ].copy()

    if d.empty:
        raise ValueError("No valid delivered purchase orders remain after validation.")

    d["on_time"] = d["received_date"] <= d["promised_date"]
    # Spend is based on received units so partial deliveries are not overstated.
    d["spend"] = d["received_units"] * d["unit_price"]
    d["lead_days"] = (d["received_date"] - d["order_date"]).dt.days

    out = d.groupby("supplier_id").agg(
        orders=("po_id", "nunique"),
        on_time_orders=("on_time", "sum"),
        on_time_rate=("on_time", "mean"),
        rejected=("rejected_units", "sum"),
        received=("received_units", "sum"),
        spend=("spend", "sum"),
        avg_lead_days=("lead_days", "mean"),
    )
    out["defect_rate"] = out["rejected"] / out["received"]
    out["illustrative_score"] = (
        0.7 * out["on_time_rate"] + 0.3 * (1 - out["defect_rate"])
    ) * 100
    return out.sort_values("illustrative_score", ascending=False).round(3)


if __name__ == "__main__":
    print(scorecard(generate_orders()).to_string())
