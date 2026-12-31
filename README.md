# Ultimate-AI-Agent-Skills

> **Branch `feat/extracted-agent-skills` — Extracted Source Library:** This branch includes the actual extracted files across all **7 category folders** (`30` entries, `3,908` files, `77.69 MB`), combining the original `skills/01–07.md` repositories, `skill_from_mohit_vaishnav.txt`, and the active `idiap/coqui-ai-TTS` fork — each with its own `SOURCE_MANIFEST.json` and preserved `LICENSE` files. Start at **[EXTRACTED_REPOS_INDEX.md](EXTRACTED_REPOS_INDEX.md)** or **[EXTRACTED_MANIFEST.json](EXTRACTED_MANIFEST.json)**. *(The `main` branch holds the clean documentation-only library.)*

> **An advanced, curated AI agent skill library covering image generation, UI/UX planning, web animations, PowerPoint automation, payment integration, and multilingual subtitles and dubbing.**

[![Skill Categories](https://img.shields.io/badge/Skill%20Categories-7-0F766E)](skills/)
[![Curated Repositories](https://img.shields.io/badge/Verified%20Repositories-21-1D4ED8)](RESEARCH_METHODOLOGY.md)
[![License: MIT](https://img.shields.io/badge/Docs%20License-MIT-22C55E)](LICENSE)
[![Verified Date](https://img.shields.io/badge/API%20Verified-2026--12--30-475569)](RESEARCH_METHODOLOGY.md)

**`Ultimate-AI-Agent-Skills`** (hosted in `patchcodertrainingskills` by Prime Alpha, Mohit, and Spandan) is a reusable, production-minded knowledge and skill foundation designed to train, equip, and govern multi-capability AI agents. Rather than dumping bloated repositories into a system prompt, this library organizes **progressive-disclosure Markdown skills**, **verified installation and integration patterns**, **security and licensing gates**, **worked examples**, and **objective evaluation checklists**.

---

## Seven Skill Categories (21 Verified Repositories)

| # | Skill Category | Primary Skill Guide | Curated Source Repositories (3 Each) | Companion Checklist |
| --- | --- | --- | --- | --- |
| **01** | **High-Quality AI Image Generation** | [01-image-generation.md](skills/01-image-generation.md) | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) · [huggingface/diffusers](https://github.com/huggingface/diffusers) · [quinteroac/comfy-agent-tools](https://github.com/quinteroac/comfy-agent-tools) | [Image Quality](evaluation/image-quality-checklist.md) |
| **02** | **UI/UX Planning Before Implementation** | [02-ui-ux-planning.md](skills/02-ui-ux-planning.md) | [thanhaq/interface-compass-skills](https://github.com/thanhaq/interface-compass-skills) · [scanadi/design-skill](https://github.com/scanadi/design-skill) · [anthropics/skills](https://github.com/anthropics/skills) | [UI/UX Quality](evaluation/ui-ux-quality-checklist.md) |
| **03** | **Professional Web Animations** | [03-web-animations.md](skills/03-web-animations.md) | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) · [motiondivision/motion](https://github.com/motiondivision/motion) · [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | [Animation Quality](evaluation/animation-quality-checklist.md) |
| **04** | **Python PowerPoint Generation** | [04-python-ppt-generation.md](skills/04-python-ppt-generation.md) | [scanny/python-pptx](https://github.com/scanny/python-pptx) · [anthropics/skills/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [jupyter/nbconvert](https://github.com/jupyter/nbconvert) | [Presentation Quality](evaluation/presentation-quality-checklist.md) |
| **05** | **Advanced Presentation Generation** | [05-advanced-presentation-generation.md](skills/05-advanced-presentation-generation.md) | [gitbrent/PptxGenJS](https://github.com/gitbrent/PptxGenJS) · [anthropics/skills/pptx](https://github.com/anthropics/skills/tree/main/skills/pptx) · [slidevjs/slidev](https://github.com/slidevjs/slidev) | [Presentation Quality](evaluation/presentation-quality-checklist.md) |
| **06** | **Payment Gateway Integration** | [06-payment-gateway-integration.md](skills/06-payment-gateway-integration.md) | [razorpay/razorpay-python](https://github.com/razorpay/razorpay-python) · [razorpay/razorpay-mcp-server](https://github.com/razorpay/razorpay-mcp-server) · [stripe/stripe-python](https://github.com/stripe/stripe-python) | [Payment Security](evaluation/payment-security-checklist.md) |
| **07** | **Subtitles & Automatic Dubbing** | [07-subtitles-and-auto-dubbing.md](skills/07-subtitles-and-auto-dubbing.md) | [m-bain/whisperX](https://github.com/m-bain/whisperX) · [facebookresearch/seamless_communication](https://github.com/facebookresearch/seamless_communication) · [coqui-ai/TTS](https://github.com/coqui-ai/TTS) *(active fork: [idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS))* | [Dubbing Quality](evaluation/dubbing-quality-checklist.md) |

> **Transparency Note on Curated Count:** Every category documents **3 verified GitHub entries (21 category entries total)**. Note that `anthropics/skills/tree/main/skills/pptx` is intentionally shared across Categories 04 (Python/OOXML tooling & validation) and 05 (structured `PptxGenJS` design & theming), and `coqui-ai/TTS` is documented alongside its actively maintained continuation fork **`idiap/coqui-ai-TTS`** (`coqui-tts`) because upstream `coqui-ai/TTS` has had no pushes since `2024-08-16`. See [RESEARCH_METHODOLOGY.md](RESEARCH_METHODOLOGY.md) for the full verification matrix.

---

## Feature Overview

- **Live-Verified Technical Research:** Every repository URL, default branch, star count, license, folder layout, push date, and installation pattern was inspected directly via the GitHub API on **2026-12-30**.
- **Clear Source Classification:** Distinguishes **Official Agent Skills**, **Core Libraries**, **Frameworks**, **Official SDKs**, **MCP Servers**, **Model Repositories**, and **Community Projects**.
- **Mandatory Workflow Gates:**
  - **UI/UX Planning:** 11-step pre-implementation protocol—**never jump straight to code**.
  - **Payment Security:** Raw-body webhook HMAC verification, idempotency, server-side pricing, zero raw card data, and mandatory human confirmation on money-moving actions.
  - **Dubbing & Voice Consent:** 12-step user-controlled pipeline with subtitle editing, voice selection, explicit consent attestation, and commercial-use license checks.
- **Evaluation Checklists & Worked Examples:** Practical checklists under [`evaluation/`](evaluation/) and runnable/template workflows under [`examples/`](examples/).
- **Executive Research Report:** Companion Word report [`Ultimate_AI_Agent_Skills_Research_Report.docx`](Ultimate_AI_Agent_Skills_Research_Report.docx) synthesizing all 21 entries, recommendations, licensing flags, and integration architecture.

---

## Repository Structure

```text
Ultimate-AI-Agent-Skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── RESEARCH_METHODOLOGY.md
├── Ultimate_AI_Agent_Skills_Research_Report.docx
│
├── skills/
│   ├── 01-image-generation.md
│   ├── 02-ui-ux-planning.md
│   ├── 03-web-animations.md
│   ├── 04-python-ppt-generation.md
│   ├── 05-advanced-presentation-generation.md
│   ├── 06-payment-gateway-integration.md
│   └── 07-subtitles-and-auto-dubbing.md
│
├── docs/
│   ├── architecture.md
│   ├── agent-integration-guide.md
│   ├── learning-roadmap.md
│   └── security-and-licensing.md
│
├── examples/
│   ├── image-generation/
│   ├── ui-ux/
│   ├── animations/
│   ├── presentations/
│   ├── payments/
│   └── dubbing/
│
└── evaluation/
    ├── image-quality-checklist.md
    ├── ui-ux-quality-checklist.md
    ├── animation-quality-checklist.md
    ├── presentation-quality-checklist.md
    ├── payment-security-checklist.md
    └── dubbing-quality-checklist.md
```

---

## Recommended Usage & Agent Integration

Follow **progressive disclosure**—never paste all seven files or full third-party repositories into your agent's system prompt:

1. **Classify** the user's request against the 7 categories.
2. **Load** only the matching `skills/0X-*.md` file (and optionally the relevant `examples/` workflow).
3. **Retrieve** live upstream docs/APIs when exact version-specific parameters matter (RAG / docs lookup / MCP).
4. **Pause at human-approval gates** (UI/UX plan sign-off, multi-GB model downloads, paid APIs, money-moving payment actions, voice-cloning consent).
5. **Validate** output against the matching checklist in `evaluation/` before delivering.

See the complete integration guide in [docs/agent-integration-guide.md](docs/agent-integration-guide.md) and system blueprint in [docs/architecture.md](docs/architecture.md).

---

## Documentation & Guides

- **[Architecture Overview](docs/architecture.md)** — How the skill library, router, RAG retrieval, MCP servers, and QA gates fit together.
- **[Agent Integration Guide](docs/agent-integration-guide.md)** — Integrating with skill-based agents, RAG pipelines, MCP servers (e.g., Razorpay MCP), and tool calling.
- **[Learning Roadmap](docs/learning-roadmap.md)** — Phased progression from foundational workflows to multi-skill autonomous orchestration.
- **[Security & Licensing Guide](docs/security-and-licensing.md)** — Critical split licenses (`GPL-3.0`, `MPL-2.0`, `CC-BY-NC-4.0`, `CPML`), secret hygiene, PCI-DSS posture, and voice consent rules.
- **[Research Methodology](RESEARCH_METHODOLOGY.md)** — Live verification snapshot, repository metrics table, and replacement/fork notes.

---

## Security & Licensing Considerations

- **Documentation in this repository** is licensed under the **[MIT License](LICENSE)**.
- **Source repositories retain their own licenses.** Code licenses (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `MPL-2.0`, `GPL-3.0`) are distinct from **AI model weight licenses** (`CC-BY-NC-4.0` on Meta Seamless weights, `CPML` on Coqui XTTS-v2 weights, per-model Hugging Face / Civitai cards). Always read [docs/security-and-licensing.md](docs/security-and-licensing.md) before commercial deployment.
- **No copyrighted upstream source code is copied wholesale** into this library—only original guidance, short canonical integration patterns, and verified links.

---

## Contributing

Contributions that keep upstream versions, APIs, license notices, and checklists accurate are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
