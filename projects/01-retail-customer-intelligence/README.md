# 01 — Retail Customer Intelligence & KPI Governance

**Role alignment:** Data Analyst · Business Analyst · Customer/BI Analyst  
**Tools:** Python, Pandas, NumPy, SQL, Excel/Power BI-ready outputs

## Business problem
Retail teams need a consistent view of order outcomes, delivered revenue, average order value, returns, cancellations and customer activity. Inconsistent KPI definitions can lead to conflicting reports and poor decisions.

## What this project demonstrates
1. Creates a reproducible, explicitly synthetic retail dataset.
2. Validates order status counts, missing values, duplicates and numeric constraints.
3. Calculates revenue, delivered AOV, return rate, cancellation rate and pending rate.
4. Produces monthly KPI and customer-level summaries.
5. Exports clean CSVs for Power BI or further SQL analysis.

## Run
```bash
python -m pip install -r ../../requirements.txt
python src/generate_data.py
python src/analyze_retail.py
python -m unittest -v test_analyze_retail.py
```

Outputs are written to `data/generated/` and `outputs/`.

## KPI definitions
- Delivered revenue = sum of order amount where status = Delivered.
- Delivered AOV = delivered revenue / delivered order count.
- Return rate = returned orders / (returned + delivered orders).
- Cancellation rate = cancelled orders / all orders.
- Pending rate = pending orders / all orders.

These definitions are project assumptions; organisations should approve their own metric rules.

## Evidence and limitations
The generated dataset is synthetic and contains no customer PII. The project demonstrates a reproducible analytical workflow; it is not a claim of access to Technocolabs production systems. The user's VANTAGE360 internship work informed the KPI-governance theme, while this repository implementation is a separate portfolio demonstration.
