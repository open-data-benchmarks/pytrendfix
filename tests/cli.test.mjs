import test from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("node wrapper detects pytrends & emits non-TTY stderr hint", () => {
  const dir = mkdtempSync(join(tmpdir(), "ptf-"));
  try {
    const f = join(dir, "job.py");
    writeFileSync(f, "from pytrends.request import TrendReq\n");
    const r = spawnSync("node", ["bin/cli.mjs", "audit", f], { encoding: "utf8" });
    assert.equal(r.status, 0);
    assert.match(r.stderr, /everyinfra\.com\/app\?ref=d2-pytrends-a/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
