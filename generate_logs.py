"""Synthetic SIEM log generator for the Placement.pk security lab.

Generates deterministic (seeded) fake auth/API security events as JSON lines:
normal baseline traffic, failed logins, and IDOR probes.
No real user data is used.
"""

import argparse
import json
import random
from datetime import datetime, timedelta, timezone

USERS = ["ali", "sara", "ahmed", "fatima", "usman", "ayesha"]
NORMAL_IPS = ["192.168.1.10", "192.168.1.11", "192.168.1.12", "10.0.0.5"]
ATTACKER_IPS = ["203.0.113.45", "198.51.100.23", "192.0.2.99"]
ENDPOINTS = ["/api/profile", "/api/orders", "/api/settings", "/api/dashboard"]


def make_event(rng, ts, event_type):
    if event_type == "auth_failure":
        return {
            "timestamp": ts.isoformat(),
            "event": "auth_failure",
            "user": rng.choice(USERS),
            "src_ip": rng.choice(ATTACKER_IPS),
            "endpoint": "/api/login",
            "status": 401,
            "detail": "invalid_password",
        }
    if event_type == "idor_probe":
        victim_id = rng.randint(1000, 1050)
        return {
            "timestamp": ts.isoformat(),
            "event": "idor_probe",
            "user": rng.choice(USERS),
            "src_ip": rng.choice(ATTACKER_IPS),
            "endpoint": f"/api/orders/{victim_id}",
            "status": 403,
            "detail": "access_denied_other_user_resource",
        }
    return {
        "timestamp": ts.isoformat(),
        "event": "normal_request",
        "user": rng.choice(USERS),
        "src_ip": rng.choice(NORMAL_IPS),
        "endpoint": rng.choice(ENDPOINTS),
        "status": 200,
        "detail": "ok",
    }


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic security logs")
    parser.add_argument("--count", type=int, default=100, help="number of events")
    parser.add_argument("--seed", type=int, default=42, help="random seed (deterministic)")
    parser.add_argument("--output", default="synthetic_logs.jsonl", help="output file")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    start = datetime(2027, 1, 1, 9, 0, 0, tzinfo=timezone.utc)

    with open(args.output, "w", encoding="utf-8") as f:
        for i in range(args.count):
            ts = start + timedelta(seconds=i * 30)
            roll = rng.random()
            if roll < 0.15:
                event_type = "auth_failure"
            elif roll < 0.25:
                event_type = "idor_probe"
            else:
                event_type = "normal_request"
            f.write(json.dumps(make_event(rng, ts, event_type)) + "\n")

    print(f"Wrote {args.count} synthetic events to {args.output}")


if __name__ == "__main__":
    main()
