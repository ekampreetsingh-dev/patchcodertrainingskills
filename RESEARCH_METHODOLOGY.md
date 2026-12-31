<!-- anim-header:start -->
<p align="center">
  <img src="assets/docs-banner.svg" alt="RESEARCH_METHODOLOGY.md Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="README.md">🏠 Home</a> •
  <a href="RESEARCH_METHODOLOGY.md">Verification Matrix</a> •
  <a href="docs/security-and-licensing.md">Security &amp; Licensing</a> •
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

<img src="assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Research Methodology & Live Verification Snapshot

## Purpose

This document records the exact research, verification, and selection process used to construct **Ultimate-AI-Agent-Skills**. Every repository was inspected directly via the **GitHub REST API (`gh api`)**, live READMEs, `SKILL.md` specifications, directory trees, and `LICENSE` files on **2026-12-30**.

---

## Verification Criteria

Each of the 21 category entries was evaluated against:

1. **Accessibility & Status:** HTTP 200 response via GitHub API, `archived` flag, `disabled` flag, and default branch verification.
2. **Maintenance Signals:** Recent commit/push timestamp (`pushed_at`), star/fork adoption, open issues activity, and active release packaging.
3. **Technical Relevance:** Direct fit for its category, real-world agent usability (CLI/API/MCP/`SKILL.md`), and documentation depth.
4. **Licensing Clarity:** Code license inspected separately from pretrained AI model weights, custom nodes, or paid remote services.
5. **No Fabrication:** Every folder name, installation command, script path, MCP tool name, and code snippet was verified directly from fetched repository files.

---

## Verified Repository Matrix (Snapshot: 2026-12-30)

| Cat | Repository | Type | Branch | Stars | Code License | Last Push | Status / Notes |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| 01 | `Comfy-Org/ComfyUI` | Framework / Engine | `master` | 153,965 | `GPL-3.0` | `2026-12-30` | Active; model/node licenses separate |
| 01 | `huggingface/diffusers` | Python Library | `main` | 35,212 | `Apache-2.0` | `2026-12-30` | Active; model card licenses separate |
| 01 | `quinteroac/comfy-agent-tools` | Community Skills & CLI | `main` | 4 | `MIT` | `2026-09-28` | Active; small early-stage repo; no ComfyUI server needed |
| 02 | `thanhaq/interface-compass-skills` | Community Skill Pack | `main` | 0 | `MIT` | `2026-07-22` | Accessible; early-stage (v0.1.0, 7 skills) |
| 02 | `scanadi/design-skill` | Community Skill | `main` | 0 | `MIT` | `2026-08-05` | Accessible; brand-neutral setup wizard + 5 review passes |
| 02 | `anthropics/skills` | Official Skill Repo | `main` | 213,745 | Per-skill `Apache-2.0`* | `2026-12-22` | Active; no root `LICENSE` file; 19 skills verified |
| 03 | `greensock/gsap-skills` | Official Skill Pack | `main` | 20,722 | `MIT` | `2026-07-29` | Active; 8 GSAP skills; former Club plugins now free |
| 03 | `motiondivision/motion` | Animation Library | `main` | 37,899 | `MIT` | `2026-12-30` | Active; React imports use `motion/react` |
| 03 | `darkroomengineering/lenis` | Scroll Library + Skills | `main` | 18,103 | `MIT` | `2026-12-30` | Active; includes `skills/` & `plugin.json` |
| 04 | `scanny/python-pptx` | Python Library | `master` | 3,627 | `MIT` | `2024-08-07` | Mature & stable; slow upstream release cadence |
| 04 | `anthropics/skills/tree/main/skills/pptx` | Official Agent Skill | `main` | 213,745† | `Apache-2.0` | `2026-12-22` | Active; shared subfolder (Python/OOXML focus here) |
| 04 | `jupyter/nbconvert` | Conversion Tool | `main` | 1,952 | `BSD-3-Clause` | `2026-12-18` | Active; outputs Reveal.js HTML slides (not `.pptx`) |
| 05 | `gitbrent/PptxGenJS` | JS/TS Library | `master` | 6,530 | `MIT` | `2025-11-28` | Active/stable; create-only (cannot edit existing `.pptx`) |
| 05 | `anthropics/skills/tree/main/skills/pptx` | Official Agent Skill | `main` | 213,745† | `Apache-2.0` | `2026-12-22` | Active; shared subfolder (`PptxGenJS` & design QA focus) |
| 05 | `slidevjs/slidev` | Presentation Framework | `main` | 50,002 | `MIT` | `2026-12-29` | Active; exports `--format pptx` & `pptx-editable` |
| 06 | `razorpay/razorpay-python` | Official Python SDK | `master` | 177 | `MIT` | `2026-12-27` | Active; 31 resource docs + HMAC helpers |
| 06 | `razorpay/razorpay-mcp-server` | Official MCP Server (Go) | `main` | 235 | `MIT` | `2026-12-27` | Active; 45 tools (4 local-only, 41 remote-supported) |
| 06 | `stripe/stripe-python` | Official Python SDK | `master` | 2,067 | `MIT` | `2026-12-30` | Active; `StripeClient`, v1 & v2 API/webhooks |
| 07 | `m-bain/whisperX` | ASR/Alignment Tool | `main` | 27,293 | `BSD-2-Clause` | `2026-12-24` | Active; Python 3.10–3.13 + FFmpeg; pyannote gated |
| 07 | `facebookresearch/seamless_communication` | Research Model Repo | `main` | 11,930 | `MIT` code / **`CC-BY-NC-4.0`** weights | `2026-12-07` | Active; **non-commercial pretrained weights!** |
| 07 | `coqui-ai/TTS` | TTS Library | `dev` | 46,376 | `MPL-2.0` | `2024-08-16` | **Unmaintained** (`archived=False`, stale >2 yrs) — see fork below |

*\*Verified `Apache-2.0` inside `skills/frontend-design/LICENSE.txt` and `skills/pptx/LICENSE.txt`.*  
*†Star count reflects the parent `anthropics/skills` repository.*

---

## Verified Maintenance Fork & Supplementary Observations

1. **`coqui-ai/TTS` → Active Maintained Fork `idiap/coqui-ai-TTS`:**
   - Original `coqui-ai/TTS` is **not** marked archived on GitHub, but has seen no commits since `2024-08-16` after Coqui's closure.
   - Verified active continuation: **`https://github.com/idiap/coqui-ai-TTS`** (`2,365★`, `dev`, `MPL-2.0`, pushed `2026-12-23`, PyPI package **`coqui-tts`**).
   - **Important:** XTTS-v1/XTTS-v2 pretrained weights remain governed by **CPML (non-commercial)** regardless of fork.
2. **Duplicate Subfolder Transparency (`anthropics/skills/tree/main/skills/pptx`):**
   - Explicitly requested under both Category 04 and Category 05. Documented with zero overlap in emphasis: Category 04 covers Python/OOXML inspection, `add_slide.py`, `clean.py`, `validate.py`, and `python-pptx` caveats; Category 05 covers `PptxGenJS` gotchas, `apply_theme.js`, palettes, typography, and anti-slop deck craft.
3. **Optional High-Traction Ecosystem Complements Verified in Category 02:**
   - While preserving the exact 3 requested repos in Category 02, two widely adopted alternatives were verified live for readers seeking larger community-maintained packs: `nextlevelbuilder/ui-ux-pro-max-skill` (`176,532★`, `MIT`, pushed `2026-12-29`) and `pbakaus/impeccable` (`133,855★`, `Apache-2.0`, pushed `2026-12-29`).
4. **Early-Stage Community Repos Flagged Transparently:**
   - `quinteroac/comfy-agent-tools` (`4★`), `thanhaq/interface-compass-skills` (`0★`), and `scanadi/design-skill` (`0★`) were all confirmed live, MIT-licensed, and genuinely well-structured; teams adopting them in production should pin commits/versions and review scripts prior to execution.

<!-- anim-footer:start -->

<img src="assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
