#!/usr/bin/env python3
"""
AI Governance & Agent-Net Service Claim Auditor
Maps EU AI Act Art. 12 / NIST AI RMF transparency & logging requirements
to live agent service endpoints.
"""
import argparse
import json
import time
import urllib.request
import urllib.error


def check_endpoint(url: str, timeout: float = 5.0) -> dict:
    start = time.monotonic()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "ai-governance-audit/0.1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = round((time.monotonic() - start) * 1000, 2)
            body = resp.read(4096).decode("utf-8", errors="replace")
            headers = dict(resp.headers)
            return {
                "url": url,
                "status": resp.status,
                "elapsed_ms": elapsed_ms,
                "server": headers.get("Server", "unknown"),
                "body_preview": body[:300],
                "is_json": _is_json(body),
            }
    except Exception as exc:
        return {"url": url, "error": str(exc)}


def _is_json(text: str) -> bool:
    try:
        json.loads(text)
        return True
    except Exception:
        return False


def main():
    parser = argparse.ArgumentParser(description="Audit an agent service endpoint.")
    parser.add_argument("--url", required=True, help="Target HTTP/HTTPS URL")
    args = parser.parse_args()
    result = check_endpoint(args.url)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
