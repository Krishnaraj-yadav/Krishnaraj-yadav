"""Synthetic customer-support SLA reporting demo."""
import numpy as np
import pandas as pd

RESPONSE_SLA_HOURS = {"Urgent": 1, "High": 4, "Medium": 12, "Low": 24}
RESOLUTION_SLA_HOURS = {"Urgent": 8, "High": 24, "Medium": 72, "Low": 120}
REQUIRED_COLUMNS = {
    "ticket_id", "created_at", "priority", "category", "first_response_hours",
    "resolution_hours", "status",
}


def make_tickets(seed=7, n=600):
    rng = np.random.default_rng(seed)
    created = pd.Timestamp("2025-06-01") + pd.to_timedelta(rng.integers(0, 90, n), unit="D")
    priority = rng.choice(["Low", "Medium", "High", "Urgent"], n, p=[.25, .45, .23, .07])
    response_hours = rng.gamma(2.0, 3.5, n).round(1)
    status = rng.choice(["Open", "In Progress", "Resolved"], n, p=[.18, .17, .65])
    resolution_hours = (response_hours + rng.gamma(3.0, 8.0, n)).round(1)
    resolution_hours = np.where(status == "Resolved", resolution_hours, np.nan)
    category = rng.choice(["Billing", "Delivery", "Account", "Technical", "Other"], n)
    return pd.DataFrame({
        "ticket_id": [f"T{i:05d}" for i in range(n)],
        "created_at": created,
        "priority": priority,
        "category": category,
        "first_response_hours": response_hours,
        "resolution_hours": resolution_hours,
        "status": status,
    })


def report(df):
    missing = REQUIRED_COLUMNS.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    d = df.copy()
    d["first_response_hours"] = pd.to_numeric(d["first_response_hours"], errors="coerce")
    d["resolution_hours"] = pd.to_numeric(d["resolution_hours"], errors="coerce")
    d["priority"] = d["priority"].astype("string").str.strip().str.title()
    d["status"] = d["status"].astype("string").str.strip().str.title()
    d = d.dropna(subset=["ticket_id", "priority", "category", "status"])
    d = d[d["priority"].isin(RESPONSE_SLA_HOURS)]
    d = d[d["status"].isin(["Open", "In Progress", "Resolved"])].copy()
    d = d.drop_duplicates(subset=["ticket_id"])

    if d.empty:
        raise ValueError("No valid support tickets remain after validation.")

    d["response_sla_hours"] = d["priority"].map(RESPONSE_SLA_HOURS)
    d["resolution_sla_hours"] = d["priority"].map(RESOLUTION_SLA_HOURS)
    # Missing first response is treated as not meeting the response SLA.
    d["response_met"] = (
        d["first_response_hours"].notna()
        & (d["first_response_hours"] >= 0)
        & (d["first_response_hours"] <= d["response_sla_hours"])
    )

    resolved = d["status"].eq("Resolved") & d["resolution_hours"].notna() & (d["resolution_hours"] >= 0)
    d["resolution_met"] = pd.Series(pd.NA, index=d.index, dtype="boolean")
    d.loc[resolved, "resolution_met"] = (
        d.loc[resolved, "resolution_hours"] <= d.loc[resolved, "resolution_sla_hours"]
    )

    overall = {
        "tickets": len(d),
        "open_backlog": int(d["status"].isin(["Open", "In Progress"]).sum()),
        "response_sla_denominator": len(d),
        "response_sla_attainment": round(float(d["response_met"].mean()), 3),
        "resolved_tickets_with_duration": int(resolved.sum()),
        "resolution_sla_attainment": (
            round(float(d.loc[resolved, "resolution_met"].mean()), 3)
            if resolved.any() else None
        ),
        "avg_first_response_hours": round(float(d["first_response_hours"].dropna().mean()), 2),
    }

    by_category = d.groupby("category").agg(
        tickets=("ticket_id", "nunique"),
        open_backlog=("status", lambda s: s.isin(["Open", "In Progress"]).sum()),
        response_sla_attainment=("response_met", "mean"),
        avg_resolution_hours=("resolution_hours", "mean"),
    )
    resolved_by_category = d.loc[resolved].groupby("category")["resolution_met"].mean()
    by_category["resolution_sla_attainment"] = resolved_by_category
    return overall, by_category.round(3)


if __name__ == "__main__":
    overall, category = report(make_tickets())
    print("OVERALL SUPPORT KPIs")
    print(overall)
    print("\nCATEGORY PERFORMANCE")
    print(category.to_string())
