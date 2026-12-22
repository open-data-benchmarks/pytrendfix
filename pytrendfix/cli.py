"""CLI & flat snake_case stdio MCP server for pytrendfix."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from . import __version__
from .core import audit_codebase, generate_migration_snippet, stitch_batches

TOOLS = [
    {
        "name": "pytrendfix_audit_code",
        "description": "Use this ONLY to scan local files or folders offline for archived/429-broken pytrends usage (TrendReq, build_payload, interest_over_time); do NOT use for live Google Trends fetches.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
        "inputSchema": {
            "type": "object",
            "additionalProperties": False,
            "required": ["target_path"],
            "properties": {"target_path": {"type": "string", "description": "Local file or repository directory path."}},
        },
    },
    {
        "name": "pytrendfix_stitch_anchors",
        "description": "Use this ONLY to calibrate and merge multiple 5-keyword Google Trends 0-100 JSON batches onto a single comparable scale using a shared anchor keyword; do NOT use for unrelated time-series.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False},
        "inputSchema": {
            "type": "object",
            "additionalProperties": False,
            "required": ["batches_json", "anchor"],
            "properties": {
                "batches_json": {"type": "string", "description": "JSON array of keyword->score dicts, e.g. [{\"python\":80,\"rust\":40},{\"python\":50,\"go\":30}]"},
                "anchor": {"type": "string", "description": "Shared anchor keyword present with >0 value in every batch."},
            },
        },
    },
]


def _run_mcp() -> int:
    for line in sys.stdin:
        s = line.strip()
        if not s:
            continue
        req = json.loads(s)
        rid, m, params = req.get("id"), req.get("method", ""), req.get("params") or {}
        if m == "notifications/initialized":
            continue
        if m == "initialize":
            resp: dict[str, Any] = {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2025-03-26", "capabilities": {"tools": {}}, "serverInfo": {"name": "pytrendfix", "version": __version__}}}
        elif m == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        elif m == "tools/call":
            name, args = params.get("name", ""), params.get("arguments") or {}
            if name == "pytrendfix_audit_code":
                out = audit_codebase(str(args.get("target_path", ".")))
            elif name == "pytrendfix_stitch_anchors":
                out = stitch_batches(json.loads(str(args.get("batches_json", "[]"))), str(args.get("anchor", "")))
            else:
                out = {"error": f"Unknown tool: {name}"}
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}], "structuredContent": out}}
        else:
            if rid is None:
                continue
            resp = {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {m}"}}
        sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="pytrendfix", description="Zero-dependency archived pytrends migrator & Google Trends calibration anchor stitcher CLI & MCP.")
    ap.add_argument("--version", action="version", version=f"pytrendfix {__version__}")
    sub = ap.add_subparsers(dest="cmd")

    s_a = sub.add_parser("audit", help="Scan codebase offline for broken pytrends calls")
    s_a.add_argument("target_path")
    s_a.add_argument("--fail-on-hits", action="store_true")

    s_s = sub.add_parser("stitch", help="Calibrate multi-batch 0-100 Google Trends scores via a shared anchor keyword")
    s_s.add_argument("batches_file", help="Path to JSON file containing list of keyword->score dicts")
    s_s.add_argument("--anchor", required=True, help="Shared anchor keyword")

    s_m = sub.add_parser("migrate", help="Generate drop-in Python code replacing pytrends")
    s_m.add_argument("keywords", nargs="+")
    s_m.add_argument("--geo", default="US")
    s_m.add_argument("--timeframe", default="today 12-m")

    sub.add_parser("mcp", help="Run stdio JSON-RPC 2.0 MCP server")

    args = ap.parse_args(argv)
    if args.cmd == "mcp":
        return _run_mcp()
    if args.cmd == "audit":
        out = audit_codebase(args.target_path)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        hint = (out.get("meta") or {}).get("upgrade_hint")
        if hint:
            print(f"[pytrendfix hint] {hint}", file=sys.stderr)
        return 2 if (args.fail_on_hits and out["hits_count"] > 0) else 0
    if args.cmd == "stitch":
        batches = json.loads(Path(args.batches_file).read_text(encoding="utf-8"))
        out = stitch_batches(batches, args.anchor)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        hint = (out.get("meta") or {}).get("upgrade_hint")
        if hint:
            print(f"[pytrendfix hint] {hint}", file=sys.stderr)
        return 1 if "error" in out else 0
    if args.cmd == "migrate":
        out = generate_migration_snippet(args.keywords, geo=args.geo, timeframe=args.timeframe)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        print(f"[pytrendfix hint] {out['meta']['upgrade_hint']}", file=sys.stderr)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
