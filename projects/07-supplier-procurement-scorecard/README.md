# Supplier & Procurement Performance Scorecard

**Focus:** Supply chain analytics · Procurement KPIs · Vendor performance

## Business question
Which suppliers are meeting delivery expectations, where are quality issues concentrated, and how is purchasing spend distributed?

## KPI framework
- **On-time delivery rate:** delivered purchase orders received on or before the promised date / valid delivered purchase orders.
- **Defect rate:** rejected units / received units.
- **Spend:** received units multiplied by unit price; partial deliveries are not overstated.
- **Lead time:** received date minus order date.
- **Illustrative supplier score:** 70% on-time rate + 30% (1 − defect rate), expressed on a 0–100 scale. This is a transparent demo weighting, not an industry standard.

## Data checks
The script checks required columns, parses dates and numeric fields, removes duplicate purchase-order IDs, and excludes rows with invalid quantities, rejected-unit counts, prices or date order. It stops with a clear error if no valid delivered orders remain.

## Run
```bash
pip install -r ../../requirements.txt
python supplier_scorecard.py
python -m unittest test_supplier_scorecard.py
```

## Business recommendations to explore
- Investigate suppliers with low on-time delivery and adequate sample sizes.
- Review defect rates alongside order volumes rather than ranking on percentages alone.
- Segment spend concentration to identify dependency risk.
- Agree service-level definitions before using the scorecard operationally.

## Limitations
Synthetic sample only. The weighted score is illustrative and should be agreed with procurement stakeholders before real use. This demo only includes delivered orders; it does not measure open-PO ageing or supplier capacity.
