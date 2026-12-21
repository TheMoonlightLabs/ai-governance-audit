"""EU AI Act Article 12 (Record-keeping) & NIST AI RMF (MAP/MEASURE) compliance checks."""

from dataclasses import dataclass, asdict
from typing import List, Dict, Any


@dataclass
class ComplianceCheck:
    framework: str
    control_id: str
    title: str
    passed: bool
    evidence: str


def evaluate_endpoint_metadata(meta: Dict[str, Any]) -> List[ComplianceCheck]:
    """Evaluate endpoint telemetry/metadata against EU AI Act Art. 12 and NIST AI RMF."""
    checks = []

    has_version = bool(meta.get("version"))
    checks.append(ComplianceCheck(
        framework="EU AI Act",
        control_id="Art. 12(1)",
        title="Automatic recording of events / version traceability",
        passed=has_version,
        evidence=f"version={meta.get('version')}" if has_version else "Missing version field",
    ))

    has_logging = bool(meta.get("requests_served") is not None or meta.get("audit_log"))
    checks.append(ComplianceCheck(
        framework="EU AI Act",
        control_id="Art. 12(2)",
        title="Logging of operational metrics & request counts",
        passed=has_logging,
        evidence="Operational counter present" if has_logging else "No operational counter/audit_log",
    ))

    has_latency = isinstance(meta.get("p99_latency_ms"), (int, float))
    checks.append(ComplianceCheck(
        framework="NIST AI RMF",
        control_id="MEASURE 2.5",
        title="Quantitative performance & latency measurement",
        passed=has_latency,
        evidence=f"p99_latency_ms={meta.get('p99_latency_ms')}" if has_latency else "Missing p99_latency_ms",
    ))

    return checks


def to_dict_list(checks: List[ComplianceCheck]) -> List[Dict[str, Any]]:
    return [asdict(c) for c in checks]
