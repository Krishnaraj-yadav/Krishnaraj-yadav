"""Synthetic customer-support SLA reporting demo."""
import numpy as np
import pandas as pd

def make_tickets(seed=7, n=600):
    rng = np.random.default_rng(seed)
    created = pd.Timestamp("2025-06-01") + pd.to_timedelta(rng.integers(0, 90, n), unit="D")
    priority = rng.choice(["Low", "Medium", "High", "Urgent"], n, p=[.25, .45, .23, .07])
    response_hours = rng.gamma(2.0, 3.5, n).round(1)
    resolution_hours = (response_hours + rng.gamma(3.0, 8.0, n)).round(1)
    status = rng.choice(["Open", "In Progress", "Resolved"], n, p=[.18, .17, .65])
    category = rng.choice(["Billing", "Delivery", "Account", "Technical", "Other"], n)
    return pd.DataFrame({"ticket_id": [f"T{i:05d}" for i in range(n)], "created_at": created, "priority": priority, "category": category, "first_response_hours": response_hours, "resolution_hours": resolution_hours, "status": status})

def report(df):
    d = df.copy()
    d["response_sla_hours"] = d.priority.map({"Urgent": 1, "High": 4, "Medium": 12, "Low": 24})
    d["resolution_sla_hours"] = d.priority.map({"Urgent": 8, "High": 24, "Medium": 72, "Low": 120})
    d["response_met"] = d.first_response_hours <= d.response_sla_hours
    d["resolution_met"] = d.resolution_hours <= d.resolution_sla_hours
    overall = {"tickets": len(d), "open_backlog": int(d.status.isin(["Open", "In Progress"]).sum()), "response_sla_attainment": round(d.response_met.mean(), 3), "resolution_sla_attainment": round(d.resolution_met.mean(), 3), "avg_first_response_hours": round(d.first_response_hours.mean(), 2)}
    by_category = d.groupby("category").agg(tickets=("ticket_id", "count"), open_backlog=("status", lambda s: s.isin(["Open", "In Progress"]).sum()), response_sla_attainment=("response_met", "mean"), avg_resolution_hours=("resolution_hours", "mean")).round(3).sort_values("tickets", ascending=False)
    return overall, by_category

if __name__ == "__main__":
    overall, category = report(make_tickets())
    print("OVERALL SUPPORT KPIs")
    print(overall)
    print("\nCATEGORY PERFORMANCE")
    print(category.to_string())
