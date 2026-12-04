# Customer Support SLA Monitor

**Focus:** Business operations · Service analytics · SLA governance

## Business question
Are support teams responding and resolving tickets within agreed service levels, and which categories contribute most to the backlog?

## Metric definitions
- **Open backlog:** tickets with Open or In Progress status.
- **First-response SLA attainment:** tickets with a recorded non-negative first response within the priority threshold / all valid tickets. Missing first responses count as not meeting the response SLA.
- **Resolution SLA attainment:** resolved tickets with a valid resolution duration that met the priority threshold / resolved tickets with a valid resolution duration. Open and in-progress tickets are excluded from this denominator.
- **Resolution time:** elapsed hours supplied in the source data; this demo does not calculate business-hours calendars.

## Data checks
The script checks required columns, standardises priority and status labels, removes duplicate ticket IDs, and rejects unsupported priority/status values. It raises a clear error if no valid tickets remain.

## Run
```bash
pip install -r ../../requirements.txt
python support_sla_monitor.py
python -m unittest test_support_sla_monitor.py
```

## Extension ideas
- Replace demo thresholds with approved SLA policies.
- Add overdue-open-ticket logic using created time, current time and business calendars.
- Load ticket exports from a CRM or helpdesk.
- Publish the summary to Power BI.
- Add scheduled n8n checks and notify owners when SLA risk crosses a threshold.

## Limitations
Synthetic ticket records and illustrative SLA thresholds only. The keyword categoriser is a transparent baseline, not a trained NLP model. No real customer messages are included. This demo does not calculate business-hour calendars or contractual pause rules.
