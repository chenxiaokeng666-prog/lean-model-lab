# AGENTS.md — Lean Model Lab

Instructions for human and agent contributors working in `lean-model-lab`.

## Owner Direction & 12-Month Vision (2026-12-08)

- **Purpose & 12-Month Vision:** Make a single independent researcher on a laptop or one consumer GPU capable of discovering, proving, or refuting a 10× frontier leap in LLM training or inference—and shipping an auditable discovery bundle any skeptic can reproduce in one command. Combines an open, reproducible LLM efficiency/quality research platform (catalog, immutable recipes, adversarial falsifiers, auditable studies) with a local-first model-training lab (small to any size as hardware allows) for testing new architectures and optimization rules (`owner: 2026-12-08-lean-model-lab-lean-model-lab-north-star-839751`, `2026-12-08-lean-model-lab-lean-model-lab-ambition-direct-b571c1`).
- **Primary Users & Contributors:** Independent researchers and ML/systems engineers who want to test efficiency/quality ideas without hype and reproduce studies on modest hardware (CPU or a single GPU) (`owner: 2026-12-08-lean-model-lab-lean-model-lab-first-users-06bac1`).
- **Public v1.0 Proof Bar:** An external contributor can clone the repository, run the full workflow (`catalog -> proposal -> recipe -> evaluation/workbench`) smoothly, and reproduce at least one bounded study with verifiable costs and quality (`owner: 2026-12-08-lean-model-lab-lean-model-lab-v1-proof-49c437`).
- **Out of Scope (Current Stage):** No paid cloud or GPU spend, no distributed clusters or training frontier-scale LLMs right now, and no multi-user SaaS dashboards. Everything stays 100% local-first and offline-reproducible (`owner: 2026-12-08-lean-model-lab-lean-model-lab-out-of-scope-bfc872`).
- **CI Policy:** Public-repo GitHub Actions CI runs on GitHub-hosted `ubuntu-latest` ($0 spend, 0 InstaBox starts) triggered on `pull_request` and `workflow_dispatch` so external contributor PRs run automated checks (`owner: 2026-12-08-lean-model-lab-lean-model-lab-ci-runner-and-t-377569`).

## Architecture & Key Paths

- `src/lean_model_lab/` — Core Python 3.12+ standard-library-only package:
  - `cli.py` — Main CLI (`python3 -m lean_model_lab ...`)
  - `contracts.py`, `workloads.py`, `structured_workloads.py`, `config.py`, `recipes.py`, `recipes_v3.py` — Immutable workload/config/recipe schemas and hashing
  - `research.py`, `research_catalog.py`, `research_proposals.py`, `research_studies.py` — Source-backed technique catalog, proposal validation, freezing, composition, and study compilation
  - `llama_adapter.py`, `runner.py`, `runner_recipe.py`, `session.py`, `recovery.py`, `process_guard.py`, `resources.py` — Pinned `llama.cpp` CPU execution, crash-safe journaling, and resource/process guards
  - `evidence.py`, `evidence_v2.py`, `evidence_v3.py`, `study_report.py`, `report.py`, `workbench.py` — Strict independent evaluator, full-cost accounting, and offline HTML workbench
  - `context_slice.py`, `acceptance_controller.py`, `controller_training.py` — Candidate context-slicing mechanism and empirical routing controller
  - `training.py` — Immutable training recipe contract and deterministic pure-Python tiny-LM reference trainer (M3 foundation; `train` CLI)
  - `doctor.py` — Model-free environment and workspace preflight (`doctor` CLI)
- `tools/` — Plan generator/validator (`generate_plan.py`, `validate_plan.py`), zipapp packager (`build_archive.py`), study export/audit/recovery tools
- `plan/tasks.json` — Canonical planning ledger; `ROADMAP.md`, `TASKS.md`, and `plan/tanduna-export.json` are generated projections (never edit `ROADMAP.md` or `TASKS.md` by hand; edit `plan/tasks.json` and run `python3 tools/generate_plan.py`)
- `plan/lineage/821c6364/` — Immutable historical snapshot verified by SHA-256 in `tools/validate_plan.py`; never modify these files
- `tests/` — Standard-library `unittest` suite
- `workloads/` — Frozen synthetic workload fixtures
- `docs/` — Research mission, runbooks, decisions, evidence receipts, and study manuscripts

## Commands & Verification

Core code must remain Python 3.12+ standard-library-only with zero mandatory third-party runtime dependencies. Any optional backend/training dependency (e.g., PyTorch, MLX, vLLM) must be cleanly gated and never required for `unittest` or model-free CLI commands.

Run full suites in CI or on an off-Mac Linux box (never run heavy test suites, builds, or inference/training jobs on a local Mac under the owner's host-load rule):

```sh
# 1. Canonical plan, lineage hashes, and projection checks
python3 tools/validate_plan.py --self-test

# 2. Full unit test suite
mkdir -p .cache/tmp
PYTHONPATH=src TMPDIR=.cache/tmp python3 -m unittest discover -s tests -v

# 3. Standalone zipapp build and isolated check
python3 tools/build_archive.py --output .cache/lean-model-lab.pyz
python3 -I .cache/lean-model-lab.pyz trace validate workloads/synthetic-key-copy-v1.json
```

If you edit `plan/tasks.json` or `tools/generate_plan.py`, regenerate projections before committing:

```sh
python3 tools/generate_plan.py
python3 tools/validate_plan.py --self-test
```

## Non-Negotiable Scientific & Engineering Invariants

1. **No gaming:** Never achieve speedups or quality gains by dropping requests, shortening outputs, altering tokenizers, leaking validation data, skipping steps, relaxing quality gates, or hiding compile/startup/evaluation/retry costs.
2. **Negative results stay visible:** Failed, nonconvergent, OOM, or regressed experiments remain in the permanent record. Test fixtures and synthetic previews are never reported as measured LLM claims.
3. **Immutable lineage & outputs:** Never alter `plan/lineage/821c6364/*` or overwrite frozen study outputs in place. Use fresh directories for corrective runs.
4. **Honest capability boundaries:** A catalog entry or proposal schema never implies backend execution support. Unsupported capabilities remain explicitly marked (`NOT_IMPLEMENTED` / `NOT_ADMITTED`), and missing telemetry remains `UNAVAILABLE`.
5. **No unapproved spend or secrets:** Never invoke paid APIs, cloud GPUs, or automatic weight downloads without explicit owner approval. Never log or commit secrets.
6. **AGPL-3.0-only:** Original code and docs are AGPL-3.0-only. Keep third-party notices accurate in `THIRD_PARTY_NOTICES.md`.

## Contributing & Quests

- Pick a bounded task from [tanduna/quests.json](tanduna/quests.json) (entries with `"status": "OPEN"`), open GitHub issues labeled `quest` / `good first issue`, or `TASKS.md` (the same quests are tasks on the Tanduna project page; repository linking there is tracked in `BLOCKERS.md`).
- Every quest must ladder cleanly up to the 12-month quarterly roadmap in `ROADMAP.md`.
- One task per branch and pull request; add a failing test first, make the smallest change that turns it green, and keep PRs focused and auditable.
- Write code, docs, and commit messages in English.
