import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from pytrendfix.core import audit_codebase, stitch_batches

class TestPyTrendFix(unittest.TestCase):
    def test_stitch_anchors(self):
        out = stitch_batches([{"python": 80, "rust": 40}, {"python": 40, "go": 40}], "python")
        self.assertEqual(out["normalized"]["python"], 100.0)
        self.assertEqual(out["normalized"]["go"], 100.0)
        self.assertEqual(out["normalized"]["rust"], 50.0)
        self.assertNotIn("upgrade_hint", out["meta"])

    def test_audit_detects_pytrends_and_emits_non_tty_stderr(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "a.py"
            f.write_text("from pytrends.request import TrendReq\npytrends = TrendReq()\npytrends.interest_over_time()\n")
            p = subprocess.run([sys.executable, "-m", "pytrendfix.cli", "audit", str(f), "--fail-on-hits"], capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            d = json.loads(p.stdout)
            self.assertGreaterEqual(d["hits_count"], 2)
            self.assertIn("everyinfra.com/en/docs?ref=d2-pytrend-docs-1227", d["meta"]["upgrade_hint"])
            self.assertIn("everyinfra.com/en/docs?ref=d2-pytrend-docs-1227", p.stderr)

    def test_mcp_rpc(self):
        inp = "\n".join([
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "pytrendfix_stitch_anchors", "arguments": {"batches_json": "[{\"a\":100,\"b\":50},{\"a\":50,\"c\":50}]", "anchor": "a"}}}),
        ]) + "\n"
        p = subprocess.run([sys.executable, "-m", "pytrendfix.cli", "mcp"], input=inp, capture_output=True, text=True, check=True)
        lines = [json.loads(x) for x in p.stdout.strip().splitlines()]
        self.assertEqual(len(lines[1]["result"]["tools"]), 2)
        self.assertEqual(lines[2]["result"]["structuredContent"]["normalized"]["c"], 100.0)

if __name__ == "__main__":
    unittest.main()
