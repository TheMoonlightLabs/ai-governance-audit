"""EU AI Act Article 73 Serious Incident Reporting Readiness Checks."""

from dataclasses import dataclass
from typing import Dict, List


SLA_DAYS = {
    "widespread_infringement": 2,
    "critical_infrastructure": 2,
    "death": 10,
    "serious_harm": 15,
}


@dataclass
class IncidentReportCheck:
    passed: bool
    severity: str
    sla_days: int
    missing_fields: List[str]


def check_incident_readiness(payload: Dict) -> IncidentReportCheck:
    """Validate an incident report payload against EU AI Act Art. 73 timelines & fields."""
    severity = payload.get("severity", "serious_harm")
    sla_days = SLA_DAYS.get(severity, 15)
    required = [
        "system_id",
        "incident_timestamp",
        "detection_timestamp",
        "severity",
        "evidence_hash",
        "mitigation_taken",
    ]
    missing = [f for f in required if not payload.get(f)]
    return IncidentReportCheck(
        passed=len(missing) == 0,
        severity=severity,
        sla_days=sla_days,
        missing_fields=missing,
    )
