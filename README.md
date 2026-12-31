<div align="center">

<img src="assets/hero-banner.svg" alt="Ultimate-AI-Agent-Skills — Animated Hero Banner" width="100%"/>

<br/>

[![Skill Categories](https://img.shields.io/badge/Skill%20Categories-7-0D9488?style=for-the-badge)](skills/)
[![Verified Repos](https://img.shields.io/badge/Verified%20Repos-21%2B8-0284C7?style=for-the-badge)](RESEARCH_METHODOLOGY.md)
[![Extracted Files](https://img.shields.io/badge/Extracted%20Files-3%2C908-6366F1?style=for-the-badge)](EXTRACTED_REPOS_INDEX.md)
[![License: MIT](https://img.shields.io/badge/Docs%20License-MIT-10B981?style=for-the-badge)](LICENSE)
[![Verified Date](https://img.shields.io/badge/API%20Verified-2026--12--30-334155?style=for-the-badge)](RESEARCH_METHODOLOGY.md)

<p>
  <b><a href="USE.md">🚀 Plug Into Any AI / IDE</a></b> •
  <b><a href="AGENTS.md">📜 AGENTS.md</a></b> •
  <b><a href="#-seven-skill-categories">Explore Skills</a></b> •
  <b><a href="EXTRACTED_REPOS_INDEX.md">Extracted Repos (3,908 files)</a></b> •
  <b><a href="rules/keyword-triggers.md">⚡ Triggers</a></b> •
  <b><a href="Ultimate_AI_Agent_Skills_Research_Report.docx">Report (.docx)</a></b>
</p>

</div>

<img src="assets/section-divider.svg" alt="" width="100%"/>

> **Mission:** `Ultimate-AI-Agent-Skills` (built in `patchcodertrainingskills` by **Prime Alpha, Mohit, and Spandan**) is a production-minded knowledge and skill foundation for training, equipping, and governing multi-capability AI agents—combining **progressive-disclosure Markdown playbooks**, **3,908 extracted upstream skill/source files** (PR #1 merged into `main`), **mandatory human-approval gates**, **worked examples**, and **objective QA checklists**.

---

## 🎯 Seven Skill Categories

| # | Capability | Playbook | Extracted Folder (Live Files) | Curated Repositories | QA Gate |
| :-: | --- | --- | --- | --- | --- |
| **01** | **AI Image Generation** | [01-image-generation.md](skills/01-image-generation.md) | [`01-high-quality-image-generation/`](01-high-quality-image-generation/) | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) · [diffusers](https://github.com/huggingface/diffusers) · [comfy-agent-tools](https://github.com/quinteroac/comfy-agent-tools) + Mohit's list | [Checklist](evaluation/image-quality-checklist.md) |
| **02** | **UI/UX Planning First** | [02-ui-ux-planning.md](skills/02-ui-ux-planning.md) | [`02-ui-ux-plan-before-implementing/`](02-ui-ux-plan-before-implementing/) | [interface-compass](https://github.com/thanhaq/interface-compass-skills) · [design-skill](https://github.com/scanadi/design-skill) · [anthropics/skills](https://github.com/anthropics/skills) + Mohit's list | [Checklist](evaluation/ui-ux-quality-checklist.md) |
| **03** | **Web Animations** | [03-web-animations.md](skills/03-web-animations.md) | [`03-web-animations/`](03-web-animations/) | [gsap-skills](https://github.com/greensock/gsap-skills) · [motion](https://github.com/motiondivision/motion) · [lenis](https://github.com/darkroomengineering/lenis) + Mohit's list | [Checklist](evaluation/animation-quality-checklist.md) |
| **04** | **Python PowerPoint** | [04-python-ppt-generation.md](skills/04-python-ppt-generation.md) | [`04-python-ppt-gen/`](04-python-ppt-gen/) | [python-pptx](https://github.com/scanny/python-pptx) · [anthropics/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [nbconvert](https://github.com/jupyter/nbconvert) | [Checklist](evaluation/presentation-quality-checklist.md) |
| **05** | **Advanced Presentations** | [05-advanced-presentation-generation.md](skills/05-advanced-presentation-generation.md) | [`05-ppt-generation/`](05-ppt-generation/) | [PptxGenJS](https://github.com/gitbrent/PptxGenJS) · [anthropics/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [slidev](https://github.com/slidevjs/slidev) | [Checklist](evaluation/presentation-quality-checklist.md) |
| **06** | **Payment Gateways** | [06-payment-gateway-integration.md](skills/06-payment-gateway-integration.md) | [`06-payment-gateway/`](06-payment-gateway/) | [razorpay-python](https://github.com/razorpay/razorpay-python) · [razorpay-mcp](https://github.com/razorpay/razorpay-mcp-server) · [stripe-python](https://github.com/stripe/stripe-python) | [Checklist](evaluation/payment-security-checklist.md) |
| **07** | **Subtitles & Auto-Dubbing** | [07-subtitles-and-auto-dubbing.md](skills/07-subtitles-and-auto-dubbing.md) | [`07-subtitles-autodubbing-user-choice/`](07-subtitles-autodubbing-user-choice/) | [whisperX](https://github.com/m-bain/whisperX) · [seamless](https://github.com/facebookresearch/seamless_communication) · [coqui-ai/TTS](https://github.com/coqui-ai/TTS) *(fork: [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS))* | [Checklist](evaluation/dubbing-quality-checklist.md) |

> **Verification Transparency:** Every playbook documents **3 live-verified entries (21 total)**. Following PR #1, **`main` now also hosts 30 extracted entries (`3,908` files, `77.69 MB`)** including 8 additional unique repos curated by Mohit Vaishnav and the actively maintained **`idiap/coqui-ai-TTS`** fork (`coqui-tts`). Each extracted folder carries its own `SOURCE_MANIFEST.json` and preserved upstream `LICENSE`. See [EXTRACTED_REPOS_INDEX.md](EXTRACTED_REPOS_INDEX.md) and [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md).

<img src="assets/section-divider.svg" alt="" width="100%"/>

## ⚡ Progressive Disclosure Architecture

<p align="center">
  <img src="assets/architecture-flow.svg" alt="Progressive Disclosure Agent Architecture Pipeline" width="100%"/>
</p>

Never dump entire repositories into an LLM's system prompt. Instead, route intent through compact trigger metadata, load **only the 1–2 active playbooks** (or targeted files inside `01..07`), enforce mandatory human-approval gates, and validate every output against `evaluation/*.md`.

<details>
<summary><b>Click to expand drop-in System Prompt Snippet</b></summary>

```text
You have access to the Ultimate-AI-Agent-Skills library under skills/ and
the extracted upstream skill files under 01-* through 07-*.
Before executing tasks in image generation, UI/UX design, web animations,
PowerPoint/Slidev generation, payments, or subtitles/dubbing:
1. Load ONLY the matching skills/0X-*.md playbook.
2. Enforce every mandatory workflow and human-approval gate
   (plan UI/UX before coding, confirm money-moving payment actions,
   obtain explicit voice consent, check model weight licenses).
3. Verify your final output against the matching evaluation/*.md checklist.
```

</details>

<img src="assets/section-divider.svg" alt="" width="100%"/>

## ✨ Key Capabilities & Mandatory Guardrails

| Pillar | What It Enforces |
| --- | --- |
| **Live-Verified Research** | Every URL, branch, star count, license, folder layout, and install snippet verified via GitHub API on **2026-12-30** — zero fabricated methods. |
| **Planning-First UI/UX** | Hard **11-step pre-implementation gate** — discovery, personas, IA, flows, tokens, wireframes, and hi-fi concepts *approved before coding*. |
| **60fps Accessible Motion** | Compositor-only transforms, React cleanup (`useGSAP`), Lenis/ScrollTrigger single-ticker sync, and mandatory `prefers-reduced-motion`. |
| **Payment Safety** | Server-side integer minor-unit pricing, raw-body HMAC webhook checks, idempotency keys, zero raw card storage, and **human approval on money-moving actions**. |
| **User-Controlled Dubbing** | **12-step pipeline** with subtitle editing, target-language choice, voice selection, explicit consent attestation, and NC weight alerts. |
| **License Separation** | Clearly separates software code licenses (`MIT`, `Apache-2.0`, `BSD`, `MPL-2.0`, `GPL-3.0`) from **model weight licenses** (`CC-BY-NC-4.0`, `CPML`). |

<details>
<summary><b>Click to expand Full Repository Structure</b></summary>

```text
patchcodertrainingskills/ (main)
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── RESEARCH_METHODOLOGY.md
├── EXTRACTED_REPOS_INDEX.md
├── EXTRACTED_MANIFEST.json
├── Ultimate_AI_Agent_Skills_Research_Report.docx
├── assets/                                  # 13 animated GitHub-native SVGs
├── skills/                                  # Exactly 7 category playbooks (01..07)
├── docs/                                    # Architecture, integration, roadmap, security & licensing
├── examples/                                # Practical reference templates across 6 domains
├── evaluation/                              # 6 objective quality & security checklists
├── 01-high-quality-image-generation/        # 6 extracted repos (542 files)
├── 02-ui-ux-plan-before-implementing/       # 6 extracted repos (1,874 files)
├── 03-web-animations/                       # 5 extracted repos (375 files)
├── 04-python-ppt-gen/                       # 3 extracted repos (386 files)
├── 05-ppt-generation/                       # 3 extracted repos (117 files)
├── 06-payment-gateway/                      # 3 extracted repos (465 files)
└── 07-subtitles-autodubbing-user-choice/    # 4 extracted repos (149 files)
```

</details>

<img src="assets/section-divider.svg" alt="" width="100%"/>

## 🔌 Plug Into Any AI Agent or IDE *(NingX-Style Discovery Format)*

Structured for zero-friction auto-discovery across **Claude Code, Codex, Cursor, Antigravity, Gemini CLI, Windsurf, Copilot, and custom RAG/MCP harnesses** — see full copy-paste setup in **[`USE.md`](USE.md)**.

| Entry Point | Purpose |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) | Master cross-harness constitution read automatically by coding agents & IDEs |
| [`.claude-plugin/`](.claude-plugin/plugin.json) | Claude Code plugin & marketplace manifests pointing to `plugin/skills/` |
| [`rules/keyword-triggers.md`](rules/keyword-triggers.md) | Human/agent-readable prompt keyword → skill routing map |
| [`references/keyword-triggers.json`](references/keyword-triggers.json) | Machine-readable JSON router for custom agents, hooks & RAG pipelines |
| [`agents/`](agents/) · [`commands/`](commands/) | 7 single-lane specialist role cards + 7 reusable slash-style workflow commands |
| [`plugin/skills/*/SKILL.md`](plugin/skills/) | 7 `agentskills.io` YAML-frontmatter wrappers linking directly to `skills/01–07.md` & `01–07/` extracted folders |

```text
# Claude Code quick install
/plugin marketplace add ekampreetsingh-dev/patchcodertrainingskills
/plugin install ultimate-ai-agent-skills@patchcoder-skills
```

<img src="assets/section-divider.svg" alt="" width="100%"/>

## 📚 Documentation, Manifests & Executive Report

| Resource | Description |
| --- | --- |
| [EXTRACTED_REPOS_INDEX.md](EXTRACTED_REPOS_INDEX.md) | Complete index of all 30 extracted entries, commit SHAs, file counts & commercial-use flags |
| [EXTRACTED_MANIFEST.json](EXTRACTED_MANIFEST.json) | Machine-readable root manifest for automated agent training pipelines |
| [docs/architecture.md](docs/architecture.md) | 4-layer progressive disclosure design, multi-skill chaining, and context budgets |
| [docs/agent-integration-guide.md](docs/agent-integration-guide.md) | Router schema, RAG chunking, Razorpay OAuth MCP setup, and policy guardrails |
| [docs/learning-roadmap.md](docs/learning-roadmap.md) | Structured 5-phase progression from foundations to multi-skill orchestration |
| [docs/security-and-licensing.md](docs/security-and-licensing.md) | Complete split-license matrix, payment security baseline, supply-chain & voice ethics |
| [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md) | Full 21-repo GitHub API verification snapshot + active fork & ecosystem notes |
| [examples/](examples/) | Reference code & templates across all 6 capability areas |
| [Ultimate_AI_Agent_Skills_Research_Report.docx](Ultimate_AI_Agent_Skills_Research_Report.docx) | Executive Word report covering all 21 repositories, recommendations, and roadmap |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Quality gates, link checks, and workflow for updating or replacing upstream repos |

---

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer Banner" width="100%"/>
</p>
