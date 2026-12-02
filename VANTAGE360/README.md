# VANTAGE360 — Retail Customer Intelligence

**Portfolio owner:** Krishnaraj Yadav  
**Project type:** Retail customer-intelligence and business-analytics case project  
**Tools:** Python/Pandas, SQL (PostgreSQL templates), Excel, Power BI specifications, n8n (automation extension)

## Project purpose
VANTAGE360 brings together customer, product, transaction, customer-support and marketing-campaign information to support data quality, KPI reporting, customer understanding and business decision-making.

## Project footprint
The historical Week 5 workbook and supporting reports describe:
- 50,000 transaction records represented in the monthly baseline.
- 5,000 customer records.
- 24 monthly reporting periods from January 2023 to December 2024.
- Analysis areas including revenue, delivered orders, average order value, returns, cancellations, pending orders, campaign performance, retention, lifecycle and customer value.

## Analytical work documented
- Entity and identifier relationship understanding across customer, product, transaction, support and campaign data.
- Data-quality requirements and inherited QA evidence covering duplicates, missing values, numerical validation and referential integrity.
- KPI definitions and aggregate-level monthly reconciliation.
- Customer lifecycle, retention, cohort, LTV and risk-output interpretation.
- PostgreSQL query templates for KPI reporting, monitoring and QA.
- KPI governance workbook, UAT scenarios and issue register in the Week 8 package.

## Key KPI definitions
- **Delivered revenue:** sum of final_amount for Delivered transactions only.
- **Delivered AOV:** Delivered revenue divided by Delivered order count.
- **Return rate:** Returned / (Returned + Delivered); Pending and Cancelled are excluded.
- **Cancellation rate:** Cancelled orders / all orders.
- **Pending rate:** Pending orders / all orders.
- **Campaign ROAS:** revenue_generated / budget_inr; arithmetic is available, but attribution validity has not been independently verified.

## Baseline figures from the available aggregate workbook

| Metric | Reported baseline |
|---|---:|
| Delivered orders | 24,926 |
| Delivered revenue | ₹58,479,883.85 |
| Delivered AOV | ₹2,346.14 |
| Return rate | 24.78% |
| Cancellation rate | 16.73% |
| Pending rate | 17.00% |
| Repeat customers in customer summary | 4,997 / 5,000 (99.94%) |

## Evidence boundaries
The available Week 8 work is based on the Week 5 aggregate workbook and supplied QA records. The raw transaction/support tables and live Power BI PBIX/screenshots were not present in the retrieved Week 8 evidence pack.

Therefore:
- Workbook-level arithmetic checks are documented as validated from supplied aggregates.
- Some data-quality results are inherited from the supplied Week 5 QA sheet, not independently rerun against raw source tables.
- Source-level SQL execution, live dashboard reconciliation, support SLA validation and live UAT remain pending.
- SQL files are templates; confirm actual table and column names before execution.
- Proposed monitoring thresholds are investigation rules, not approved business SLAs.

## Machine-learning handoff
The project includes supplied XGBoost risk scores and model metadata. I interpreted supplied outputs and their business implications; I do not claim to have independently trained the model or validated its production performance. A rule-based attrition proxy is not a confirmed churn label or calibrated churn probability.

## Repository structure
- Week2/ — data-cleaning and engineering foundation notes.
- Week3/ — customer intelligence, retention/LTV outputs and DA-06/DA-09 dashboard specifications.
- Week8/ — KPI governance, reconciliation QA, SQL templates and handover evidence.
- ML/ — supplied customer-risk scoring file.
- AI_Automation/ — n8n KPI-alert intake workflow and implementation guide.

## Next validation steps
1. Obtain approved raw transaction/support data or database read access.
2. Map and execute SQL templates against the approved schema.
3. Reconcile the Power BI dashboard using PBIX access and screenshots.
4. Complete pending UAT cases with evidence.
5. Confirm campaign attribution and the formal support SLA policy.
6. Review the AI automation workflow with synthetic/sample KPI payloads before connecting business systems.

Do not upload confidential customer PII or proprietary company material.