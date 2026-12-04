# Customer Retention & Cohort Analysis

**Focus:** Business analytics · Customer lifecycle · Revenue quality

## Business question
Are customers returning after their first purchase, and which acquisition cohorts retain value over time?

## What this demo covers
- Generate a reproducible synthetic retail transaction dataset.
- Assign each customer to a first-purchase cohort month.
- Calculate monthly repeat-purchase activity and cohort retention.
- Estimate customer-level order frequency and revenue contribution.
- Highlight customers and cohorts that may need retention attention.

## Run
From this project folder:
```bash
pip install -r ../../requirements.txt
python cohort_analysis.py
python -m unittest -v test_cohort_analysis.py
```

## KPI definitions
- **Cohort:** month of a customer's first observed order.
- **Period index:** number of calendar months since cohort month.
- **Retention rate:** active customers in a cohort-period divided by the original cohort size.
- **Average order value:** revenue divided by number of orders.

## Quality checks
The test suite checks fixed-seed reproducibility, retention bounds, the initial cohort-period retention value, and customer summary measures.

## Limitations
All records are synthetic and randomly generated with a fixed seed. The script does not model acquisition channels, refunds, churn labels or lifetime value forecasts. This is a learning/demo model, not a production customer scoring system.
