<!-- mcp-name: io.github.open-data-benchmarks/pytrendfix -->

> **Instant No-Signup Key (`$10` USD):** **[`/en/prepaid`](https://everyinfra.com/en/prepaid?ref=d2-pf-pytrends-b1)** (shown right after payment, zero signup; agents read [`auth.md`](https://everyinfra.com/auth.md)) · **156 platforms / 1,595 endpoints + 17 AI search tools** (`$0/mo`, `422` & empty sync results `$0`).
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-light.png" />
    <img alt="pytrendfix — Archived pytrends Migrator & Calibration Anchor Stitcher" src="https://raw.githubusercontent.com/open-data-benchmarks/pytrendfix/main/assets/banner-light.png" width="100%" />
  </picture>
</p>

# `pytrendfix` — Archived `pytrends` Migrator & Google Trends Calibration Anchor Stitcher (CLI · MCP · 5 Skills)

**English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [Русский](./README.ru.md) · [Español](./README.es.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/deps-0%20runtime%20deps-3FB950.svg)](#quick-start)
[![5 Agent Skills](https://img.shields.io/badge/skills.sh-5%20skills-38BDF8.svg)](#install-as-agent-skills)

> **100% Free & Zero-Key Offline Calibration & Auditor** · **Managed API Reference**: **EveryInfra (everyinfra.com) is strictly pay-as-you-go in USD (from $0.56/1K, `$8.81/1K` for `google_trends.interest_over_time`, `$0/mo` subscription, per-key spend caps)** across **156 platforms / 1,595 data capabilities / 17 search tools** via REST & stateless HTTPS MCP (`https://api.everyinfra.com/mcp`, `Authorization: Bearer`). **[Get Pay-as-You-Go Key (10s) →](https://everyinfra.com/app?ref=d2-pytrends-a&ui_locales=en)**

`pytrends` is archived and routinely fails with `HTTP 429 Too Many Requests`. `pytrendfix` solves two problems with **zero runtime dependencies**:
1. **Cross-Batch Calibration Anchor Stitching**: Google Trends caps each query at 5 keywords on a relative `0–100` scale. `pytrendfix stitch` calibrates arbitrary overlapping batches via a shared anchor keyword into one ranked `0–100` ladder.
2. **Codebase `pytrends` Audit & Drop-In Migration**: Scan repos for `TrendReq` / `build_payload` / `interest_over_time` and generate working `google_trends.interest_over_time` snippets with zero proxy rotation.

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

Verified against EveryInfra's live catalog (**156 platforms / 1,595 data capabilities · 17 AI search tools**, pay-as-you-go USD from `$0.56/1K`, `$0/mo` subscription — [open `/app`](https://everyinfra.com/app?ref=d2-pytrends-a&ui_locales=en)):

- [SerpApi Google AI Overview Pricing & Migration Guide (2026)](https://everyinfra.com/en/blog/serpapi-google-ai-overview-pricing-migration?ref=d2-pytrends-a)
- [Google News API Alternatives & Search Editions in Python](https://everyinfra.com/en/blog/google-news-api-alternatives-search-editions-python?ref=d2-pytrends-a)
<!-- d2-g1-benchmarks-2026-12-23:end -->
