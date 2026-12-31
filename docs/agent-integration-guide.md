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

# Agent Integration Guide

This guide explains how to connect **Ultimate-AI-Agent-Skills** to any modern AI agent harness (Claude Code, Cursor, Codex, Antigravity, LangGraph, CrewAI, OpenAI Agents SDK, or custom orchestration).

---

## 1. Skill-Based Agent Architecture (Progressive Disclosure)

Register the 7 categories in your agent's router using lightweight YAML/JSON metadata:

```json
[
  {
    "id": "01-image-generation",
    "file": "skills/01-image-generation.md",
    "checklist": "evaluation/image-quality-checklist.md",
    "triggers": ["image", "render", "upscale", "inpaint", "comfyui", "diffusers"]
  },
  {
    "id": "02-ui-ux-planning",
    "file": "skills/02-ui-ux-planning.md",
    "checklist": "evaluation/ui-ux-quality-checklist.md",
    "triggers": ["website", "landing page", "dashboard", "ui", "ux", "wireframe", "design system"]
  },
  {
    "id": "03-web-animations",
    "file": "skills/03-web-animations.md",
    "checklist": "evaluation/animation-quality-checklist.md",
    "triggers": ["animation", "gsap", "scrolltrigger", "framer motion", "motion", "lenis", "smooth scroll"]
  },
  {
    "id": "04-python-ppt-generation",
    "file": "skills/04-python-ppt-generation.md",
    "checklist": "evaluation/presentation-quality-checklist.md",
    "triggers": ["python-pptx", "notebook slides", "nbconvert", "pptx template", "extract pptx"]
  },
  {
    "id": "05-advanced-presentation-generation",
    "file": "skills/05-advanced-presentation-generation.md",
    "checklist": "evaluation/presentation-quality-checklist.md",
    "triggers": ["pitch deck", "presentation", "pptxgenjs", "slidev", "keynote", "slides"]
  },
  {
    "id": "06-payment-gateway-integration",
    "file": "skills/06-payment-gateway-integration.md",
    "checklist": "evaluation/payment-security-checklist.md",
    "triggers": ["razorpay", "stripe", "checkout", "webhook", "refund", "payment", "subscription"]
  },
  {
    "id": "07-subtitles-and-auto-dubbing",
    "file": "skills/07-subtitles-and-auto-dubbing.md",
    "checklist": "evaluation/dubbing-quality-checklist.md",
    "triggers": ["subtitle", "srt", "vtt", "dubbing", "whisperx", "seamless", "coqui", "tts", "voice"]
  }
]
```

**Runtime flow:**
1. Match user intent → pick 1 (or at most 2) skill IDs.
2. Read the chosen `skills/0X-*.md` file into context.
3. Enforce any mandatory **human approval gate** before executing irreversible steps.
4. Read the matching `evaluation/*.md` checklist to self-audit before returning the result.

---

## 2. Retrieval-Augmented Generation (RAG) Pattern

If serving this library via a vector store or hybrid BM25 + embedding index:

- **Chunking:** Split on Markdown `##` and `###` headings while preserving parent metadata (`category_id`, `repo_name`, `license`, `commercial_allowed`, `file_path`).
- **Two-stage retrieval:** First retrieve the category `C. Agent Skill Instructions` chunk + tool selection table; only retrieve deep repo subsections (`### 1.`, `### 2.`, `### 3.`) when the agent commits to that library.
- **Keep upstream docs fresh:** Index official ReadTheDocs / GitHub README pages separately with a `verified_at` timestamp so versioned API flags never drift silently.

---

## 3. MCP Integration Pattern

Model Context Protocol (MCP) connects agents cleanly to live systems with scoped permissions:

- **Razorpay MCP Server (`razorpay/razorpay-mcp-server`):**
  - Prefer **Remote MCP Server** (`https://mcp.razorpay.com/mcp` via `npx -y mcp-remote@0.18.3`) using **OAuth** (zero hardcoded API secrets in agent configs).
  - Restrict write/money-moving tools (`capture_payment`, `initiate_payment`, `create_refund`, `create_instant_settlement`, `revoke_token`, `close_qr_code`, `create_payment_link`) behind an explicit **approval prompt** in your MCP host!
  - Use `detect_stack` and `integrate_razorpay_checkout` safely as developer scaffolding helpers.
- **Installing external `agentskills.io` packs directly:**
  ```bash
  npx skills add https://github.com/greensock/gsap-skills
  npx skills add https://github.com/thanhaq/interface-compass-skills
  npx skills add https://github.com/anthropics/skills --skill pptx
  npx skills add quinteroac/comfy-agent-tools
  ```

---

## 4. Tool-Calling & Policy Guardrails

Design tool wrappers around deterministic verification steps:

| Skill | Deterministic Validation Tool to Expose | Human-Approval Policy |
| --- | --- | --- |
| 01 Image Gen | `comfy-models validate`, `comfy-imagedescribe`, resolution/aspect checker | Gate multi-GB downloads, custom nodes, paid APIs |
| 02 UI/UX | Playwright screenshot capture, contrast checker, `npm run validate` | Gate after Step 10 (wireframe/concept approval) |
| 03 Animations | Reduced-motion CSS/JS audit, build check, Strict Mode check | Gate smooth-scroll (`lenis`) on data-heavy apps |
| 04 / 05 Decks | `scripts/office/validate.py`, `scripts/office/soffice.py`, `thumbnail.py` | Gate overwriting original templates & external sends |
| 06 Payments | Signature unit tests (valid + tampered + replay), secret scanner | Gate **all** live keys & money-moving actions |
| 07 Dubbing | `ffprobe` media inspector, CPS subtitle validator, loudness check | Gate Steps 5, 6, 8 (consent!), 11, and NC weights |

---

## 5. System Prompt Integration Snippet

Add this concise directive to your agent's base instructions instead of pasting full guides:

> *"You have access to the `Ultimate-AI-Agent-Skills` library under `skills/`. Before executing tasks in image generation, UI/UX design, web animations, PowerPoint/Slidev generation, payments, or subtitles/dubbing: (1) load only the matching `skills/0X-*.md` guide, (2) strictly follow its mandatory workflow and human-approval gates (never skip UI/UX planning before coding, never execute live payment mutations without confirmation, never clone voices without consent), and (3) verify your output against the matching `evaluation/*.md` checklist before completing."*

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
