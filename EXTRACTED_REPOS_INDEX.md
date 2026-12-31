<!-- anim-header:start -->
<p align="center">
  <img src="assets/docs-banner.svg" alt="Extracted Repos Index Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="README.md">🏠 Home</a> •
  <a href="EXTRACTED_MANIFEST.json">📦 JSON Manifest</a> •
  <a href="docs/security-and-licensing.md">🔒 Security &amp; Licensing</a> •
  <a href="RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Extracted AI Agent Skills — Master Index

> **Branch:** `feat/extracted-agent-skills` *(merged into `main` via PR #1)*  
> **Extracted:** `2026-12-31T08:27:44Z`  
> **Total Entries:** `30` · **Total Files:** `3,908` · **Total Size:** `77.69 MB`  
> **Sources:** All 21 entries from `skills/01–07.md` + 9 entries from `skill_from_mohit_vaishnav.txt` (8 new unique repos; `greensock/gsap-skills` overlaps Cat 03) + active fork `idiap/coqui-ai-TTS`.

---

## Professional Packaging Notes (Global Launch Readiness)

- **Machine-readable manifests:** Every extracted repository folder contains a `SOURCE_MANIFEST.json` recording exact upstream URL, branch, commit SHA, extraction mode, license, commercial-use flag, file count, and size. Root catalog: [EXTRACTED_MANIFEST.json](EXTRACTED_MANIFEST.json).
- **Zero nested `.git` directories:** Every nested `.git/` directory was stripped so all files track cleanly in Git.
- **Zero giant binary bloat:** Oversized framework repositories (e.g., `motiondivision/motion` ~1.67 GB, `pbakaus/impeccable` ~1.01 GB, `ComfyUI` ~113 MB, `diffusers` ~125 MB) were extracted via Git shallow partial clones + sparse checkouts, keeping only real skills, source code, schemas, docs, examples, and `LICENSE` files (2 MB per-file cap).
- **Original `LICENSE` files preserved:** Redistributing any folder requires retaining its upstream license file and honoring copyleft (`GPL-3.0`, `MPL-2.0`) and non-commercial weight terms (`CC-BY-NC-4.0`, `CPML`).

---

## Directory Summary

| Folder | Entries | Files | Size (MB) |
| --- | ---: | ---: | ---: |
| [`01-high-quality-image-generation/`](01-high-quality-image-generation/) | 6 | 542 | 17.09 |
| [`02-ui-ux-plan-before-implementing/`](02-ui-ux-plan-before-implementing/) | 6 | 1,874 | 45.70 |
| [`03-web-animations/`](03-web-animations/) | 5 | 375 | 2.60 |
| [`04-python-ppt-gen/`](04-python-ppt-gen/) | 3 | 386 | 4.05 |
| [`05-ppt-generation/`](05-ppt-generation/) | 3 | 117 | 2.18 |
| [`06-payment-gateway/`](06-payment-gateway/) | 3 | 465 | 3.94 |
| [`07-subtitles-autodubbing-user-choice/`](07-subtitles-autodubbing-user-choice/) | 4 | 149 | 2.13 |

---

## 01 — High-Quality Image Generation

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`ComfyUI/`](01-high-quality-image-generation/ComfyUI/) | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | `paths` | `efec4b0` | 147 | 5.89 MB | `GPL-3.0` — GPL-3.0 copyleft; review before redistribution | Selective docs/OpenAPI/examples extraction (full server repo excluded to avoid bloat; check custom nodes & model weights separately). |
| [`diffusers/`](01-high-quality-image-generation/diffusers/) | [huggingface/diffusers](https://github.com/huggingface/diffusers) | `paths` | `a3159a1` | 146 | 3.59 MB | `Apache-2.0` — Code OK; audit model weights separately | Selective docs/guides/training examples extracted. |
| [`comfy-agent-tools/`](01-high-quality-image-generation/comfy-agent-tools/) | [quinteroac/comfy-agent-tools](https://github.com/quinteroac/comfy-agent-tools) | `full` | `c0fae7c` | 91 | 1.40 MB | `MIT` — Code OK; audit model weights separately | Full agent skills + uv Python CLI repo extracted. |
| [`banana-claude/`](01-high-quality-image-generation/banana-claude/) | [AgriciDaniel/banana-claude](https://github.com/AgriciDaniel/banana-claude) | `full` | `08e329b` | 67 | 1.89 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (planned Gemini image workflow; requires user's own paid Gemini API key). |
| [`imagegen-skills/`](01-high-quality-image-generation/imagegen-skills/) | [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills) | `full` | `beb16b0` | 13 | 0.14 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (UI/design image generation skills). |
| [`qiaomu-codex-imagegen/`](01-high-quality-image-generation/qiaomu-codex-imagegen/) | [joeseesun/qiaomu-codex-imagegen](https://github.com/joeseesun/qiaomu-codex-imagegen) | `full` | `c03a1cc` | 78 | 4.19 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (Codex image gen MCP/CLI/Skill). |

## 02 — Web Designing (UI/UX) — Plan Before Implementing

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`interface-compass-skills/`](02-ui-ux-plan-before-implementing/interface-compass-skills/) | [thanhaq/interface-compass-skills](https://github.com/thanhaq/interface-compass-skills) | `full` | `5692a7c` | 52 | 0.07 MB | `MIT` — Commercial OK (preserve LICENSE) | Full 7-skill portable UI/UX workflow pack. |
| [`design-skill/`](02-ui-ux-plan-before-implementing/design-skill/) | [scanadi/design-skill](https://github.com/scanadi/design-skill) | `full` | `4bf734f` | 24 | 0.15 MB | `MIT` — Commercial OK (preserve LICENSE) | Full brand-neutral setup wizard + prototyping + 5 review passes. |
| [`anthropics-skills/`](02-ui-ux-plan-before-implementing/anthropics-skills/) | [anthropics/skills](https://github.com/anthropics/skills) | `full` | `719bc4d` | 483 | 12.68 MB | `Per-skill Apache-2.0` — Commercial OK (preserve LICENSE) | Full official Agent Skills reference repository (19 skills + spec + template). |
| [`superpowers/`](02-ui-ux-plan-before-implementing/superpowers/) | [obra/superpowers](https://github.com/obra/superpowers) | `full` | `522986d` | 239 | 1.68 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (plan-before-code 7-stage framework). |
| [`ui-ux-pro-max-skill/`](02-ui-ux-plan-before-implementing/ui-ux-pro-max-skill/) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `full` | `c5bf3c9` | 824 | 23.05 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (Python BM25 design-system dataset & skill). |
| [`impeccable/`](02-ui-ux-plan-before-implementing/impeccable/) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `paths` | `98b3a9d` | 252 | 8.06 MB | `Apache-2.0` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (UI/UX shape/critique/polish skills & docs; heavy Rust/demo assets excluded via sparse checkout). |

## 03 — Web Animations

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`gsap-skills/`](03-web-animations/gsap-skills/) | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | `full` | `aed9cfd` | 44 | 0.14 MB | `MIT` — Commercial OK (preserve LICENSE) | Official GreenSock AI skills (shared across skills/03 and Mohit's list). |
| [`motion/`](03-web-animations/motion/) | [motiondivision/motion](https://github.com/motiondivision/motion) | `paths` | `4a149e2` | 164 | 1.40 MB | `MIT` — Commercial OK (preserve LICENSE) | Core Motion monorepo metadata, agent rules, and package guides (full monorepo tests/dev excluded). |
| [`lenis/`](03-web-animations/lenis/) | [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | `paths` | `a115fba` | 78 | 0.28 MB | `MIT` — Commercial OK (preserve LICENSE) | Lenis packages (core, react, snap, vue), built-in skills, and docs. |
| [`emilkowalski-skills/`](03-web-animations/emilkowalski-skills/) | [emilkowalski/skills](https://github.com/emilkowalski/skills) | `full` | `3ee2f06` | 41 | 0.38 MB | `MIT` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (motion & UI polish skills). |
| [`motion-ai-kit/`](03-web-animations/motion-ai-kit/) | [motiondivision/ai-kit](https://github.com/motiondivision/ai-kit) | `full` | `293de53` | 48 | 0.39 MB | `MIT (package.json)` — Commercial OK (preserve LICENSE) | Added from skill_from_mohit_vaishnav.txt (official Motion AI Kit / MCP). |

## 04 — Python PowerPoint Generation

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`python-pptx/`](04-python-ppt-gen/python-pptx/) | [scanny/python-pptx](https://github.com/scanny/python-pptx) | `paths` | `278b47b` | 298 | 2.66 MB | `MIT` — Commercial OK (preserve LICENSE) | Complete python-pptx source + official docs. |
| [`anthropic-pptx-skill/`](04-python-ppt-gen/anthropic-pptx-skill/) | [anthropics/skills](https://github.com/anthropics/skills) | `subpath` | `719bc4d` | 58 | 1.17 MB | `Apache-2.0` — Commercial OK (preserve LICENSE) | Official skills/pptx subfolder (Python/OOXML scripts, validate.py, SKILL.md, LICENSE.txt). |
| [`nbconvert/`](04-python-ppt-gen/nbconvert/) | [jupyter/nbconvert](https://github.com/jupyter/nbconvert) | `paths` | `6153a9b` | 30 | 0.22 MB | `BSD-3-Clause` — Commercial OK (preserve LICENSE) | Reveal.js slide exporter, template, and official nbconvert docs. |

## 05 — Advanced PowerPoint / Presentation Generation

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`PptxGenJS/`](05-ppt-generation/PptxGenJS/) | [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) | `paths` | `3c9ec1b` | 28 | 0.87 MB | `MIT` — Commercial OK (preserve LICENSE) | Complete PptxGenJS TypeScript types, core source, and demo modules. |
| [`anthropic-pptx-skill/`](05-ppt-generation/anthropic-pptx-skill/) | [anthropics/skills](https://github.com/anthropics/skills) | `subpath` | `719bc4d` | 58 | 1.17 MB | `Apache-2.0` — Commercial OK (preserve LICENSE) | Official skills/pptx subfolder (structured decks, apply_theme.js, design QA, LICENSE.txt). |
| [`slidev/`](05-ppt-generation/slidev/) | [slidevjs/slidev](https://github.com/slidevjs/slidev) | `paths` | `57995a7` | 31 | 0.15 MB | `MIT` — Commercial OK (preserve LICENSE) | Slidev guide docs, starter deck, and Claude plugin metadata. |

## 06 — Payment Gateway Integration

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`razorpay-python/`](06-payment-gateway/razorpay-python/) | [razorpay/razorpay-python](https://github.com/razorpay/razorpay-python) | `full` | `059e3f7` | 225 | 0.93 MB | `MIT` — Commercial OK (preserve LICENSE) | Full official Razorpay Python SDK + all 31 resource docs. |
| [`razorpay-mcp-server/`](06-payment-gateway/razorpay-mcp-server/) | [razorpay/razorpay-mcp-server](https://github.com/razorpay/razorpay-mcp-server) | `full` | `82a7a38` | 117 | 1.11 MB | `MIT` — Commercial OK (preserve LICENSE) | Full official Razorpay Go MCP Server (45 tools, OAuth remote & Docker local). |
| [`stripe-python/`](06-payment-gateway/stripe-python/) | [stripe/stripe-python](https://github.com/stripe/stripe-python) | `paths` | `5cf9510` | 123 | 1.90 MB | `MIT` — Commercial OK (preserve LICENSE) | Core StripeClient, v1/v2 webhook verification, checkout, billing, and refund modules. |

## 07 — Subtitles & Auto-Dubbing (User Choice)

| Extracted Folder | Upstream Repo | Mode | Commit | Files | Size | License & Commercial Status | Notes |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| [`whisperX/`](07-subtitles-autodubbing-user-choice/whisperX/) | [m-bain/whisperX](https://github.com/m-bain/whisperX) | `full` | `46a4714` | 36 | 0.81 MB | `BSD-2-Clause` — Code OK; audit model weights separately | Full WhisperX CLI/library + docs (verify pyannote/wav2vec2 model cards). |
| [`seamless_communication/`](07-subtitles-autodubbing-user-choice/seamless_communication/) | [facebookresearch/seamless_communication](https://github.com/facebookresearch/seamless_communication) | `paths` | `bbef466` | 26 | 0.83 MB | `MIT code / CC-BY-NC-4.0 weights` — NO commercial use on pretrained weights (CC-BY-NC-4.0) | Code/docs/inference reference only — pretrained weights are CC-BY-NC-4.0 (NO commercial use!). |
| [`coqui-ai-TTS/`](07-subtitles-autodubbing-user-choice/coqui-ai-TTS/) | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | `paths` | `dbf1a08` | 39 | 0.23 MB | `MPL-2.0 / CPML weights` — UNMAINTAINED upstream; XTTS weights CPML (non-commercial) | Original coqui-ai/TTS (stale since 2024-08-16). Prefer sibling idiap-coqui-ai-TTS! XTTS weights = CPML non-commercial. |
| [`idiap-coqui-ai-TTS/`](07-subtitles-autodubbing-user-choice/idiap-coqui-ai-TTS/) | [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS) | `paths` | `baccef1` | 48 | 0.26 MB | `MPL-2.0 / CPML weights` — Active fork (MPL-2.0 code); XTTS weights CPML (non-commercial) | Verified active continuation fork (PyPI: coqui-tts). MPL-2.0 code OK commercially; XTTS weights remain CPML non-commercial. |

<!-- anim-footer:start -->
<img src="assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
