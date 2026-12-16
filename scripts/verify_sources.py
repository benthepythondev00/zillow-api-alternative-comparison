#!/usr/bin/env python3
"""Verify live HTTP status of every source URL in data/providers_2026.json.

Standard library only (Python 3.9+).

Usage:
    python3 scripts/verify_sources.py
    python3 scripts/verify_sources.py --json
    IE_PROBE=1 python3 scripts/verify_sources.py
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA = ROOT / "data" / "providers_2026.json"
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def collect_urls(dataset: dict) -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    seen: set[str] = set()

    def add(label: str, url: str) -> None:
        if url and url not in seen:
            seen.add(url)
            pairs.append((label, url))

    for provider in dataset.get("providers", []):
        name = provider["name"]
        add(name, provider.get("url", ""))
        add(f"{name} pricing", provider.get("pricing_url", ""))
        add(f"{name} docs", provider.get("docs_url", ""))
        for source in provider.get("sources", []):
            add(f"{name} source", source)
    for item in dataset.get("cited_roundups", []):
        add(item.get("name", "cited roundup"), item.get("url", ""))
    return pairs


def check_url(url: str, timeout: int = 20, retries: int = 1, delay: float = 0.0) -> dict:
    headers = {"User-Agent": USER_AGENT}
    if os.environ.get("IE_PROBE") == "1":
        headers["X-IE-Probe"] = "1"
    if delay:
        time.sleep(delay)
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=headers, method="GET")
        started = time.monotonic()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                resp.read(4096)
                elapsed = round((time.monotonic() - started) * 1000)
                return {
                    "url": url,
                    "status": int(resp.status),
                    "final_url": resp.geturl(),
                    "ok": 200 <= int(resp.status) < 400,
                    "elapsed_ms": elapsed,
                }
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429) and shutil.which("curl"):
                curl_status = curl_probe(url, timeout)
                if curl_status and 200 <= curl_status < 400:
                    elapsed = round((time.monotonic() - started) * 1000)
                    return {
                        "url": url,
                        "status": curl_status,
                        "final_url": url,
                        "ok": True,
                        "elapsed_ms": elapsed,
                        "via": "curl",
                    }
            if exc.code in (403, 429) and attempt < retries:
                time.sleep(3)
                continue
            elapsed = round((time.monotonic() - started) * 1000)
            return {
                "url": url,
                "status": int(exc.code),
                "final_url": url,
                "ok": False,
                "blocked": exc.code in (403, 429),
                "elapsed_ms": elapsed,
                "error": str(exc.reason),
            }
        except Exception as exc:  # noqa: BLE001
            if attempt < retries:
                time.sleep(2)
                continue
            elapsed = round((time.monotonic() - started) * 1000)
            return {
                "url": url,
                "status": 0,
                "final_url": url,
                "ok": False,
                "elapsed_ms": elapsed,
                "error": str(exc),
            }
    return {"url": url, "status": 0, "final_url": url, "ok": False, "error": "unreachable"}


def curl_probe(url: str, timeout: int = 20) -> int:
    """Return the HTTP status from curl when urllib is challenged by bot protection."""
    headers = ["-A", USER_AGENT]
    if os.environ.get("IE_PROBE") == "1":
        headers += ["-H", "X-IE-Probe: 1"]
    try:
        proc = subprocess.run(
            ["curl", "-sS", "-L", "-o", "/dev/null", "-w", "%{http_code}", "-m", str(timeout), *headers, url],
            text=True,
            capture_output=True,
            timeout=timeout + 5,
        )
        return int(proc.stdout.strip() or 0)
    except Exception:  # noqa: BLE001
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify live HTTP status of all cited comparison URLs")
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument("--delay", type=float, default=0.4, help="Seconds between requests")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    dataset = json.loads(args.data.read_text(encoding="utf-8"))
    results = []
    failures = 0
    blocked = 0
    for label, url in collect_urls(dataset):
        res = check_url(url, timeout=args.timeout, delay=args.delay)
        res["label"] = label
        results.append(res)
        if res.get("blocked"):
            blocked += 1
        elif not res["ok"]:
            failures += 1

    if args.as_json:
        print(
            json.dumps(
                {"checked": len(results), "failures": failures, "blocked": blocked, "results": results},
                indent=2,
            )
        )
    else:
        for res in results:
            tag = "OK" if res["ok"] else ("BLOCKED" if res.get("blocked") else "FAIL")
            via = " via curl" if res.get("via") == "curl" else ""
            print(f"[{tag}] {res['status']} ({res['elapsed_ms']} ms){via} {res['label']} -> {res['final_url']}")
        print(f"\nChecked {len(results)} URLs, {failures} failures, {blocked} blocked by bot protection (HTTP 403/429).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
