#!/usr/bin/env python3
"""Generate deterministic synthetic authentication and API security logs.

The output is safe practice data: user identifiers are hashed, IP addresses are
from documentation/test ranges, and no real credentials are included.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

EVENT_TYPES = [
    "login_success",
    "login_failure",
    "logout",
    "token_refresh",
    "password_reset_requested",
    "mfa_challenge",
    "api_request",
    "permission_denied",
    "rate_limit_exceeded",
    "suspicious_login",
]
ENDPOINTS = ["/api/login", "/api/logout", "/api/profile", "/api/orders", "/api/admin/users", "/api/reports"]
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (X11; Linux x86_64)",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)",
    "PostmanRuntime/7.36.0",
]
TEST_NETWORKS = ["192.0.2", "198.51.100", "203.0.113"]  # RFC 5737 documentation ranges


def hashed_user_id(index: int) -> str:
    return hashlib.sha256(f"synthetic-user-{index}".encode()).hexdigest()[:16]


def generate_logs(count: int = 100, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    start = datetime(2026, 12, 24, 9, 0, tzinfo=timezone.utc)
    logs: list[dict] = []

    for i in range(count):
        event_type = rng.choice(EVENT_TYPES)
        endpoint = "/api/login" if event_type.startswith("login") else rng.choice(ENDPOINTS)
        if event_type in {"login_success", "logout", "token_refresh", "api_request"}:
            status_code = rng.choice([200, 200, 200, 201])
            risk_score = rng.randint(1, 35)
        elif event_type == "login_failure":
            status_code = 401
            risk_score = rng.randint(40, 75)
        elif event_type == "permission_denied":
            status_code = 403
            risk_score = rng.randint(45, 80)
        elif event_type == "rate_limit_exceeded":
            status_code = 429
            risk_score = rng.randint(55, 90)
        elif event_type == "suspicious_login":
            status_code = rng.choice([401, 403])
            risk_score = rng.randint(75, 100)
        else:
            status_code = 200
            risk_score = rng.randint(20, 55)

        logs.append(
            {
                "timestamp": (start + timedelta(minutes=3 * i)).isoformat().replace("+00:00", "Z"),
                "event_type": event_type,
                "user_id_hash": hashed_user_id(rng.randint(1, 25)),
                "source_ip": f"{rng.choice(TEST_NETWORKS)}.{rng.randint(1, 254)}",
                "endpoint": endpoint,
                "method": "POST" if endpoint in {"/api/login", "/api/logout"} else "GET",
                "status_code": status_code,
                "user_agent": rng.choice(USER_AGENTS),
                "request_id": f"req-{seed}-{i:04d}",
                "risk_score": risk_score,
                "synthetic": True,
            }
        )
    return logs


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic security logs")
    parser.add_argument("--count", type=int, default=100, help="Number of log records")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for deterministic output")
    parser.add_argument("--output", type=Path, default=Path("logs/sample_security_logs.jsonl"))
    args = parser.parse_args()

    if args.count <= 0:
        parser.error("--count must be greater than zero")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as file:
        for record in generate_logs(args.count, args.seed):
            file.write(json.dumps(record, separators=(",", ":")) + "\n")
    print(f"Wrote {args.count} synthetic log records to {args.output}")


if __name__ == "__main__":
    main()
