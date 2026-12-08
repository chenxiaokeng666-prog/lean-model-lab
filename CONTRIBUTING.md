# Contributing to Lean Model Lab

Thank you for contributing to **Lean Model Lab**! This project exists to test LLM efficiency and quality ideas rigorously—without hype, hidden costs, or benchmark gaming—on modest hardware (CPU or a single GPU).

## Where to Start

1. Read [README.md](README.md), [ROADMAP.md](ROADMAP.md), [AGENTS.md](AGENTS.md), and [PROGRESS.md](PROGRESS.md).
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) and [EXPERIMENTS.md](EXPERIMENTS.md) if your change touches contracts, evaluators, runners, or training loops.
3. Choose a bounded task:
   - **Tanduna:** Pick a quest or join discussion on the [Tanduna project](https://tanduna.com/projects/lean-model-lab).
   - **GitHub:** Pick an open issue labeled `quest` or `good first issue` (mirrored from `tanduna/quests.json`), or browse the [canonical task ledger](TASKS.md).

## Workflow & Pull Requests

- **One bounded task per branch and PR.** Keep PRs focused, auditable, and easy to review.
- **Test first.** Add a test that fails before your change and passes after. Core code must remain Python 3.12+ standard-library-only; optional dependencies (such as PyTorch for future adapters) must stay cleanly gated so `unittest` passes without them.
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
- **No gaming:** No speedup from dropping requests, shortening outputs, altering tokenizers, skipping quality evaluation, or hiding compile/startup/evaluation/retry costs.
- **Keep negative results visible:** Record failed, OOM, cancelled, and inconclusive attempts. Test fixtures, synthetic previews, and profiler projections are never reported as measured model performance.
- **No unauthorized spend or data:** No private prompts, unauthorized model weights, arbitrary untrusted code execution, or unapproved cloud/GPU spend.
- **Fresh output paths:** Preserve frozen study directories; use a fresh output directory for any corrective run.

## High-Value Contribution Areas

- **Frictionless external reproduction:** Independent reruns of frozen studies with all failures and full costs retained, plus environment/CLI usability improvements.
- **Local-first small-model training lab:** Seeded toy/small-LM trainers, optimizer and architecture ablation harnesses, and anti-gaming training evaluator falsifiers.
- **Pluggable backends:** Clean `BackendAdapter` abstractions and optional local adapters (PyTorch CPU/single-GPU, MLX, etc.) that keep the core stdlib-only.
- **Measurement overhead & accessibility:** Controlled measurements of workspace resource-monitor overhead (`src/lean_model_lab/resources.py`) and accessible offline workbench improvements (`keyboard`, `200% zoom`, `375px` reflow).

## Reporting Runtime Problems & Security

- For runtime issues, include the exact CLI hash/commit, recipe, environment, command, expected behavior, and observed error. See [docs/COMPATIBILITY-AND-TROUBLESHOOTING.md](docs/COMPATIBILITY-AND-TROUBLESHOOTING.md).
- Do not post sensitive vulnerabilities, personal data, or credentials publicly; contact the maintainer through a private channel.

## License

Contributions of original material must be compatible with **AGPL-3.0-only** ([LICENSE](LICENSE)). Preserve third-party licenses and notices in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), and cite papers precisely without copying copyrighted text or datasets without rights.
