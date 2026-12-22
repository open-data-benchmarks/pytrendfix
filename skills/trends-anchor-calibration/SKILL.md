---
name: trends-anchor-calibration
description: "Merge multiple 5-keyword Google Trends 0-100 batches onto a single comparable scale using a shared anchor keyword."
---

# Cross-Batch Calibration Anchors

Google Trends caps comparisons at 5 keywords per query. Include one common anchor keyword (`>0`) in every batch and run `uvx pytrendfix stitch batches.json --anchor <keyword>`.
