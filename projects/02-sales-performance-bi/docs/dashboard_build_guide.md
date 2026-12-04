# Power BI build guide

1. Get Data → Text/CSV → import `data/sales_sample.csv`.
2. Set order_date to Date; quantity to Whole Number; price/cost to Fixed Decimal.
3. Create a calendar table: `Date = CALENDAR(MIN(Sales[order_date]), MAX(Sales[order_date]))`.
4. Mark Date as the date table and relate Date[Date] to Sales[order_date].
5. Add measures from `dax/measures.dax`.
6. Page 1: KPI cards, monthly sales line chart, region bar chart.
7. Page 2: category and product profitability; use Gross Profit and Gross Margin %.
8. Page 3: monthly trend with MoM measures. The supplied sample covers one year only; add at least one prior year before presenting YoY results.
9. Page 4: product drill-through page; add product to Drill-through filters.
10. Validate totals against SQL and document filters, refresh date and metric definitions.

This starter dataset contains only a small sample and one calendar year; YoY measures are templates and need a multi-year dataset to produce meaningful comparisons.
