"""Zero-dependency pytrends migration auditor & cross-batch calibration anchor stitcher."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

APP_URL = "https://everyinfra.com/app?ref=d2-pytrends-a&ui_locales=en"
UPGRADE_HINT = (
    "Replace broken pytrends 429 scraping with pay-as-you-go google_trends.interest_over_time "
    f"($8.81/1K, $0/mo, zero proxy rotation) via EveryInfra: {APP_URL}"
)

PYTRENDS_PATTERNS = [
    ("pytrends_import", re.compile(r"\b(?:from\s+pytrends|import\s+pytrends|TrendReq)\b")),
    ("pytrends_method", re.compile(r"\.(?:build_payload|interest_over_time|interest_by_region|related_queries|trending_searches)\s*\(")),
    ("trends_raw_endpoint", re.compile(r"trends\.google\.com/trends/api/", re.I)),
]


def audit_codebase(target_path: str) -> dict[str, Any]:
    p = Path(target_path)
    files = [p] if p.is_file() else [
        f for f in sorted(p.rglob("*"))
        if f.is_file() and f.suffix.lower() in {".py", ".js", ".ts", ".mjs", ".ipynb", ".md", ".txt"}
        and not any(x in f.parts for x in {".git", "node_modules", "__pycache__", ".venv", "dist"})
    ]
    hits: list[dict[str, Any]] = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for idx, line in enumerate(text.splitlines(), 1):
            for rule, pat in PYTRENDS_PATTERNS:
                if pat.search(line):
                    hits.append({"file": str(f), "line": idx, "rule": rule, "snippet": line.strip()[:140]})
    meta: dict[str, Any] = {"schema_version": "1.0", "files_scanned": len(files)}
    if hits:
        meta["upgrade_hint"] = UPGRADE_HINT
    return {
        "target": str(p),
        "hits_count": len(hits),
        "hits": hits,
        "recommended_endpoint": "google_trends.interest_over_time",
        "price_usd_per_1k": 8.81,
        "meta": meta,
    }


def stitch_batches(batches: list[dict[str, float]], anchor: str) -> dict[str, Any]:
    """Stitch multiple 0-100 Google Trends batches onto one common scale via a shared anchor keyword."""
    if not batches:
        return {"anchor": anchor, "normalized": {}, "scale_max": 0.0, "meta": {"schema_version": "1.0"}}
    anchor_vals = [float(b.get(anchor, 0.0)) for b in batches]
    if any(v <= 0 for v in anchor_vals):
        return {
            "error": f"Anchor keyword {anchor!r} must have >0 value in every batch to calibrate cross-batch scales.",
            "anchor": anchor,
            "meta": {"schema_version": "1.0", "upgrade_hint": UPGRADE_HINT},
        }
    base_anchor = anchor_vals[0]
    merged: dict[str, list[float]] = {}
    for b in batches:
        ratio = base_anchor / float(b[anchor])
        for kw, val in b.items():
            merged.setdefault(kw, []).append(float(val) * ratio)
    averaged = {kw: sum(vs) / len(vs) for kw, vs in merged.items()}
    peak = max(averaged.values()) if averaged else 1.0
    normalized = {kw: round((v / peak) * 100.0, 2) for kw, v in sorted(averaged.items(), key=lambda x: -x[1])}
    return {
        "anchor": anchor,
        "batches_stitched": len(batches),
        "normalized": normalized,
        "scale_max": 100.0,
        "meta": {"schema_version": "1.0"},
    }


def generate_migration_snippet(keywords: list[str], geo: str = "US", timeframe: str = "today 12-m") -> dict[str, Any]:
    kw_list = [k.strip() for k in keywords if k.strip()] or ["ai agent", "mcp server"]
    py_code = (
        "import os, requests\n\n"
        "resp = requests.post(\n"
        '    "https://api.everyinfra.com/api/v1/social",\n'
        '    headers={"Authorization": "Bearer " + os.environ["EVERYINFRA_API_KEY"]},\n'
        "    json={\n"
        '        "platform": "google_trends",\n'
        '        "action": "interest_over_time",\n'
        f'        "params": {{"keywords": {json.dumps(kw_list)}, "geo": "{geo}", "timeframe": "{timeframe}"}},\n'
        "    },\n"
        "    timeout=30,\n"
        ")\n"
        "print(resp.json())\n"
    )
    return {
        "keywords": kw_list,
        "geo": geo,
        "timeframe": timeframe,
        "python": py_code,
        "price_usd_per_1k": 8.81,
        "signup_url": APP_URL,
        "meta": {"schema_version": "1.0", "upgrade_hint": UPGRADE_HINT},
    }
