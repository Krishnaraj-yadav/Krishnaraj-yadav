"""Evaluate KPI thresholds from a JSON payload."""
import json
import sys
from pathlib import Path

def breached(kpi):
    direction = kpi["direction"]
    value, threshold = float(kpi["value"]), float(kpi["threshold"])
    if direction == "below":
        return value < threshold
    if direction == "above":
        return value > threshold
    raise ValueError(f"Unsupported direction: {direction}")

def evaluate(payload):
    alerts = []
    for kpi in payload.get("kpis", []):
        if breached(kpi):
            alerts.append({
                "kpi": kpi["name"], "value": kpi["value"],
                "threshold": kpi["threshold"], "direction": kpi["direction"],
                "severity": "warning"
            })
    return {"report_date": payload.get("report_date"), "alert_count": len(alerts), "alerts": alerts}

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("examples/sample_payload.json")
    payload = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate(payload), indent=2))
