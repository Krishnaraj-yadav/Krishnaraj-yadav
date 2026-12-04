"""Generate reproducible synthetic retail orders. No real customer data is used."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "generated"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(42)
n = 2500
dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
statuses = rng.choice(["Delivered", "Returned", "Cancelled", "Pending"], n, p=[.78, .08, .09, .05])
orders = pd.DataFrame({
    "order_id": [f"ORD{i:05d}" for i in range(1, n + 1)],
    "customer_id": [f"C{v:04d}" for v in rng.integers(1, 601, n)],
    "order_date": rng.choice(dates, n),
    "category": rng.choice(["Electronics", "Home", "Fashion", "Beauty", "Grocery"], n),
    "channel": rng.choice(["Web", "Mobile App", "Marketplace"], n, p=[.35, .45, .20]),
    "order_amount": np.round(rng.gamma(2.2, 900, n), 2),
    "status": statuses,
})
orders["order_date"] = pd.to_datetime(orders["order_date"])
orders.to_csv(OUT / "retail_orders.csv", index=False)
print(f"Generated {len(orders)} synthetic orders at {OUT / 'retail_orders.csv'}")
