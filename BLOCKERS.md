# Blockers

Items requiring an explicit decision or action from the project owner (Lucas Santana). Newest first.

## 2026-12-08 — Link the GitHub repository to the Tanduna project
Task/PR: [Tracking issue #1](https://github.com/thepianistdirector/lean-model-lab/issues/1)   Branch: `main`
Blocked on: The Tanduna project `lean-model-lab` now carries the full roadmap story (vision, north star, M1–M5, open quests, contribution rules, boundaries) and the ten `OPEN` quests as `READY` tasks (2026-12-08 ~15:30Z). `tanduna.repositories.candidates` returns "No repository choice is available. Open /app/projects/new to authorize GitHub and choose a repository", so the tasks carry `repositoryId: null` and their repository requirements (connection, base branch) cannot be set from an agent session.
Options: (a) Lucas authorizes GitHub for `thepianistdirector/lean-model-lab` in Tanduna's web flow; the director then sets each task's repository and requirements / (b) Leave tasks repository-less; contributors follow the GitHub link in each task body.   Recommendation: (a) — it lets Tanduna bind claims and PRs to the repository.
Evidence: Tanduna task ids for Q-002–Q-005 and Q-007–Q-012 were returned by `tanduna.tasks.create`; `tanduna/quests.json` remains the canonical catalog (validated in CI).

## 2026-12-08 — Public v1.0 release publication and external-reproduction sign-off
Task/PR: [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md)   Branch: `main` (`v1.0.0-rc.1`)
Blocked on: Owner authorization to publish a public GitHub Release / downloadable artifact bundle and external human reproduction sign-off (global rule: public claims and releases require explicit owner approval).
Options: (a) Complete M1–M2 (contributor onboarding + frictionless quickstart smoke + `doctor` CLI) first, then present an exact v1.0 release packet for owner approval / (b) Publish `v1.0.0-rc.1` as a public prerelease immediately.   Recommendation: (a) — aligns directly with the 2026-12-08 v1.0 proof bar (`owner: 2026-12-08-lean-model-lab-lean-model-lab-v1-proof-49c437`).
Evidence: [STATUS.md](STATUS.md) and [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md) list public download and external reproduction as open gates.
