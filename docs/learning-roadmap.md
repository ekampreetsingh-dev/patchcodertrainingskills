<!-- anim-header:start -->
<p align="center">
  <img src="../assets/docs-banner.svg" alt="Documentation Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="architecture.md">Architecture</a> •
  <a href="agent-integration-guide.md">Integration</a> •
  <a href="learning-roadmap.md">Roadmap</a> •
  <a href="security-and-licensing.md">Security &amp; Licensing</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Learning Roadmap — Mastering the 7 AI Agent Capabilities

A structured 5-phase progression for engineers and AI agent builders adopting **Ultimate-AI-Agent-Skills**.

---

## Phase 1 — Foundations & Safety (Week 1)
**Goal:** Understand progressive disclosure, licensing boundaries, and human-in-the-loop governance.
- Read [architecture.md](architecture.md), [agent-integration-guide.md](agent-integration-guide.md), and [security-and-licensing.md](security-and-licensing.md).
- Inspect `anthropics/skills` (`spec/` and `template/`) to understand the `SKILL.md` standard (`agentskills.io`).
- Configure your agent harness to load skills *on demand* rather than stuffing full docs into the system prompt.

## Phase 2 — Planning-First Frontend Craft (Weeks 2–3)
**Skills:** [02 UI/UX Planning](../skills/02-ui-ux-planning.md) → [03 Web Animations](../skills/03-web-animations.md)
- Practice the mandatory **11-step UI/UX planning workflow**: discovery → IA → flows → tokens → wireframes → clickable mockup → approval → code.
- Install `thanhaq/interface-compass-skills` and `scanadi/design-skill` on a sample app; run `setup-wizard.md` and produce `.claude/design-context.md`.
- Add restrained, 60fps animations using `motion` (`motion/react`) for stateful UI, `gsap` + `ScrollTrigger` (via `greensock/gsap-skills`) for timelines/scroll stories, and optional `lenis` synced to GSAP's ticker.
- Pass both [ui-ux-quality-checklist.md](../evaluation/ui-ux-quality-checklist.md) and [animation-quality-checklist.md](../evaluation/animation-quality-checklist.md) including `prefers-reduced-motion`.

## Phase 3 — Visual Assets & Executive Presentations (Weeks 4–5)
**Skills:** [01 Image Generation](../skills/01-image-generation.md) → [04 Python PPT](../skills/04-python-ppt-generation.md) → [05 Advanced Presentations](../skills/05-advanced-presentation-generation.md)
- Run a clean `huggingface/diffusers` text-to-image pipeline or explore `quinteroac/comfy-agent-tools` CLI + `comfy-imagedescribe` QA loop.
- Export an API-format workflow JSON from `Comfy-Org/ComfyUI` and learn how to parameterize prompt/seed safely.
- Build a Python data report with `scanny/python-pptx`, convert an `.ipynb` analysis deck with `jupyter/nbconvert --to slides`, and build a high-design structured deck with `gitbrent/PptxGenJS` + `apply_theme.js` + `validate.py` + LibreOffice PNG QA.
- Try `slidevjs/slidev` for a Git-versioned developer talk with Mermaid diagrams and `--format pptx` backup.

## Phase 4 — High-Trust Backend & Multimodal Media (Weeks 6–7)
**Skills:** [06 Payment Gateways](../skills/06-payment-gateway-integration.md) · [07 Subtitles & Auto-Dubbing](../skills/07-subtitles-and-auto-dubbing.md)
- Build a **test-mode** checkout + raw-body HMAC webhook + idempotent fulfillment handler using `razorpay/razorpay-python` and `stripe/stripe-python` (`StripeClient`).
- Test tampered signatures (`400`), duplicate event replay (idempotent no-op), and refund flows.
- Explore `razorpay/razorpay-mcp-server` remote OAuth mode (`detect_stack`, `integrate_razorpay_checkout`, read-only queries) with strict write-tool confirmations.
- Run `m-bain/whisperX` transcription + alignment + diarization on a short video clip, execute the full **12-step user-controlled dubbing workflow**, and verify non-commercial model license rules (`CC-BY-NC-4.0` Seamless, `CPML` XTTS on `idiap/coqui-ai-TTS`).

## Phase 5 — Autonomous Multi-Skill Orchestration & Eval (Week 8+)
**Goal:** Combine multiple skills reliably with automated QA loops.
- Wire deterministic validators (`validate.py`, Playwright screenshots, webhook unit tests, `ffprobe`/CPS checkers) into tool calls.
- Measure agent outputs consistently against all 6 checklists inside [`evaluation/`](../evaluation/).
- Establish a quarterly review cadence to re-verify upstream repo activity, API breaking changes, and licenses in [RESEARCH_METHODOLOGY.md](../RESEARCH_METHODOLOGY.md).

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
