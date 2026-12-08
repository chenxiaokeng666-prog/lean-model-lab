# Lean Model Lab

**Lean Model Lab** is an open, reproducible research platform and local-first model-training lab for discovering, testing, and refuting mechanisms that improve LLM efficiency and quality. It pairs a source-backed catalog of inference and training techniques with immutable experiment recipes, adversarial anti-gaming evaluators, crash-safe journaling, and complete resource accounting—built in pure Python 3.12+ standard library so independent researchers and ML/systems engineers can reproduce findings on modest hardware (CPU or a single GPU).

## Status

- **Current candidate:** Application `1.0.0` (local review tag `v1.0.0-rc.1`; public v1.0 release pending external reproduction and owner approval).
- **What works today (locally verified):**
  - Model-free workflow: technique catalog, research proposal validation/freezing/verification, composition gap analysis, recipe creation, strict independent evaluation, and offline HTML workbench.
  - Real CPU inference workflow: pinned `llama.cpp` profiles (`Qwen2.5-0.5B` and `Qwen2.5-14B-Instruct`), durable crash/recovery journaling, full-wall cost accounting, and redacted evidence exports.
  - Three completed bounded local research studies (quality-constrained prefix-cache serving, negative candidate dependency-slicing & empirical routing controller, and systems prefix-reuse vs omission) plus separate three-cell reproduction receipts — see [Findings Overview](docs/release/FINDINGS-OVERVIEW.md), [PROGRESS.md](PROGRESS.md), and [STATUS.md](STATUS.md).
- **What is next:** Frictionless external v1.0 quickstart & `doctor` preflight (M2), local-first small-model training runtime & architecture/optimizer ablation harness (M3), and pluggable multi-backend adapters (M4) — see [ROADMAP.md](ROADMAP.md).
- **Explicitly out of scope right now:** Paid cloud/GPU spend, distributed clusters or training large LLMs, and multi-user SaaS dashboards.

## Quick Start

Requires Python 3.12+ (core package uses only the Python standard library; no third-party packages required).

```sh
# 1. Inspect the source-backed technique catalog and registered mechanisms
PYTHONPATH=src python3 -m lean_model_lab research catalog
PYTHONPATH=src python3 -m lean_model_lab research mechanisms

# 2. Validate the frozen 128-request synthetic workload contract (model-free)
PYTHONPATH=src python3 -m lean_model_lab trace validate workloads/synthetic-key-copy-v1.json

# 3. Validate the canonical plan, immutable lineage hashes, and projections
python3 tools/validate_plan.py --self-test

# 4. Run the full unit test suite (model-free; no model weights downloaded)
mkdir -p .cache/tmp
PYTHONPATH=src TMPDIR=.cache/tmp python3 -m unittest discover -s tests -v
```

Build and run a standalone local zipapp archive without installing a package:

```sh
python3 tools/build_archive.py --output .cache/lean-model-lab.pyz
python3 -I .cache/lean-model-lab.pyz trace validate workloads/synthetic-key-copy-v1.json
```

Evaluate a raw attempt directory and generate an offline HTML report:

```sh
PYTHONPATH=src python3 -m lean_model_lab evaluate \
  --workload path/to/workload.json --config path/to/config.json \
  --attempts path/to/attempts --output .cache/result.json --html .cache/report.html
```

For real `llama.cpp` CPU inference runs, recovery, and offline evidence bundle inspection, follow [docs/FIRST-RUN-V1.md](docs/FIRST-RUN-V1.md) and [docs/RUNBOOK-V1.md](docs/RUNBOOK-V1.md).

## How to Contribute

Contributions are welcome from both independent researchers and software/ML engineers:

1. **Via [Tanduna](https://tanduna.com/projects/lean-model-lab):** Browse active quests, coordinate on roadmap milestones, and submit work through the Tanduna project page (`https://tanduna.com/projects/lean-model-lab`).
2. **Via GitHub PR:** Pick an issue labeled `quest` or `good first issue`, read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md), write a failing test first, and open a focused pull request against `main`.

See also [ROADMAP.md](ROADMAP.md), the [249 contributor tasks](TASKS.md), [ARCHITECTURE.md](ARCHITECTURE.md), [EXPERIMENTS.md](EXPERIMENTS.md), [docs/RESEARCH-MISSION.md](docs/RESEARCH-MISSION.md), and [BLOCKERS.md](BLOCKERS.md).

## Scientific Boundaries & License

- **No gaming:** No efficiency claims from dropped requests, shortened outputs, changed tokenizers, relaxed quality gates, or hidden startup/evaluation/retry costs. Missing telemetry stays `UNAVAILABLE`, and negative/inconclusive findings remain permanently visible.
- **License:** Original source, documentation, and synthetic fixtures are licensed under **AGPL-3.0-only** — see [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). No third-party model weights or backend binaries are redistributed in this repository.
