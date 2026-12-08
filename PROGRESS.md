# Progress

Last updated: 2026-12-08. For detailed historical receipts from the September 2026 `v1.0.0-rc.1` campaign, see [STATUS.md](STATUS.md).

## Current State

- **Release candidate:** Local `1.0.0` (`v1.0.0-rc.1` tag on `main`); no public v1.0 release yet.
- **Available today (implemented & locally verified):**
  - Python 3.12+ standard-library CLI (`src/lean_model_lab/`) with immutable traces, configs, recipes (`v1`–`v3`), crash/recovery journaling, process/resource guards, independent evaluator, and offline HTML workbench.
  - Source-backed research technique catalog, proposal validation/freezing/composition, and registered intervention compilation (`llama.cpp` CPU adapter + structured context-slice mechanism + empirical acceptance controller).
  - Three completed bounded local research studies (quality-constrained prefix-cache serving, negative candidate context-slicing/controller study, and systems prefix-reuse vs omission study) with portable analyses and separate three-cell reproduction receipts (`docs/release/FINDINGS-OVERVIEW.md`).
  - `lean-model-lab doctor` model-free environment/workspace preflight (Q-001, PR #17).
  - `lean-model-lab train`: immutable training recipe contract and deterministic pure-Python tiny-LM reference trainer with per-step/held-out/wall-time ledger and explicit `COMPLETED` / `NONCONVERGENT` / `BUDGET_EXHAUSTED` / `FAILED` status (Q-006, PR #19) — the M3 foundation that Q-007 (paired ablations) and Q-008 (training falsifiers) build on.
  - GitHub Actions CI (`verify` on `ubuntu-latest`, PR #2 merged at `96344fb`; intermittent `ProcessLookupError` test race fixed in PR #18) passing plan self-tests (33 negative controls), 316+ unit tests, and standalone zipapp verification; `LICENSE` detected as `AGPL-3.0`.
- **Not yet implemented (tracked in Q1–Q4 roadmap in [ROADMAP.md](ROADMAP.md)):**
  - Frictionless external quickstart tools (end-to-end model-free smoke test, `study diff`, bounded resource-monitor overhead).
  - Rest of the local-first model-training lab (single-GPU PyTorch/MLX scaling ladder, paired architecture/optimizer ablation harness, anti-gaming training evaluator falsifiers).
  - Pluggable multi-backend inference/serving adapter layer (`BackendAdapter` across `llama.cpp`, PyTorch, MLX, vLLM/SGLang) and sensor-measured energy accounting.
  - Public v1.0 external reproduction (tracked in [BLOCKERS.md](BLOCKERS.md)).
- **Open contributor quests:** 10 of 12 in [tanduna/quests.json](tanduna/quests.json) (`status: OPEN`; Q-001 and Q-006 are `DONE`), mirrored as GitHub issues labeled `quest` and as published tasks on the [Tanduna project page](https://tanduna.com/projects/lean-model-lab) (repository linked; wave plan published 2026-12-08).

## 12-Month Milestone Tracker

| Milestone | Quarter | Status | Notes |
| --- | --- | --- | --- |
| **M1 — Contributor-Ready Open-Source Foundation** | Q1 (Months 1–3) | Done | CI + AGPL-3.0 license cleanup merged (PR #2); bold 12-month vision, roadmap, and contributor docs merged (PR #3); 12 Tanduna quests (`tanduna/quests.json`) + validator + GitHub issues `#4`–`#16` (PR #14). Tanduna project page carries the roadmap, the linked repository and the published wave-1 plan with the open quests. |
| **M2 — Zero-Friction External Quickstart & Reproduction** | Q1 (Months 1–3) | In progress | `doctor` preflight CLI (done, PR #17), <15s fresh-clone quickstart smoke, `study diff`, bounded resource-monitor overhead, and first external reproduction. |
| **M3 — Local-First Model-Training Lab (Small to Any-Size Ladder)** | Q2 (Months 4–6) | In progress | Deterministic stdlib reference trainer (done, PR #19), PyTorch/MLX single-GPU training adapter, paired architecture/optimizer ablations, and adversarial training falsifiers. |
| **M4 — Universal Multi-Backend Inference & Serving Foundry** | Q3 (Months 7–9) | Planned | `BackendAdapter` protocol across `llama.cpp`, PyTorch, MLX, and vLLM/SGLang; quantization/speculation/KV-cache studies; sensor-measured energy accounting. |
| **M5 — Autonomous Research Loop & Community Frontier Discoveries** | Q4 (Months 10–12) | Blocked on M1–M4 + owner approval | 50+ cataloged techniques, automated falsifier/ablation synthesis, 10+ independent external reproductions, ≥1 independently confirmed frontier-moving discovery, and owner-authorized public release. |
