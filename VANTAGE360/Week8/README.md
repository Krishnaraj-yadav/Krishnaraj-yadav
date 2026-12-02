# VANTAGE360 Week 8 — KPI Governance & Reconciliation

**Owner:** Krishnaraj Yadav  
**Target branch:** week8-krishnaraj  
**Source baseline:** VANTAGE360_Week5_KPI_and_Customer_Intelligence.xlsx

## Scope
KPI governance, analytical reconciliation, data-quality audit, UAT planning and PostgreSQL query templates.

## Available package evidence
The Week 8 workbook includes KPI_Dictionary, KPI_Validation, Monthly_Reconciliation, Data_Quality_Audit, UAT_Checklist, Issue_Register and selected source tabs. The companion report describes 12 UAT scenarios and 26 PostgreSQL query templates.

## Aggregate validation
The supplied validation script checks:
- Monthly transaction-status counts reconcile to total orders.
- Delivered AOV arithmetic.
- Return-rate arithmetic.
- Cancellation-rate arithmetic.
- Pending-rate arithmetic.

The checks validate the supplied aggregate workbook only. They do not establish source-level transaction validation, production SQL execution, dashboard correctness or completed live UAT.

## Key dependencies / blockers

| Check | Status | Required evidence |
|---|---|---|
| Aggregate arithmetic | Validated from supplied aggregates | Workbook and validation script |
| Source transaction SQL | Pending / blocked | Approved raw tables or database access and query outputs |
| Dashboard reconciliation | Pending / blocked | PBIX, screenshots and agreed filters |
| Support SLA / CSAT | Pending | Ticket-level data and formal SLA calendar |
| Campaign attribution | Pending | Attribution rules and touchpoint data |
| Live UAT | Pending where source/dashboard needed | Actual test execution and defect evidence |

## Reproduce aggregate checks
```bash
pip install pandas openpyxl numpy
python validate_week8.py VANTAGE360_Week5_KPI_and_Customer_Intelligence.xlsx
```

Do not change a BLOCKED or Pending status to PASS without execution evidence. Do not describe a dashboard as built or validated unless the PBIX and test evidence exist.