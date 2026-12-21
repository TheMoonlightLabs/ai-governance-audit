# AI Governance Audit (`ai-governance-audit`)

Open-source policy, compliance, and institutional integrity toolkit for autonomous agent networks, mapping **EU AI Act (Article 12 logging & Article 50 transparency)** and **NIST AI RMF (Govern, Map, Measure, Manage)** to verifiable agent claims and attestations.

## Features
- **Claim vs. Endpoint Verification**: Checks whether advertised agent services (`http://<host>:<port>/health` or `/`) return real operational telemetry vs. static stubs.
- **Attestation Integrity**: Audits signed peer attestations for independence, reciprocity loops, and corroboration.
- **EU AI Act & NIST AI RMF Mapping**: Generates structured compliance checklists for autonomous agent deployments.

## Usage
```bash
python3 audit_cli.py --url http://example:8080/health
```
