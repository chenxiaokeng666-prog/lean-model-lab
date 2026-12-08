# Lean Model Lab

**Lean Model Lab** aims to make a single independent researcher on a laptop or one consumer GPU capable of discovering, proving, or refuting a 10× frontier leap in LLM training or inference—and shipping an auditable discovery bundle any skeptic can reproduce in one command. Instead of leaving architecture, optimizer, and serving breakthroughs locked inside $10M+ frontier clusters or buried under irreproducible benchmark hype, Lean Model Lab combines a source-backed technique catalog, immutable experiment recipes, adversarial anti-gaming evaluators, crash-safe journaling, and complete resource accounting in pure Python 3.12+ standard library.

## Status: What Runs Today vs. 12-Month Direction

- **Available today (`1.0.0` local candidate `v1.0.0-rc.1`; no public release yet):**
  - **Model-free research control plane:** Source-backed catalog of inference and training techniques, research proposal validation/freezing/verification, composition interaction analysis, immutable recipes (`v1`–`v3`), strict independent anti-gaming evaluation, and an offline accessible HTML workbench.
  - **Real CPU inference & serving workflow:** Pinned `llama.cpp` profiles (`Qwen2.5-0.5B` and `Qwen2.5-14B-Instruct`), durable crash/recovery journaling, full-wall cost accounting, and redacted evidence exports.
  - **On `main` since the `v1.0.0-rc.1` tag (not in the tagged candidate) — environment preflight and reference trainer:** `lean-model-lab doctor` checks Python, workspace, the frozen workload, disk/memory visibility and optional backends without loading models; `lean-model-lab train` runs a deterministic pure-Python tiny-LM training contract and reference trainer (first rung of the M3 training ladder; a CPU reference for mechanism tests, not an LLM quality claim).
  - **Three completed bounded local research studies** (quality-constrained prefix-cache serving, negative candidate dependency-slicing & empirical routing controller, and systems prefix-reuse vs omission) plus separate three-cell reproduction receipts — see [Findings Overview](docs/release/FINDINGS-OVERVIEW.md), [PROGRESS.md](PROGRESS.md), and [STATUS.md](STATUS.md).
- **In progress over the next 12 months (not yet implemented today — see [ROADMAP.md](ROADMAP.md)):**
  - **Q1 (M1–M2):** Contributor-ready open-source foundation (done), `lean-model-lab doctor` (shipped) + <15s fresh-clone quickstart smoke, `study diff`, bounded resource-monitor overhead, and first external human reproductions.
  - **Q2 (M3):** **Local-first model-training lab** — seeded pure-Python reference trainer (shipped) scaling to PyTorch/MLX single-GPU models (1M–150M+ params), paired architecture & optimizer ablation harness (attention/state-space variants, norms, optimizers, schedules), and adversarial training evaluator falsifiers.
  - **Q3 (M4):** **Universal multi-backend inference & serving foundry** — pluggable `BackendAdapter` across `llama.cpp`, PyTorch, MLX, and vLLM/SGLang with quantization, speculation, KV-cache, and sensor-measured energy accounting.
  - **Q4 (M5):** **Autonomous hypothesis-to-refutation research loop & community frontier breakthroughs** — 50+ cataloged methods, 10+ independently reproduced external studies, and at least one independently confirmed mechanism beating the strongest baseline combination by ≥2× efficiency at matched quality or statistically significant held-out quality gain at fixed compute.
- **Explicitly out of scope at this stage:** Paid cloud/GPU spend, distributed multi-node clusters or training frontier-scale LLMs right now, and multi-user SaaS dashboards (100% local-first and offline-reproducible).

## Quick Start

The quick start targets the `main` branch (`doctor` and `train` are not in the `v1.0.0-rc.1` tag). Requires Python 3.12+ (core package uses only the Python standard library; no third-party packages required).

```sh
# 0. Check your environment and checkout (model-free, no network)
PYTHONPATH=src python3 -m lean_model_lab doctor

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

Train the default tiny character-level model with the deterministic reference trainer (pure Python, under a second on a laptop CPU; every step, held-out evaluation and nanosecond is in the ledger):

```sh
PYTHONPATH=src python3 -m lean_model_lab train create-recipe --output .cache/train-recipe.json
PYTHONPATH=src python3 -m lean_model_lab train run --recipe .cache/train-recipe.json --output .cache/train-run.json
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

Contributions are welcome from independent researchers and ML/systems engineers:

1. **Via GitHub PR (active today):** Pick an open issue labeled `quest` or `good first issue` (see [#4–#16](https://github.com/thepianistdirector/lean-model-lab/issues?q=is%3Aissue+is%3Aopen+label%3Aquest)) or browse the [249 contributor tasks](TASKS.md), read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md), write a failing test first, and open a focused pull request against `main`.
2. **Via [Tanduna](https://tanduna.com/projects/lean-model-lab):** Project coordination lives on Tanduna (`https://tanduna.com/projects/lean-model-lab`). The in-repo quest catalog lives in [tanduna/quests.json](tanduna/quests.json) (validated in CI by `tools/validate_quests.py`; `status: OPEN` quests are free to pick up). The [Tanduna project page](https://tanduna.com/projects/lean-model-lab) carries the same roadmap and the open quests as tasks; linking the GitHub repository there is tracked in [BLOCKERS.md](BLOCKERS.md).

See also [ROADMAP.md](ROADMAP.md), [ARCHITECTURE.md](ARCHITECTURE.md), [EXPERIMENTS.md](EXPERIMENTS.md), [docs/RESEARCH-MISSION.md](docs/RESEARCH-MISSION.md), and [PROGRESS.md](PROGRESS.md).

## Scientific Boundaries & License

- **No gaming:** No efficiency or quality claims from dropped requests, shortened outputs, changed tokenizers, data leakage, relaxed quality gates, or hidden compilation/startup/evaluation/retry costs. Missing telemetry stays `UNAVAILABLE`, and negative/inconclusive findings remain permanently visible.
- **License:** Original source, documentation, and synthetic fixtures are licensed under **AGPL-3.0-only** — see [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). No third-party model weights or backend binaries are redistributed in this repository.
