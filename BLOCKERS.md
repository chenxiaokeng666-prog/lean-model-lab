# Blockers

Items requiring an explicit decision or action from the project owner (Lucas Santana). Newest first.

## 2026-12-08 — Native Tanduna publication (`tanduna.com`) requires tool access and owner authorization
Task/PR: [Tracking issue #1](https://github.com/thepianistdirector/lean-model-lab/issues/1)   Branch: `main`
Blocked on: Two separate prerequisites before publishing roadmap and quests natively on `https://tanduna.com/projects/lean-model-lab`:
1. **Tool access:** `tanduna.*` MCP tools are not yet available in this session.
2. **Owner authorization:** Explicit approval from Lucas Santana for the exact public Tanduna project/roadmap/quests payload to publish (M5 public publication gate).
Options: (a) Keep quests in-repo (`tanduna/quests.json`) and on GitHub (`quest` issues #4–#16) now, then present the exact payload for owner authorization once `tanduna.*` MCP access is enabled / (b) Manually publish quests on `tanduna.com` directly.   Recommendation: (a) — keeps contributors unblocked via GitHub while preserving the owner publication gate.
Evidence: `tool_search` on 2026-12-08 returned no `tanduna.*` tools; `plan/tasks.json` and `STATUS.md` record native Tanduna publication as a separate owner-gated step.

## 2026-12-08 — Public v1.0 release publication and external-reproduction sign-off
Task/PR: [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md)   Branch: `main` (`v1.0.0-rc.1`)
Blocked on: Owner authorization to publish a public GitHub Release / downloadable artifact bundle and external human reproduction sign-off (global rule: public claims and releases require explicit owner approval).
Options: (a) Complete M1–M2 (contributor onboarding + frictionless quickstart smoke + `doctor` CLI) first, then present an exact v1.0 release packet for owner approval / (b) Publish `v1.0.0-rc.1` as a public prerelease immediately.   Recommendation: (a) — aligns directly with the 2026-12-08 v1.0 proof bar (`owner: 2026-12-08-lean-model-lab-lean-model-lab-v1-proof-49c437`).
Evidence: [STATUS.md](STATUS.md) and [docs/release/PUBLICATION-PACKET.md](docs/release/PUBLICATION-PACKET.md) list public download and external reproduction as open gates.
