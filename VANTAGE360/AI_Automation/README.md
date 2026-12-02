# VANTAGE360 AI Automation Extension

## Goal
Extend VANTAGE360 KPI-governance work into an n8n workflow that accepts a KPI snapshot, validates required fields, applies proposed monitoring thresholds and returns a structured alert payload.

## Included workflow
vantage360_kpi_alert_intake.json is an importable starter workflow:
1. Webhook receives a JSON KPI snapshot.
2. Code node validates the required fields and checks threshold rules.
3. Respond-to-Webhook returns a JSON result with alerts and evidence caveats.

The workflow is intentionally inactive on import. Configure and test it with synthetic values before enabling a production endpoint.

## Input contract
Send a POST request with a JSON body containing:
```json
{
  "period": "2024-12",
  "revenue_mom_pct": -12.4,
  "orders_mom_pct": -3.2,
  "delivered_aov_deviation_pct": 4.1,
  "return_rate_pct": 29.5,
  "cancellation_rate_pct": 17.0,
  "pending_rate_pct": 18.2,
  "campaign_roas": 0.85
}
```
Rates are percentage values (29.5 means 29.5%), not decimals. campaign_roas is a multiplier.

## Proposed monitoring rules
These are proposed Week 7 starting thresholds, not approved service-level agreements:
- Revenue decline >= 10% month over month.
- Absolute order movement >= 10% month over month.
- Delivered AOV deviation > 15% from the historical median.
- Return rate > 28%.
- Cancellation rate > 20%.
- Pending rate > 20%.
- Campaign ROAS < 1.0x.

An alert is a signal to investigate, not proof of root cause. Validate source freshness, definitions and business context before action.

## Add AI summarization after deterministic checks
1. Add an LLM node after the Code node.
2. Pass only the validated KPI summary and alert list, not raw customer PII.
3. Ask the model to summarize observed changes, investigation areas and limitations.
4. Require it to distinguish measured facts from hypotheses.
5. Add a human-review step before sending any alert to business stakeholders.
6. Log prompt version, model, input period, output and reviewer decision.

Do not allow the LLM to change KPI calculations or mark blocked QA checks as passed.

## Privacy and safety
- Use synthetic or approved non-sensitive data for initial tests.
- Do not expose webhook URLs or credentials in GitHub.
- Use authentication on any deployed webhook.
- Never send customer names, email addresses, phone numbers or other PII to an unapproved AI service.
- Keep human approval for external communications.

This is a starter automation design. It has not been connected to a live VANTAGE360 database, a Power BI service, an LLM credential or a production notification channel.