# Workforce Attrition Insights

**Focus:** People analytics · Descriptive statistics · Workforce planning

## Business question
How do workforce patterns differ by department, tenure band and overtime status, and where should HR investigate further?

## Included analysis
- Synthetic employee-level data generation.
- Headcount, attrition rate and average tenure by department.
- Attrition comparisons by tenure and overtime groups.
- Suggested Power BI visuals for an HR overview page.

## Run
From this project folder:
```bash
pip install -r ../../requirements.txt
python workforce_analysis.py
python -m unittest -v test_workforce_analysis.py
```

## Suggested dashboard
1. KPI cards: headcount, leavers, attrition rate, average tenure.
2. Department comparison: headcount and attrition rate.
3. Tenure bands: attrition rate by tenure.
4. Overtime split: attrition rate with sample sizes shown.

## Quality checks
The test suite checks fixed-seed reproducibility, unique employee IDs, rate bounds and aggregation totals.

## Responsible-use note
This is a synthetic, descriptive portfolio exercise. Group-level patterns are not causal explanations and must not be used to make decisions about individual employees. Real HR analytics requires privacy controls, bias review, context and human oversight.
