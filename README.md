<div align="center">

<img src="assets/hero-banner.svg" alt="Ultimate-AI-Agent-Skills — multi-capability AI agent skill library for Claude Code, Codex, Cursor, Antigravity, Gemini CLI, and Copilot" width="100%" />

<img src="assets/typing-banner.svg" alt="7 specialist roles, 30 extracted repos, one safety guard" width="100%" />

<br />

[![Version](https://img.shields.io/badge/version-1.1.0-0D9488?style=for-the-badge&labelColor=070D19)](CHANGELOG.md)
[![Agents](https://img.shields.io/badge/roles-7-0284C7?style=for-the-badge&labelColor=070D19)](agents/)
[![Extracted Repos](https://img.shields.io/badge/extracted%20repos-44-6366F1?style=for-the-badge&labelColor=070D19)](EXTRACTED_REPOS_INDEX.md)
[![Files](https://img.shields.io/badge/real%20files-7%2C351-38BDF8?style=for-the-badge&labelColor=070D19)](EXTRACTED_MANIFEST.json)
[![CI](https://img.shields.io/badge/CI-validated-10B981?style=for-the-badge&labelColor=070D19)](.github/workflows/validate.yml)
[![License](https://img.shields.io/badge/docs%20license-MIT-F59E0B?style=for-the-badge&labelColor=070D19)](LICENSE)

<br />

<img src="assets/section-divider.svg" alt="" width="100%" />

</div>

<br />

<table>
<tr>
<td width="255" align="center" valign="middle">

<img src="assets/team-card.svg" alt="PatchCoder Team — Prime Alpha, Mohit, and Spandan" width="225" />

**Prime Alpha · Mohit · Spandan**  
<sub>Creators &amp; maintainers</sub>

[![GitHub](https://img.shields.io/badge/@ekampreetsingh--dev-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/ekampreetsingh-dev/patchcodertrainingskills)

</td>
<td valign="middle">

### A multi-capability skill library for AI coding agents &amp; IDEs

Seven specialist roles. Seven live-verified playbooks covering **21 primary GitHub repositories** plus **44 extracted upstream entries (`7,351` real files, `121.80 MB`) across 8 folders** — including Mohit Vaishnav's curated list, commercial-safe open TTS (`kokoro`, `chatterbox`), official `stripe/ai` MCP, `remotion-dev/skills`, `vercel-labs/agent-skills`, `addyosmani/agent-skills`, Playwright MCP/CLI, Promptfoo, and Inspect AI. Seven rule files. Keyword triggers. Three pure-Python hooks including a write-time safety guard.

The point is not to list links. **The point is to make an AI agent plan first, execute safely, verify every output, and refuse to ship slop or unsafe code.**

**[Read the manual →](USE.md)** &nbsp;·&nbsp; **[Read the law →](SKILL-LAW.md)** &nbsp;·&nbsp; **[Download Research Report (.docx) →](Ultimate_AI_Agent_Skills_Research_Report.docx)**

</td>
</tr>
</table>

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## Contents

| Understand | Use | Build &amp; Govern |
| :--- | :--- | :--- |
| [The 30-second version](#the-30-second-version)<br>[The problem this solves](#the-problem-this-solves)<br>[Seven skill categories](#seven-skill-categories)<br>[The ten non-negotiables](#the-ten-non-negotiables) | [Install &amp; quick start](#install--quick-start)<br>[Works with](#works-with)<br>[The 7 commands](#the-7-commands)<br>[Extracted repositories](#extracted-repositories) | [Progressive disclosure](#progressive-disclosure)<br>[What is inside](#what-is-inside)<br>[The hooks &amp; safety guard](#the-hooks--safety-guard)<br>[The precedence order](#the-precedence-order) |

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## The 30-second version

Three questions, answered before any irreversible action runs.

1. **Which domain matches this prompt?** One (or at most two) of the 7 capabilities matched via [`rules/keyword-triggers.md`](rules/keyword-triggers.md) and [`references/keyword-triggers.json`](references/keyword-triggers.json).
2. **Which role owns the decision?** One of 7 specialist roles in [`agents/`](agents/) — from `ui-ux-architect` (plan-first!) to `payment-security-engineer` (HMAC, idempotency, human confirmation).
3. **Did it pass the gate?** Objective QA checklists in [`evaluation/`](evaluation/) + write-time guard in [`hooks/safety-guard.py`](hooks/safety-guard.py) that exits `2` on live secrets, `transition: all`, and naked `outline: none`.

```text
# Claude Code plugin install
/plugin marketplace add ekampreetsingh-dev/patchcodertrainingskills
/plugin install ultimate-ai-agent-skills@patchcoder-skills
```

Not on Claude Code? **[Read `AGENTS.md` or `USE.md`.](#works-with)**

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## The problem this solves

Given generic prompts and zero guardrails, AI agents jump straight into coding bland UI templates, hallucinate deprecated APIs (`coqui-ai/TTS`, `@studio-freight/lenis`, `framer-motion` imports), skip webhook signature verification, burn tokens dumping whole repos into context, and miss non-commercial weight licenses (`CC-BY-NC-4.0`, `CPML`).

| Layer | Mechanism | When It Acts |
| :--- | :--- | :--- |
| **Constitution &amp; Rules** | `AGENTS.md`, `SKILL-LAW.md`, `rules/*.md` | Before any plan or code exists |
| **Triggers** | `rules/keyword-triggers.md` + `hooks/keyword-trigger.py` (`UserPromptSubmit`) | The moment the user prompt lands |
| **Playbooks &amp; Skills** | `skills/01–07.md` + `plugin/skills/*/SKILL.md` + `01–07/` extracted files | Loaded on demand during execution |
| **Guard** | `hooks/safety-guard.py` (`PreToolUse`, exit `2`) | At the moment a file write/edit occurs |
| **QA Gates** | `evaluation/*.md` + `.github/workflows/validate.yml` | Before reporting "done" or merging |

| | Without this library | With Ultimate-AI-Agent-Skills |
| :--- | :--- | :--- |
| **Web app request** | Immediately dumps generic Tailwind cards | **11-step UI/UX plan, tokens &amp; wireframe approved first** |
| **Animations** | `transition: all .3s`, layout thrashing | Compositor-only GSAP / `motion/react` / Lenis + reduced motion |
| **PowerPoint decks** | Bullet walls, corrupted XML, `Aptos` drift | Story-driven `python-pptx` / `PptxGenJS` / Slidev + `validate.py` + visual QA |
| **Payments** | Client-trusted totals, unverified webhooks | Server-side minor units, raw-body HMAC, idempotency, human confirm |
| **Auto-dubbing** | Stale `coqui-ai/TTS`, hidden NC license risk | Active `idiap/coqui-ai-TTS`, 12 user-controlled steps, voice consent &amp; NC alerts |
| **Context cost** | Whole repos pasted into prompt | Progressive disclosure — 1–2 active playbooks only |

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## Seven skill categories

| # | Capability | Role | Playbook | Extracted Folder | Curated Repos | QA Gate |
| :-: | --- | --- | --- | --- | --- | --- |
| **01** | **AI Image Gen** | [`image-director`](agents/image-director.md) | [01-image-generation.md](skills/01-image-generation.md) | [`01-high-quality-image-generation/`](01-high-quality-image-generation/) | [ComfyUI](https://github.com/Comfy-Org/ComfyUI) · [diffusers](https://github.com/huggingface/diffusers) · [comfy-agent-tools](https://github.com/quinteroac/comfy-agent-tools) + Mohit's 3 | [Checklist](evaluation/image-quality-checklist.md) |
| **02** | **UI/UX Plan-First** | [`ui-ux-architect`](agents/ui-ux-architect.md) | [02-ui-ux-planning.md](skills/02-ui-ux-planning.md) | [`02-ui-ux-plan-before-implementing/`](02-ui-ux-plan-before-implementing/) | [interface-compass](https://github.com/thanhaq/interface-compass-skills) · [design-skill](https://github.com/scanadi/design-skill) · [anthropics/skills](https://github.com/anthropics/skills) + Mohit's 3 | [Checklist](evaluation/ui-ux-quality-checklist.md) |
| **03** | **Web Animations** | [`motion-engineer`](agents/motion-engineer.md) | [03-web-animations.md](skills/03-web-animations.md) | [`03-web-animations/`](03-web-animations/) | [gsap-skills](https://github.com/greensock/gsap-skills) · [motion](https://github.com/motiondivision/motion) · [lenis](https://github.com/darkroomengineering/lenis) + Mohit's 2 | [Checklist](evaluation/animation-quality-checklist.md) |
| **04** | **Python PPT** | [`python-deck-engineer`](agents/python-deck-engineer.md) | [04-python-ppt-generation.md](skills/04-python-ppt-generation.md) | [`04-python-ppt-gen/`](04-python-ppt-gen/) | [python-pptx](https://github.com/scanny/python-pptx) · [anthropics/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [nbconvert](https://github.com/jupyter/nbconvert) | [Checklist](evaluation/presentation-quality-checklist.md) |
| **05** | **Advanced PPT** | [`presentation-director`](agents/presentation-director.md) | [05-advanced-presentation-generation.md](skills/05-advanced-presentation-generation.md) | [`05-ppt-generation/`](05-ppt-generation/) | [PptxGenJS](https://github.com/gitbrent/PptxGenJS) · [anthropics/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [slidev](https://github.com/slidevjs/slidev) | [Checklist](evaluation/presentation-quality-checklist.md) |
| **06** | **Payment Gateways** | [`payment-security-engineer`](agents/payment-security-engineer.md) | [06-payment-gateway-integration.md](skills/06-payment-gateway-integration.md) | [`06-payment-gateway/`](06-payment-gateway/) | [razorpay-python](https://github.com/razorpay/razorpay-python) · [razorpay-mcp](https://github.com/razorpay/razorpay-mcp-server) · [stripe-python](https://github.com/stripe/stripe-python) | [Checklist](evaluation/payment-security-checklist.md) |
| **07** | **Subtitles &amp; Dub** | [`media-dubbing-engineer`](agents/media-dubbing-engineer.md) | [07-subtitles-and-auto-dubbing.md](skills/07-subtitles-and-auto-dubbing.md) | [`07-subtitles-autodubbing-user-choice/`](07-subtitles-autodubbing-user-choice/) | [whisperX](https://github.com/m-bain/whisperX) · [seamless](https://github.com/facebookresearch/seamless_communication) · [coqui-ai/TTS](https://github.com/coqui-ai/TTS) *(fork: [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS))* | [Checklist](evaluation/dubbing-quality-checklist.md) |

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## Progressive disclosure

<p align="center">
  <img src="assets/architecture-flow.svg" alt="Progressive Disclosure Agent Architecture Pipeline" width="100%" />
</p>

## The ten non-negotiables

Full contract in **[`SKILL-LAW.md`](SKILL-LAW.md)**.

1. **Plan UI/UX before coding.** Complete discovery, IA, flows, tokens &amp; wireframes — obtain approval before Step 11 code.
2. **Load only what the prompt needs.** Never dump all 3,908 extracted files into context at once.
3. **Never fabricate APIs or flags.** Verify against `SOURCE_MANIFEST.json` or live upstream docs.
4. **Zero hardcoded live secrets.** Blocked at write time by `hooks/safety-guard.py`.
5. **Raw-body webhook HMAC &amp; idempotency.** Server-side minor-unit pricing; zero raw card storage.
6. **Human approval on irreversible actions.** Money moves, live keys, multi-GB downloads, paid APIs, custom nodes, template overwrites.
7. **60fps compositor-only motion &amp; reduced motion.** Zero `transition: all`; zero naked `outline: none`.
8. **Separate code vs. model weight licenses.** Flag `CC-BY-NC-4.0` (`seamless`), `CPML` (`XTTS`), `GPL-3.0` (`ComfyUI`). Use active fork **`idiap/coqui-ai-TTS`**.
9. **Explicit voice consent.** Never clone or synthesize a real person's voice without verifiable consent.
10. **No "done" without verification.** Pass the matching checklist in `evaluation/` before finishing.

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## What is inside

```text
AGENTS.md                       the constitution — every role, rule, skill & hook inherits it
SKILL-LAW.md                    the 10 non-negotiables, precedence order & domain matrix
CLAUDE.md                       concise Claude Code bridge
USE.md                          full setup & usage manual across all IDEs/harnesses
VERSION / CHANGELOG.md          release tracking (1.0.0)

.claude-plugin/                 plugin.json + marketplace.json (Claude Code discovery)
.github/workflows/validate.yml  CI validating JSON, paths, hooks, SVGs & 7-skill invariant

agents/                         7 single-lane specialist roles
  image-director.md             ui-ux-architect.md           motion-engineer.md
  python-deck-engineer.md       presentation-director.md     payment-security-engineer.md
  media-dubbing-engineer.md

commands/                       7 slash-style workflow commands
  /generate-image               /plan-ui                     /animate-ui
  /build-py-deck                /build-pro-deck              /integrate-payments
  /dub-video

hooks/                          3 pure-Python hooks (zero external dependencies)
  hooks.json                    SessionStart + UserPromptSubmit + PreToolUse wiring
  session-brief.py              prints roster, routes & hard gates at start
  keyword-trigger.py            injects matching playbook/extracted/checklist paths
  safety-guard.py               blocks live secrets, transition: all & naked outline: none (exit 2)

rules/                          7 always-loaded rule files
references/                     keyword-triggers.json (canonical machine router)
plugin/skills/*/SKILL.md        7 agentskills.io YAML-frontmatter entry points
skills/                         EXACTLY 7 primary category playbooks (01..07)
docs/                           architecture, agent integration, roadmap, security & licensing
evaluation/                     6 objective quality & security checklists
examples/                       runnable/template examples across all 6 domains
assets/                         15 GitHub-native animated SVGs (prefers-reduced-motion safe)

01-high-quality-image-generation/      6 extracted repos (542 files)
02-ui-ux-plan-before-implementing/     8 extracted repos (2,620 files — incl. vercel & addyosmani)
03-web-animations/                     6 extracted repos (642 files — incl. remotion-skills)
04-python-ppt-gen/                     3 extracted repos (386 files)
05-ppt-generation/                     4 extracted repos (163 files — incl. marp-cli)
06-payment-gateway/                    4 extracted repos (835 files — incl. stripe/ai MCP)
07-subtitles-autodubbing-user-choice/  6 extracted repos (239 files — incl. kokoro & chatterbox)
08-agent-core-skills-mcp-and-evals/    7 extracted repos (1,924 files — specs, CLI, Playwright, evals)
EXTRACTED_REPOS_INDEX.md               human index of all 44 extracted entries
EXTRACTED_MANIFEST.json                machine-readable catalog for agent training
docs/agent-core-evals-and-commercial-tts.md   Wave 2 deep-dive & commercial TTS guide
Ultimate_AI_Agent_Skills_Research_Report.docx   executive research report
```

<div align="center">
<img src="assets/section-divider.svg" alt="" width="100%" />
</div>

## The 7 commands

| Command | Role | Purpose |
| :--- | :--- | :--- |
| [`/generate-image`](commands/generate-image.md) | `image-director` | Brief → model/license gate → draft → QA → upscale |
| [`/plan-ui`](commands/plan-ui.md) | `ui-ux-architect` | Mandatory 11-step UI/UX planning &amp; approval gate |
| [`/animate-ui`](commands/animate-ui.md) | `motion-engineer` | 60fps GSAP / Motion / Lenis + reduced-motion audit |
| [`/build-py-deck`](commands/build-py-deck.md) | `python-deck-engineer` | `python-pptx` / OOXML / `nbconvert` + `validate.py` |
| [`/build-pro-deck`](commands/build-pro-deck.md) | `presentation-director` | `PptxGenJS` / Slidev + `apply_theme.js` + visual QA |
| [`/integrate-payments`](commands/integrate-payments.md) | `payment-security-engineer` | Razorpay/Stripe + raw-body HMAC + idempotency + tests |
| [`/dub-video`](commands/dub-video.md) | `media-dubbing-engineer` | 12-step user-controlled dubbing + consent + NC check |

## The hooks &amp; safety guard

Details &amp; self-tests in [`hooks/README.md`](hooks/README.md).

```bash
# Test automatic keyword routing locally:
echo '{"prompt":"add razorpay webhook in fastapi"}' | python hooks/keyword-trigger.py

# Print session startup brief:
python hooks/session-brief.py
```

## Install &amp; quick start

```bash
git clone https://github.com/ekampreetsingh-dev/patchcodertrainingskills.git
cd patchcodertrainingskills
claude --plugin-dir "$PWD"
```

## Works with

| Harness / IDE | How It Loads This Library |
| :--- | :--- |
| **Claude Code** | `.claude-plugin/` + `CLAUDE.md` + `hooks/hooks.json` + `plugin/skills/*/SKILL.md` |
| **OpenAI Codex** | Reads `AGENTS.md` automatically at repository root |
| **Cursor / Windsurf / Copilot** | Reference `AGENTS.md` &amp; `rules/keyword-triggers.md` in IDE rules |
| **Google Antigravity / Gemini CLI** | Open workspace directly or install `plugin/skills/*` into skills dir |
| **Custom Agents / RAG / MCP** | Route via `references/keyword-triggers.json` + `EXTRACTED_MANIFEST.json` |

Full step-by-step instructions: **[`USE.md`](USE.md)**.

## Extracted repositories

All **44 extracted entries (`7,351` files, `121.80 MB`)** across **8 folders** are indexed with exact commit SHAs, extraction modes, file counts, and commercial-use flags in **[`EXTRACTED_REPOS_INDEX.md`](EXTRACTED_REPOS_INDEX.md)**, **[`docs/agent-core-evals-and-commercial-tts.md`](docs/agent-core-evals-and-commercial-tts.md)**, and **[`EXTRACTED_MANIFEST.json`](EXTRACTED_MANIFEST.json)**. Every folder keeps its upstream `LICENSE` file and a local `SOURCE_MANIFEST.json`.

## The precedence order

```text
Safety & legal  >  AGENTS.md & SKILL-LAW.md  >  rules/*.md  >  evaluation/*.md
                >  skills/01–07.md  >  plugin/skills · agents · commands  >  extracted 01–07/
```

---

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills — PatchCoder Training Skills" width="100%" />
</p>
