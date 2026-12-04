# Customer Support SLA Monitor

**Focus:** Business operations · Service analytics · SLA governance

## Business question
Are support teams responding and resolving tickets within agreed service levels, and which categories contribute most to the backlog?

## Metrics
- Ticket volume and open backlog.
- First-response time and resolution time.
- First-response SLA attainment.
- Resolution SLA attainment.
- Ticket mix by priority and issue category.

## Run
```bash
pip install pandas numpy
python support_sla_monitor.py
```

## Extension ideas
- Replace demo thresholds with approved SLA policies.
- Load ticket exports from a CRM or helpdesk.
- Publish the summary to Power BI.
- Add scheduled n8n checks and notify owners when SLA risk crosses a threshold.

## Limitations
Synthetic ticket records and illustrative SLA thresholds only. The keyword categoriser is a transparent baseline, not a trained NLP model. No real customer messages are included.