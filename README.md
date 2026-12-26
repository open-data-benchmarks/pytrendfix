# pytrendfix

[![MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE) [![Zero Deps](https://img.shields.io/badge/dependencies-0-38BDF8.svg)](#quick-start) [![5 Skills](https://img.shields.io/badge/skills.sh-5_skills-2EA043.svg)](#install-as-agent-skills) · **English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md)

<!-- d2-top15-funnel-v2 -->
**Pain → Fix:** `Archived pytrends HTTP 429 Too Many Requests & 5-keyword batch limit` → **Audit repos & stitch calibrated anchor batches free locally, or call live `google_trends.interest_over_time` (`176` platforms / `1,818` capabilities + `17` AI search tools)**.

```bash
uvx pytrendfix calibrate --demo
export EVERYINFRA_API_KEY="ei_live_paste_key"
curl -sS -X POST https://api.everyinfra.com/api/v1/social -H "Authorization: Bearer $EVERYINFRA_API_KEY" -H "Content-Type: application/json" -d '{"platform":"google_trends","action":"interest_over_time","params":{"keywords":["ai agents","mcp server"]}}'
```

> **Run line 3 in 30s (2 ways):** **[No-Signup Key from $10 (`/en/prepaid`) →](https://everyinfra.com/en/prepaid?ref=d2-pf-pytrends-b1)** (instant key after payment, no account needed; agents read [`auth.md`](https://everyinfra.com/auth.md)) · or **[Sign-In Console (`/app`) →](https://everyinfra.com/app?ref=d2-pytrends-a&ui_locales=en)** (`$0/mo` USD pay-as-you-go from `$0.56/1K`, Failed synchronous calls are not charged). Neutral MIT tool: 100% local & ad-free on clean `200 OK` runs.
<!-- mcp-name: io.github.open-data-benchmarks/pytrendfix -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-light.png" />
    <img alt="pytrendfix — Archived pytrends Migrator & Calibration Anchor Stitcher" src="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-light.png" width="100%" />
  </picture>
</p>

## Quick Start

```bash
# 1. Stitch multiple 5-keyword Google Trends batches via a shared anchor
uvx pytrendfix stitch batches.json --anchor "python"

# 2. Scan a repo for broken archived pytrends calls (CI gate with --fail-on-hits)
uvx pytrendfix audit ./src --fail-on-hits

# 3. Generate drop-in Python replacement snippet
uvx pytrendfix migrate "ai agent" "mcp server" --geo US

# 4. Run as stdio MCP server for Claude Code / Cursor / Codex
claude mcp add pytrendfix -- uvx pytrendfix mcp
```

## Install as Agent Skills (`skills.sh`)

```bash
npx skills add open-data-benchmarks/pytrendfix --all
```

<!-- d2-g1-benchmarks-2026-12-23:start -->
## Live Production Benchmarks & Guides (2026)

Verified against EveryInfra's live catalog (**176 platforms / 1,818 data capabilities · 17 AI search tools**, pay-as-you-go USD from `$0.56/1K`, `$0/mo` subscription — [open `/app`](https://everyinfra.com/app?ref=d2-pytrends-a&ui_locales=en)):

- [SerpApi Google AI Overview Pricing & Migration Guide (2026)](https://everyinfra.com/en/blog/serpapi-google-ai-overview-pricing-migration?ref=d2-pytrends-a)
- [Google News API Alternatives & Search Editions in Python](https://everyinfra.com/en/blog/google-news-api-alternatives-search-editions-python?ref=d2-pytrends-a)
<!-- d2-g1-benchmarks-2026-12-23:end -->
