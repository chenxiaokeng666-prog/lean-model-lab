# Blockers

Items requiring an explicit decision or action from the project owner (Lucas Santana). Newest first.

## 2026-12-08 — Native Tanduna publication (`tanduna.com`) awaiting live MCP access
Task/PR: [Tracking issue #1](https://github.com/thepianistdirector/lean-model-lab/issues/1)   Branch: `main`
Blocked on: `tanduna.*` MCP tools are not yet enabled in this session to publish the project roadmap and quests directly to `https://tanduna.com/projects/lean-model-lab`.
Options: (a) Keep quests in-repo (`tanduna/quests.json`) and as GitHub `quest` issues until root enables `tanduna.*` MCP tools, then publish automatically / (b) Manually paste quests on tanduna.com.   Recommendation: (a) — zero wasted effort; ready to sync as soon as MCP tools arrive.
Evidence: `tool_search` on 2026-12-08 returned no `tanduna.*` tools; local export and GitHub issues serve as canonical staging until then.

## 2026-12-08 — Public v1.0 release publication and external-reproduction sign-off
Task/PR: [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md)   Branch: `main` (`v1.0.0-rc.1`)
Blocked on: Owner authorization to publish a public GitHub Release / downloadable artifact bundle and external human reproduction sign-off (global rule: public claims and releases require explicit owner approval).
Options: (a) Complete M1–M2 (contributor onboarding + frictionless quickstart smoke + `doctor` CLI) first, then present an exact v1.0 release packet for owner approval / (b) Publish `v1.0.0-rc.1` as a public prerelease immediately.   Recommendation: (a) — aligns directly with the 2026-12-08 v1.0 proof bar (`owner: 2026-12-08-lean-model-lab-lean-model-lab-v1-proof-49c437`).
Evidence: [STATUS.md](STATUS.md) and [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md) list public download and external reproduction as open gates.
