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
```bash
python -m venv .venv
# Activate the environment, then:
pip install pandas numpy
python cohort_analysis.py
```

The script prints cohort-level retention and customer summary tables. Extend it by exporting the cohort matrix to CSV or connecting the output to Power BI.

## KPI definitions
- **Cohort:** month of a customer's first observed order.
- **Period index:** number of calendar months since cohort month.
- **Retention rate:** active customers in a cohort-period divided by the original cohort size.
- **Average order value:** revenue divided by number of orders.

## Limitations
All records are synthetic and randomly generated with a fixed seed. This is a learning/demo model, not a forecast or a production customer scoring system.