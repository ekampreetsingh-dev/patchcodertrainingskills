# Changelog

All notable changes to **Ultimate-AI-Agent-Skills** (`patchcodertrainingskills`) are documented in this file.

## [1.1.0] - 2026-12-31

### Added — Wave 2 Deep-Dive (14 Verified Repos · 3,443 Files · 44.11 MB)
- **New Folder `08-agent-core-skills-mcp-and-evals/`:** `agentskills/agentskills`, `vercel-labs/skills`, `openai/skills`, `microsoft/playwright-mcp`, `microsoft/playwright-cli`, `promptfoo/promptfoo` (sparse), `UKGovernmentBEIS/inspect_ai` (sparse).
- **Commercial-Safe TTS in `07-subtitles-autodubbing-user-choice/`:** `hexgrad/kokoro` (**`Apache-2.0`**) and `resemble-ai/chatterbox` (**`MIT`**) — closing the commercial gap left by `CC-BY-NC-4.0` Seamless & `CPML` XTTS weights!
- **Official Stripe AI/MCP in `06-payment-gateway/`:** `stripe/ai` (replaces deprecated `@stripe/agent-toolkit`, documents remote `https://mcp.stripe.com`).
- **Frontend, Video & Slides:** `vercel-labs/agent-skills` & `addyosmani/agent-skills` (`02-*`), `remotion-dev/skills` (`03-*`), `marp-team/marp-cli` (`05-*`).
- **New Guide:** [`docs/agent-core-evals-and-commercial-tts.md`](docs/agent-core-evals-and-commercial-tts.md).
- **Grand Total:** **8 folders · 44 extracted entries · 7,351 real files · 121.80 MB**.

## [1.0.0] - 2026-12-31

### Added — Agent & IDE Discovery Format (modeled on `NingX-EnggTeam`)
- **`AGENTS.md`** master cross-harness constitution (Codex, Cursor, Antigravity, Gemini CLI, OpenCode, Claude Code, Windsurf) and **`CLAUDE.md`** bridge.
- **`.claude-plugin/plugin.json`** and **`.claude-plugin/marketplace.json`** plugin manifests.
- **`USE.md`** step-by-step installation & first-run guide for every major AI coding harness.
- **`references/keyword-triggers.json`** machine-readable keyword → playbook → checklist → extracted-folder router.
- **`rules/`** (7 focused rule files including `keyword-triggers.md`, `human-approval-gates.md`, `payment-security.md`, `ui-ux-plan-first.md`, `motion-and-a11y.md`, `licensing-and-consent.md`).
- **`agents/`** (7 specialist role cards with clear ownership lanes).
- **`commands/`** (7 reusable slash-style workflow commands).
- **`plugin/skills/*/SKILL.md`** (7 `agentskills.io`-compliant YAML-frontmatter entry points linking to `skills/01–07.md` and `01-*`–`07-*` extracted folders, keeping `skills/` strictly at 7 primary `.md` files).

### Earlier Milestones
- Animated GitHub-native SVG visual system (`assets/`, 13 SVGs with `prefers-reduced-motion` safety) and upgraded navigation across `main`.
- Merged PR #1: 7 extracted category folders (`30` repo entries, `3,908` real files, `77.69 MB`) with per-repo `SOURCE_MANIFEST.json`, `EXTRACTED_MANIFEST.json`, and `EXTRACTED_REPOS_INDEX.md`.
- Initial release: 7 category skill playbooks, 4 architecture/governance docs, 6 QA checklists, 6 example directories, and `Ultimate_AI_Agent_Skills_Research_Report.docx`.
