# Contributing to Lean Model Lab

Thank you for contributing to **Lean Model Lab**! Our 12-month goal is to make a single independent researcher on a laptop or one consumer GPU capable of discovering, proving, or refuting a 10× frontier leap in LLM training or inference—without hype, hidden costs, or benchmark gaming.

## Where to Start

1. Read [README.md](README.md), [ROADMAP.md](ROADMAP.md), [AGENTS.md](AGENTS.md), and [PROGRESS.md](PROGRESS.md).
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) and [EXPERIMENTS.md](EXPERIMENTS.md) if your change touches contracts, evaluators, runners, or training loops.
3. Choose a bounded task:
   - **GitHub (active today):** Pick an open issue labeled `quest` or `good first issue`, or browse the [canonical task ledger](TASKS.md).
   - **Tanduna:** Follow project coordination on [Tanduna](https://tanduna.com/projects/lean-model-lab) and browse the in-repo quest catalog in [tanduna/quests.json](tanduna/quests.json) (`python3 tools/validate_quests.py`). Pick quests with `"status": "OPEN"`. The open quests are also tasks on the Tanduna project page; linking the repository there is tracked in [BLOCKERS.md](BLOCKERS.md).

## Workflow & Pull Requests

- **One bounded task per branch and PR.** Keep PRs focused, auditable, and easy to review.
- **Test first.** Add a test that fails before your change and passes after. Core code must remain Python 3.12+ standard-library-only; optional dependencies (such as PyTorch or MLX for future adapters) must stay cleanly gated so `unittest` passes without them.
- **Run verification before opening a PR:**
  ```sh
  python3 tools/validate_plan.py --self-test
  mkdir -p .cache/tmp
  PYTHONPATH=src TMPDIR=.cache/tmp python3 -m unittest discover -s tests -v
  ```
- **Plan & roadmap updates:** `plan/tasks.json` is the canonical task/evidence ledger. Never hand-edit `ROADMAP.md`, `TASKS.md`, or `plan/tanduna-export.json`; edit `plan/tasks.json` and run `python3 tools/generate_plan.py`, then verify with `python3 tools/validate_plan.py --self-test`. Never modify `plan/lineage/821c6364/*`.
- **Language:** Write code, documentation, and commit messages in English.
- **PR description:** Explain the problem, your solution, the exact commands and test results you ran, and honest limitations. Submitting a PR does not authorize automatic merge, release, or paid resource spend; Lucas Santana is the project maintainer.

## Scientific & Evidence Invariants

- **Never weaken a contract to go green.** Do not weaken metrics, tolerances, holdouts, token-parity checks, or privacy boundaries.
- **No gaming:** No speedup or quality gain from dropping requests, shortening outputs, altering tokenizers, leaking validation data, skipping training steps, skipping quality evaluation, or hiding compile/startup/evaluation/retry costs.
- **Keep negative results visible:** Record failed, nonconvergent, OOM, cancelled, and inconclusive attempts. Test fixtures, synthetic previews, and profiler projections are never reported as measured model performance.
- **No unauthorized spend or data:** No private prompts, unauthorized model weights, arbitrary untrusted code execution, or unapproved cloud/GPU spend.
- **Fresh output paths:** Preserve frozen study directories; use a fresh output directory for any corrective run.

## High-Value Contribution Areas (Laddering to Q1–Q4 Roadmap)

- **Q1 — Frictionless external reproduction:** `doctor` preflight CLI, <15s fresh-clone quickstart smoke, `study diff`, controlled measurement of workspace resource-monitor overhead (`src/lean_model_lab/resources.py`), and accessible offline workbench improvements.
- **Q2 — Local-first model-training lab:** Seeded pure-Python reference trainer scaling to single-GPU PyTorch/MLX models, paired architecture and optimizer ablation harnesses (attention/state-space mechanisms, norms, optimizers, schedules), and anti-gaming training evaluator falsifiers.
- **Q3 — Multi-backend inference & serving foundry:** `BackendAdapter` protocol decoupling `runner` from `llama_adapter.py`, optional PyTorch/MLX/vLLM adapters, quantization/speculation studies, and sensor-measured energy accounting.
- **Q4 — Autonomous falsification & community discoveries:** Expanding the source-backed catalog to 50+ techniques, automated ablation/falsifier generation, and independent external reproductions of frozen studies.

## Reporting Runtime Problems & Security

- For runtime issues, include the exact CLI hash/commit, recipe, environment, command, expected behavior, and observed error. See [docs/COMPATIBILITY-AND-TROUBLESHOOTING.md](docs/COMPATIBILITY-AND-TROUBLESHOOTING.md).
- Do not post sensitive vulnerabilities, personal data, or credentials publicly; contact the maintainer through a private channel.

## License

Contributions of original material must be compatible with **AGPL-3.0-only** ([LICENSE](LICENSE)). Preserve third-party licenses and notices in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), and cite papers precisely without copying copyrighted text or datasets without rights.
