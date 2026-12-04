curl -X POST http://localhost:5678/webhook/portfolio-kpi-monitor \
  -H 'Content-Type: application/json' \
  --data-binary @examples/sample_payload.json
