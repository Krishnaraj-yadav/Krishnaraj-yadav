# 02 — Sales Performance Command Center

**Role alignment:** BI Analyst · Data Analyst · Business Analyst  
**Tools:** Power BI, DAX, SQL, Excel

**Dataset:** 240 deterministic synthetic order records spanning January 2024–December 2025.

## Business problem
Sales leaders need a single view of revenue, order volume, average order value, target attainment, product mix and monthly trends.

## Dashboard specification
- Executive KPI cards: Net Sales, Orders, AOV, Gross Profit and Gross Margin %.
- Trend page: monthly sales and month-over-month movement. Prior-year comparison requires additional years of data.
- Product page: category contribution, top products and margin.
- Geography page: region performance and regional contribution.
- Drill-through: product/customer/region detail with filters preserved.

## Included assets
- `data/sales_sample.csv`: synthetic sample sales records.
- `sql/sales_model.sql`: sample PostgreSQL schema and analytical queries.
- `dax/measures.dax`: reusable DAX measure starter pack.
- `docs/dashboard_build_guide.md`: model and report build instructions.
- `docs/data_dictionary.md`: field definitions, grain and KPI formulas.

## Build in Power BI Desktop
Import the CSV, create a Date table, establish one-to-many relationships, add the DAX measures and build the four report pages described above. Save the finished report as `Sales_Performance_Command_Center.pbix`.

## Limitations
The CSV is synthetic and spans two calendar years so year-over-year measures can be demonstrated. A PBIX binary is not included; the repository contains the reproducible data, DAX and build specification so the report can be recreated in Power BI Desktop.
