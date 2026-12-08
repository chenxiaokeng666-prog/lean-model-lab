# Progress

Last updated: 2026-12-08. For detailed historical receipts from the September 2026 `v1.0.0-rc.1` campaign, see [STATUS.md](STATUS.md).

## Current State

- **Release candidate:** Local `1.0.0` (`v1.0.0-rc.1` tag on `main`); no public v1.0 release yet.
- **Core platform (implemented & locally verified):**
  - Python 3.12+ standard-library CLI (`src/lean_model_lab/`) with immutable traces, configs, recipes (`v1`–`v3`), crash/recovery journaling, process/resource guards, independent evaluator, and offline HTML workbench.
  - Source-backed research technique catalog, proposal validation/freezing/composition, and registered intervention compilation (`llama.cpp` CPU adapter + structured context-slice mechanism + empirical acceptance controller).
  - Three completed bounded local research studies (quality-constrained prefix-cache serving, negative candidate context-slicing/controller study, and systems prefix-reuse vs omission study) with portable analyses and separate three-cell reproduction receipts (`docs/release/FINDINGS-OVERVIEW.md`).
  - Baseline verification on Linux (`t3-lab`, 2026-12-08): `validate_plan.py --self-test` passes (33 negative controls); `unittest` passes all tests.
- **Not yet implemented:**
  - Local-first small-model training runtime and optimizer/architecture ablation harness (M3 in `ROADMAP.md`).
  - Pluggable multi-backend inference adapter interface (`BackendAdapter`) and optional PyTorch/MLX/vLLM adapters (M4 in `ROADMAP.md`).
  - Public v1.0 external reproduction and native Tanduna publication (tracked in [BLOCKERS.md](BLOCKERS.md)).

## Active Milestone Tracker

| Milestone | Status | Notes |
| --- | --- | --- |
| **M1 — Contributor-Ready Open-Source Foundation** | In progress | CI workflow, `.github/review-models.json`, AGPL-3.0 license header cleanup (T1); updated `ROADMAP.md`, `AGENTS.md`, `README.md`, `CONTRIBUTING.md`, `PROGRESS.md`, `BLOCKERS.md` (T2); Tanduna quests catalog & GitHub issues (T3). |
| **M2 — Frictionless External v1.0 Quickstart & Reproduction** | Planned | `doctor` preflight CLI, model-free end-to-end smoke test, `study diff` CLI, and resource-monitor overhead measurement. |
| **M3 — Local-First Small-Model Training Lab** | Planned | Deterministic stdlib-only toy-LM trainer contract, paired architecture/optimizer ablation harness, and anti-gaming training evaluator falsifiers. |
| **M4 — Multi-Backend Adapter Layer (CPU & Single GPU)** | Planned | `BackendAdapter` protocol decoupling `runner` from `llama_adapter`, mock/echo test backend, and optional local PyTorch backend. |
| **M5 — Public v1.0 Release & Independent Reproductions** | Blocked on M1–M2 + owner approval | Requires external-person reproduction receipt and owner release authorization (`BLOCKERS.md`). |
