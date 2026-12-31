# Ultimate-AI-Agent-Skills — Agent Constitution (`AGENTS.md`)

**Multi-Capability AI Agent Skill Library** (`patchcodertrainingskills`)  
**Authors:** Prime Alpha, Mohit, and Spandan  
**Reference Format:** Modeled on [NingX-EnggTeam](https://github.com/codeandearnyt/NingX-EnggTeam) for fast, zero-bloat AI agent and IDE recognition.

This file is the **entry-point contract**. Every agent, IDE harness, rule, role, command, and skill in this repository inherits from it. When a lower-level guide disagrees with a safety or approval rule here, **this file wins**.

---

## 1. The One Rule

**Plan before executing, enforce human-approval gates on irreversible or regulated actions, verify every deliverable against its QA checklist, and never fabricate APIs or license permissions.**

---

## 2. Progressive Disclosure (How to Read This Repo)

**Never load the entire repository or all 3,908 extracted files into context at once.**

1. **Detect intent** using [`rules/keyword-triggers.md`](rules/keyword-triggers.md) or [`references/keyword-triggers.json`](references/keyword-triggers.json).
2. **Load only 1–2 matching playbooks** from `skills/01-*.md` – `skills/07-*.md` (or their compact `plugin/skills/*/SKILL.md` wrappers).
3. **Consult extracted upstream files on demand** from `01-high-quality-image-generation/` through `07-subtitles-autodubbing-user-choice/` only for the specific repo you selected.
4. **Pause at every mandatory human-approval gate** (`rules/human-approval-gates.md`).
5. **Run the matching checklist** in `evaluation/*.md` before reporting done.

---

## 3. The Seven Specialist Roles (`agents/`)

| Role | Lane | Primary Playbook | Extracted Files | QA Gate |
| --- | --- | --- | --- | --- |
| [`image-director`](agents/image-director.md) | Image generation, editing, upscaling, VLM QA | [`skills/01-image-generation.md`](skills/01-image-generation.md) | [`01-high-quality-image-generation/`](01-high-quality-image-generation/) | [`image-quality-checklist.md`](evaluation/image-quality-checklist.md) |
| [`ui-ux-architect`](agents/ui-ux-architect.md) | Planning-first UI/UX, IA, flows, tokens, wireframes | [`skills/02-ui-ux-planning.md`](skills/02-ui-ux-planning.md) | [`02-ui-ux-plan-before-implementing/`](02-ui-ux-plan-before-implementing/) | [`ui-ux-quality-checklist.md`](evaluation/ui-ux-quality-checklist.md) |
| [`motion-engineer`](agents/motion-engineer.md) | GSAP, Motion, Lenis, 60fps, reduced motion | [`skills/03-web-animations.md`](skills/03-web-animations.md) | [`03-web-animations/`](03-web-animations/) | [`animation-quality-checklist.md`](evaluation/animation-quality-checklist.md) |
| [`python-deck-engineer`](agents/python-deck-engineer.md) | `python-pptx`, OOXML scripts, `nbconvert` slides | [`skills/04-python-ppt-generation.md`](skills/04-python-ppt-generation.md) | [`04-python-ppt-gen/`](04-python-ppt-gen/) | [`presentation-quality-checklist.md`](evaluation/presentation-quality-checklist.md) |
| [`presentation-director`](agents/presentation-director.md) | `PptxGenJS`, Slidev, storytelling, visual QA | [`skills/05-advanced-presentation-generation.md`](skills/05-advanced-presentation-generation.md) | [`05-ppt-generation/`](05-ppt-generation/) | [`presentation-quality-checklist.md`](evaluation/presentation-quality-checklist.md) |
| [`payment-security-engineer`](agents/payment-security-engineer.md) | Razorpay, Stripe, MCP, webhooks, refunds | [`skills/06-payment-gateway-integration.md`](skills/06-payment-gateway-integration.md) | [`06-payment-gateway/`](06-payment-gateway/) | [`payment-security-checklist.md`](evaluation/payment-security-checklist.md) |
| [`media-dubbing-engineer`](agents/media-dubbing-engineer.md) | WhisperX, translation, TTS, 12-step dubbing | [`skills/07-subtitles-and-auto-dubbing.md`](skills/07-subtitles-and-auto-dubbing.md) | [`07-subtitles-autodubbing-user-choice/`](07-subtitles-autodubbing-user-choice/) | [`dubbing-quality-checklist.md`](evaluation/dubbing-quality-checklist.md) |

---

## 4. Non-Negotiable Hard Laws (`rules/`)

1. **UI/UX Plan First (`rules/ui-ux-plan-first.md`):** Never immediately write production frontend code when asked for a website, dashboard, or app. Complete discovery, users, requirements, IA, flows, design tokens, wireframes, and hi-fi concepts — get **explicit user approval first**.
2. **60fps & Accessible Motion (`rules/motion-and-a11y.md`):** Animate compositor-only properties (`transform`, `opacity`, `clip-path`). Never animate `top/left/width/height/margin/padding`. Respect `prefers-reduced-motion: reduce` and WCAG 2.2 AA contrast/keyboard standards.
3. **Payment Security (`rules/payment-security.md`):** Never expose secrets. Never trust client-side prices or statuses. Verify webhook HMAC signatures on the **raw unparsed body**. Enforce idempotency. Never store raw card data. Require **explicit human confirmation** for every money-moving action or live-key switch.
4. **Licensing & Voice Consent (`rules/licensing-and-consent.md`):** Separate **code licenses** from **model weight licenses** (`facebookresearch/seamless_communication` weights = **`CC-BY-NC-4.0`**, Coqui `XTTS` weights = **`CPML` non-commercial**, `ComfyUI` = **`GPL-3.0`** copyleft). Never clone a real person's voice without documented consent. Always prefer active fork **`idiap/coqui-ai-TTS`** (`coqui-tts`) over stale `coqui-ai/TTS`.
5. **Human Approval Gates (`rules/human-approval-gates.md`):** Always pause before downloading multi-GB weights, installing custom third-party nodes, executing untrusted notebooks, calling paid APIs, overwriting user templates, running live payment mutations, or publishing synthetic voices.
6. **Verify Before Recommending:** Never invent API methods, flags, or install commands. Inspect the exact `SOURCE_MANIFEST.json` / upstream docs first.

---

## 5. Keyword Trigger Quick Map

Full human table: [`rules/keyword-triggers.md`](rules/keyword-triggers.md) · Machine JSON: [`references/keyword-triggers.json`](references/keyword-triggers.json)

| If the user prompt mentions… | Load immediately |
| --- | --- |
| image gen, ComfyUI, diffusers, Flux, Ideogram, upscale, inpaint, banner art | `skills/01-image-generation.md` |
| website, landing page, dashboard, UI/UX, wireframe, mockup, design tokens, redesign | `skills/02-ui-ux-planning.md` |
| animation, GSAP, ScrollTrigger, Motion, Framer Motion, Lenis, smooth scroll, 60fps | `skills/03-web-animations.md` |
| `python-pptx`, OOXML, template fill, `.ipynb` slides, `nbconvert`, Reveal.js | `skills/04-python-ppt-generation.md` |
| pitch deck, presentation, `PptxGenJS`, Slidev, keynote, executive slides | `skills/05-advanced-presentation-generation.md` |
| Razorpay, Stripe, checkout, webhook, refund, subscription, payment, UPI, MCP pay | `skills/06-payment-gateway-integration.md` |
| subtitles, SRT, VTT, transcription, WhisperX, dubbing, Seamless, Coqui, TTS, voice | `skills/07-subtitles-and-auto-dubbing.md` |

---

## 6. Workflow Commands (`commands/`)

- [`/generate-image`](commands/generate-image.md) — Brief → model/license check → draft → QA → upscale
- [`/plan-ui`](commands/plan-ui.md) — Mandatory 11-step UI/UX planning & approval gate (no code first)
- [`/animate-ui`](commands/animate-ui.md) — 60fps Motion/GSAP/Lenis choreography + reduced-motion audit
- [`/build-py-deck`](commands/build-py-deck.md) — Python `.pptx` / `nbconvert` Reveal.js deck + `validate.py`
- [`/build-pro-deck`](commands/build-pro-deck.md) — Story-driven `PptxGenJS` / Slidev deck + visual QA
- [`/integrate-payments`](commands/integrate-payments.md) — Secure Razorpay/Stripe checkout, raw-body webhooks & tests
- [`/dub-video`](commands/dub-video.md) — 12-step user-controlled multilingual subtitle & dubbing workflow

---

## 7. Quick Start for IDEs & Harnesses

See [`USE.md`](USE.md) for copy-paste setup instructions across **Claude Code, Antigravity, Cursor, Codex, Gemini CLI, Windsurf, GitHub Copilot, and custom RAG/MCP agents**.
