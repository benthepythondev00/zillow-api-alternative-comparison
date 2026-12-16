#!/usr/bin/env python3
"""Cost benchmark for the Zillow API alternative comparison.

Reads data/providers_2026.json and reports the effective cost of 1,000 units
for every plan that exposes a price and an included volume. Per-listing plans
and request-priced plans are reported in separate tables because one request
can return many rows.

Usage:
    python3 scripts/cost_benchmark.py
    python3 scripts/cost_benchmark.py --json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "providers_2026.json"

ROW_UNITS = {"listings", "results"}


def load_data(path: Path = DATA) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def cost_for_1000(tier: dict) -> float | None:
    """Return the USD cost of 1,000 units for one plan, or None if not computable."""
    if "per_unit_usd" in tier:
        return round(tier["price_usd"] + tier["per_unit_usd"] * 1000, 2)
    included = tier.get("included") or 0
    price = tier.get("price_usd") or 0
    if included >= 1000:
        return round(price / included * 1000, 2)
    overage = tier.get("overage_usd")
    if overage is not None:
        return round(price + (1000 - included) * overage, 2)
    return None


def benchmark_rows(data: dict | None = None) -> list[dict]:
    data = data or load_data()
    rows = []
    for provider in data["providers"]:
        for tier in provider.get("tiers") or []:
            cost = cost_for_1000(tier)
            rows.append(
                {
                    "provider": provider["name"],
                    "slug": provider["slug"],
                    "self": bool(provider.get("self")),
                    "label": tier["label"],
                    "billing": tier.get("billing", ""),
                    "included": tier.get("included"),
                    "unit": tier.get("unit", ""),
                    "cost_per_1000": cost,
                    "note": tier.get("note", ""),
                }
            )
    return rows


def _table(rows: list[dict]) -> str:
    out = [
        "| Provider | Plan | Included | Unit | Cost for 1,000 units (USD) | Note |",
        "| --- | --- | ---: | --- | ---: | --- |",
    ]
    for row in rows:
        cost = row["cost_per_1000"]
        cost_text = "n/a" if cost is None else f"${cost:,.2f}"
        included = row["included"]
        included_text = "n/a" if included is None else f"{included:,}"
        out.append(
            f"| {row['provider']} | {row['label']} | {included_text} | {row['unit']} | {cost_text} | {row['note']} |"
        )
    return "\n".join(out)


def render_markdown(data: dict | None = None) -> str:
    data = data or load_data()
    rows = benchmark_rows(data)
    per_row = [r for r in rows if r["unit"] in ROW_UNITS]
    volume = [r for r in rows if r["unit"] not in ROW_UNITS]
    quote_only = [p["name"] for p in data["providers"] if not p.get("tiers")]
    parts = [
        "### Per-listing and per-result plans",
        "",
        _table(per_row),
        "",
        "### Request, token, record and call plans",
        "",
        _table(volume),
        "",
        "### Quote-only or credit-based providers",
        "",
        ", ".join(quote_only) if quote_only else "None",
        "",
    ]
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute cost per 1,000 units from the verified provider dataset")
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--data", type=Path, default=DATA)
    args = parser.parse_args()

    data = load_data(args.data)
    if args.as_json:
        print(json.dumps({"benchmark": benchmark_rows(data)}, indent=2))
    else:
        print(render_markdown(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
