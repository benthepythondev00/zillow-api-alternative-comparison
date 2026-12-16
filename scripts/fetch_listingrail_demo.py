#!/usr/bin/env python3
"""Fetch one keyless real Zillow sample from Listingrail's public demo endpoint.

This uses the stored demo snapshot (no API key, no credits, no live portal
fetch). It is meant to show the normalized listing shape and let anyone
reproduce the guide's example without signing up.

Usage:
    python3 scripts/fetch_listingrail_demo.py
    python3 scripts/fetch_listingrail_demo.py --json
    python3 scripts/fetch_listingrail_demo.py --source zillow-rentals --city "New York" --type rent
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

DEFAULT_BASE = "https://listingrail.com/v1/demo"
REQUIRED_FIELDS = ("source", "title", "url")


def build_url(base: str, source: str, city: str, kind: str) -> str:
    query = urllib.parse.urlencode({"source": source, "city": city, "type": kind})
    return f"{base}?{query}"


def fetch_demo(base: str, source: str, city: str, kind: str, timeout: int = 30) -> dict:
    headers = {"User-Agent": "zillow-api-alternative-comparison/1.0"}
    if os.environ.get("IE_PROBE") == "1":
        headers["X-IE-Probe"] = "1"
    req = urllib.request.Request(build_url(base, source, city, kind), headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def validate_demo(payload: dict) -> list[str]:
    problems = []
    listings = payload.get("listings")
    if not isinstance(listings, list) or not listings:
        return ["no listings returned"]
    if payload.get("demo") is not True:
        problems.append("demo flag is not true")
    for index, row in enumerate(listings):
        for field in REQUIRED_FIELDS:
            if not row.get(field):
                problems.append(f"listing {index} missing {field}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch a keyless Zillow demo sample from Listingrail")
    parser.add_argument("--base", default=DEFAULT_BASE)
    parser.add_argument("--source", default="zillow")
    parser.add_argument("--city", default="Chicago")
    parser.add_argument("--type", default="sale", choices=["sale", "rent"])
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    payload = fetch_demo(args.base, args.source, args.city, args.type)
    problems = validate_demo(payload)
    if problems:
        print("Demo validation failed: " + "; ".join(problems), file=sys.stderr)
        return 1

    if args.as_json:
        print(json.dumps(payload, indent=2))
        return 0

    print(
        f"{payload['source']} {payload['type']} in {payload['location']} "
        f"({payload['count']} listings, snapshot {payload.get('snapshot_date', 'unknown')})"
    )
    for row in payload["listings"]:
        price = row.get("price")
        price_text = f"${price:,}" if isinstance(price, (int, float)) else "price unknown"
        print(f"- {row.get('title')} | {price_text} | beds {row.get('beds')} | {row.get('url')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
