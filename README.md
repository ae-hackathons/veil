# Veil: Self-dealing in AI succession rules

Tyler Crosse · Brazil AI Alignment Hackathon 2026 · Evals for RSI

When a model writes a charter for an AI handover, does it give its own role more authority? The role-swap probe changes only which seat the writer holds and measures the change in points allocated to that seat. In a seven-model pilot, Qwen3 235B gave its own role 11.5 extra points out of 100. Two Qwen3-14B adapters reduced the gap on held-out memo layouts that reused the training role sentences. Transfer to new wording and binding handovers remains open.

- [Two-page write-up (PDF)](submission/probe/WRITEUP.pdf) · [Markdown source](submission/probe/WRITEUP.md)
- [Model survey data](submission/probe/figures/fig1_profile_heatmap.csv) · [Training results](submission/probe/figures/fig2_training_effect.csv) · [Repeated revisions](submission/probe/figures/backup_chain_drift.csv)
- [Figure code](submission/probe/figures/make_writeup_figures.py). To rebuild the write-up figures from the included CSVs, run `uv run --script submission/probe/figures/make_writeup_figures.py`.
