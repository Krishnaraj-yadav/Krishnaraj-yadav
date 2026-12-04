# Running the portfolio demos and checks

These projects are learning demonstrations. Use Python 3.10 or newer.

## 1. Download the repository
On the GitHub repository page, select **Code → Download ZIP**, extract it, then open the extracted folder in VS Code or PowerShell.

## 2. Create an isolated environment (Windows PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, use Command Prompt:
```bat
.venv\Scripts\activate.bat
```

## 3. Run a project
Example:
```powershell
cd projects\07-supplier-procurement-scorecard
python supplier_scorecard.py
python -m unittest -v test_supplier_scorecard.py
cd ..\..
```

Repeat for the other tested demos:
- `projects\05-customer-retention-cohorts` — `python -m unittest -v test_cohort_analysis.py`
- `projects\06-workforce-attrition` — `python -m unittest -v test_workforce_analysis.py`
- `projects\08-support-sla-monitor` — `python -m unittest -v test_support_sla_monitor.py`

Run each test command from its project folder so the local module imports resolve.

## Test commands for Projects 01–08
Run each command from its project folder after installing the dependencies noted below:

- Project 01: `python -m unittest -v test_analyze_retail.py` (root `requirements.txt` is sufficient).
- Project 02: `python -m unittest -v test_sales_data.py` (uses Python standard library only).
- Project 03: `pip install -r requirements.txt`, then `python -m unittest -v test_site_screening.py`.
- Project 04: `python -m unittest -v test_evaluate_kpis.py` (root `requirements.txt` is sufficient).
- Projects 05–08: use the matching test command listed above; root `requirements.txt` is sufficient.

Project 02 also contains a Power BI/SQL build specification; its Python tests validate the synthetic source dataset, not a rendered PBIX report.

## What the checks cover
- Repeatable synthetic data generation for a fixed random seed.
- Expected output columns and metric bounds.
- Core aggregation consistency (where applicable).
- Clear errors for missing required input columns.
- SLA denominators that distinguish unresolved tickets from resolved tickets.

## Important limitations
The tests validate the included demo logic; they do not establish production readiness, business correctness for a real organisation, or suitability for decisions about real customers, employees or suppliers. Review metric definitions and thresholds with the relevant business owner before using real data.
