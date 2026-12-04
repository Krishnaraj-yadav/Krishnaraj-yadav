# Supplier & Procurement Performance Scorecard

**Focus:** Supply chain analytics · Procurement KPIs · Vendor performance

## Business question
Which suppliers are meeting delivery expectations, where are quality issues concentrated, and how is purchasing spend distributed?

## KPI framework
- **On-time delivery rate:** purchase orders received on or before promised date / delivered orders.
- **Defect rate:** rejected units / received units.
- **Spend:** ordered quantity multiplied by unit price.
- **Lead time:** received date minus order date.
- **Supplier score:** transparent weighted score combining delivery and quality indicators.

## Run
```bash
pip install pandas numpy
python supplier_scorecard.py
```

The script generates synthetic purchase orders, validates date and quantity fields, then prints supplier-level KPIs and an illustrative score.

## Business recommendations to explore
- Investigate suppliers with low on-time delivery and adequate sample sizes.
- Review defect rates alongside order volumes rather than ranking on percentages alone.
- Segment spend concentration to identify dependency risk.
- Agree service-level definitions before using the scorecard operationally.

## Limitations
Synthetic sample only. The weighted score is illustrative and should be agreed with procurement stakeholders before real use.