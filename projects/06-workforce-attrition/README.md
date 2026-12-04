# Workforce Attrition Insights

**Focus:** People analytics · Descriptive statistics · Workforce planning

## Business question
How do workforce patterns differ by department, tenure band and overtime status, and where should HR investigate further?

## Included analysis
- Synthetic employee-level data generation.
- Headcount, attrition rate and average tenure by department.
- Attrition comparisons by tenure and overtime groups.
- Simple data-quality checks and clear metric definitions.
- Suggested Power BI visuals for an HR overview page.

## Run
```bash
pip install pandas numpy
python workforce_analysis.py
```

## Suggested dashboard
1. KPI cards: headcount, leavers, attrition rate, average tenure.
2. Department comparison: headcount and attrition rate.
3. Tenure bands: attrition rate by tenure.
4. Overtime split: attrition rate with sample sizes shown.

## Responsible-use note
This is a synthetic, descriptive portfolio exercise. Group-level patterns are not causal explanations and must not be used to make decisions about individual employees. Real HR analytics requires privacy controls, bias review, context and human oversight.