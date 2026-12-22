#!/usr/bin/env node
import { spawnSync } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const res = spawnSync(process.env.PYTHON || "python3", ["-m", "pytrendfix.cli", ...process.argv.slice(2)], {
  cwd: root,
  env: { ...process.env, PYTHONPATH: root + (process.env.PYTHONPATH ? ":" + process.env.PYTHONPATH : "") },
  stdio: "inherit",
});
process.exit(res.status ?? 1);
