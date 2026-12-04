# Power BI build guide

1. Get Data → Text/CSV → import `data/sales_sample.csv`.
2. Set order_date to Date; quantity to Whole Number; price/cost to Fixed Decimal.
3. Create a calendar table: `Date = CALENDAR(MIN(Sales[order_date]), MAX(Sales[order_date]))`.
4. Mark Date as the date table and relate Date[Date] to Sales[order_date].
5. Add measures from `dax/measures.dax`.
6. Page 1: KPI cards, monthly sales line chart, region bar chart.
7. Page 2: category and product profitability; use Gross Profit and Gross Margin %.
8. Page 3: monthly trend with MoM measures. The supplied synthetic sample covers 2024 and 2025, so YoY measures can be demonstrated after marking the Date table correctly.
9. Page 4: product drill-through page; add product to Drill-through filters.
10. Validate totals against the queries in `sql/sales_model.sql` and document filters, refresh date and metric definitions.

The dataset has one row per order. If you later change the grain to order lines, update order counts and AOV measures to preserve distinct-order logic.

This starter dataset contains only a small sample and one calendar year; YoY measures are templates and need a multi-year dataset to produce meaningful comparisons.
