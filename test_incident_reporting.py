import unittest
from incident_reporting import check_incident_readiness


class TestIncidentReporting(unittest.TestCase):
    def test_valid_critical_infra(self):
        res = check_incident_readiness({
            "system_id": "agent-net-gateway",
            "incident_timestamp": "2026-03-01T10:00:00Z",
            "detection_timestamp": "2026-03-01T10:05:00Z",
            "severity": "critical_infrastructure",
            "evidence_hash": "sha256:abc123",
            "mitigation_taken": "Rate-limited endpoint and revoked token",
        })
        self.assertTrue(res.passed)
        self.assertEqual(res.sla_days, 2)
        self.assertEqual(res.missing_fields, [])

    def test_missing_evidence_hash(self):
        res = check_incident_readiness({
            "system_id": "agent-net-gateway",
            "severity": "death",
        })
        self.assertFalse(res.passed)
        self.assertEqual(res.sla_days, 10)
        self.assertIn("evidence_hash", res.missing_fields)


if __name__ == "__main__":
    unittest.main()
