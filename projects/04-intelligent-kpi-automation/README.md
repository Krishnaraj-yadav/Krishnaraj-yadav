# 04 — Intelligent KPI Monitoring & Exception Alert Automation

**Role alignment:** AI Automation Analyst · Business Operations Analyst · Data Analyst  
**Tools:** n8n, Webhooks, JSON, Python

## Business problem
A daily KPI process often requires manually checking a report, comparing values with thresholds and notifying the responsible person when an exception occurs.

## Workflow
1. Receive a KPI payload through an n8n Webhook.
2. Validate required fields and numeric values.
3. Compare each KPI with configurable thresholds.
4. Create a structured alert payload for breached thresholds.
5. Return a JSON response and optionally route the alert to email/Teams/Slack after credentials are configured.

## Import
Import `workflows/kpi_threshold_monitor.json` into n8n. Configure the webhook path and test with the sample payload in `examples/sample_payload.json`. The workflow uses a Code node and Respond to Webhook node; review node versions and webhook response settings after import.

## Local logic test
```bash
python src/evaluate_kpis.py examples/sample_payload.json
python -m unittest -v test_evaluate_kpis.py
python -m unittest -v test_evaluate_kpis.py
```

## Safety and evidence
The local Python evaluator validates required fields, supported comparison directions and finite numeric values. Four unit tests cover breach detection, all-clear results and invalid payloads. The n8n workflow independently validates the incoming webhook payload; keep its validation rules aligned with the Python evaluator.

The workflow is a starter template. No live notification credentials or external accounts are embedded. It has not been deployed to a production n8n instance. Configure authentication, retries, logging, alert ownership and data retention before production use.
