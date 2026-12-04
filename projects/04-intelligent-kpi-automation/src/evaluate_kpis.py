"""Validate KPI payloads and evaluate threshold breaches."""
import json
import math
import sys
from pathlib import Path


def breached(kpi):
    if not isinstance(kpi, dict):
        raise ValueError("Each KPI must be a JSON object.")
    required = {"name", "value", "threshold", "direction"}
    missing = required.difference(kpi)
    if missing:
        raise ValueError(f"Missing KPI fields: {', '.join(sorted(missing))}")
    if not isinstance(kpi["name"], str) or not kpi["name"].strip():
        raise ValueError("KPI name must be a non-empty string.")
    direction = kpi["direction"]
    if direction not in {"below", "above"}:
        raise ValueError(f"Unsupported direction: {direction}")
    try:
        value, threshold = float(kpi["value"]), float(kpi["threshold"])
    except (TypeError, ValueError):
        raise ValueError(f"KPI value and threshold must be numeric: {kpi['name']}")
    if not math.isfinite(value) or not math.isfinite(threshold):
        raise ValueError(f"KPI value and threshold must be finite: {kpi['name']}")
    return value < threshold if direction == "below" else value > threshold


def evaluate(payload):
    if not isinstance(payload, dict):
        raise ValueError("Payload must be a JSON object.")
    if not isinstance(payload.get("report_date"), str) or not payload["report_date"].strip():
        raise ValueError("report_date must be a non-empty string.")
    kpis = payload.get("kpis")
    if not isinstance(kpis, list):
        raise ValueError("kpis must be a list.")
    alerts = []
    for kpi in kpis:
        if breached(kpi):
            alerts.append({
                "kpi": kpi["name"], "value": float(kpi["value"]),
                "threshold": float(kpi["threshold"]), "direction": kpi["direction"],
                "severity": "warning"
            })
    return {
        "report_date": payload["report_date"],
        "alert_count": len(alerts),
        "alerts": alerts,
        "status": "ATTENTION_REQUIRED" if alerts else "ALL_CLEAR",
    }


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("examples/sample_payload.json")
    payload = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps(evaluate(payload), indent=2))
