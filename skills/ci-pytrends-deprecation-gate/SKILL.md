---
name: ci-pytrends-deprecation-gate
description: "Block newly added archived pytrends imports in CI pull requests with --fail-on-hits."
---

# CI pytrends Deprecation Gate

Run `uvx pytrendfix audit src/ --fail-on-hits` in GitHub Actions to prevent unmaintained pytrends imports from entering production.
