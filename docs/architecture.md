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

<p align="center">
  <img src="../assets/architecture-flow.svg" alt="Animated Progressive Disclosure Pipeline" width="100%"/>
</p>
<!-- anim-header:end -->

# System Architecture — Ultimate-AI-Agent-Skills

## Design Philosophy

An advanced multi-capability AI agent fails when it loads too much stale, unstructured context upfront. **Ultimate-AI-Agent-Skills** uses a **4-layer progressive-disclosure architecture**:

1. **Routing Layer (Lightweight Index):** Holds only short skill names and trigger descriptions (~50–100 tokens per skill).
2. **Skill Playbook Layer (`skills/01-*.md` – `07-*.md`):** Loaded *on demand* once a task matches a domain. Contains architecture decisions, library selection matrices, verified API patterns, mandatory workflows, and human-approval gates.
3. **Execution & Tooling Layer (`examples/`, MCP Servers, CLIs, SDKs, RAG):** Provides exact templates, tool calls, live documentation retrieval, or MCP integrations (e.g., Razorpay MCP Server, `comfy-agent-tools` CLIs, Playwright visual inspection).
4. **Verification & Governance Layer (`evaluation/`, `docs/security-and-licensing.md`):** Runs objective checklists, schema validators (`validate.py`), webhook signature tests, reduced-motion checks, visual QA renders, and license/consent gates *before* responding to the user.

---

## Architecture Diagram

```mermaid
flowchart TD
    U["User Request"] --> R["Intent Router & Risk Classifier"]
    R -->|"Select 1-2 matching skills"| S["Skill Loader (skills/01..07.md)"]
    S --> G{"Planning / Approval Gate?"}
    G -->|"UI/UX Plan / Costs / Payments / Voice"| H["Human Confirmation Checkpoint"]
    H -->|"Approved"| E["Execution Layer"]
    G -->|"Safe Read / Local Draft"| E

    subgraph E["Execution Layer"]
        T1["Local CLIs / Python / Node SDKs"]
        T2["MCP Servers (e.g. Razorpay MCP)"]
        T3["RAG / Live Docs Lookup"]
        T4["Reference Examples (examples/)"]
    end

    E --> Q["Quality & Security Verification (evaluation/*.md)"]
    Q -->|"Pass"| O["Final Deliverable + Metadata / License Note"]
    Q -->|"Fail"| F["Fix Loop / Escalate to User"]
    F --> E
```

---

## Multi-Skill Composition Patterns

Real-world projects routinely chain two or more skills sequentially:

- **Launch Website Pipeline:** `02-ui-ux-planning` (11-step plan + approval) → `01-image-generation` (custom hero photography) → `03-web-animations` (Motion + GSAP + optional Lenis) → `06-payment-gateway-integration` (Stripe/Razorpay checkout + verified webhooks).
- **Executive Data Story Pipeline:** `04-python-ppt-generation` (data extraction + `python-pptx` / `nbconvert`) → `05-advanced-presentation-generation` (`PptxGenJS` polished layout + `apply_theme.js` + `validate.py` + LibreOffice visual QA).
- **Global Course Localization Pipeline:** `01-image-generation` (localized thumbnails) → `07-subtitles-and-auto-dubbing` (12-step user-controlled dubbing + subtitles) → `06-payment-gateway-integration` (regional pricing checkout).

---

## Context-Window Discipline

| Layer | Loaded When | Approximate Budget |
| --- | --- | --- |
| Skill Metadata / Triggers | Always (system prompt or tool registry) | Very small (~300–600 tokens total for all 7) |
| Active Category Guide (`skills/0X-*.md`) | Task matches category | Moderate (~2–4k tokens) |
| Upstream Docs / Specific Sub-skill (`SKILL.md`) | Only for the exact library/API chosen | On demand via RAG / targeted read |
| Full Evaluation Checklist (`evaluation/*.md`) | Right before finalizing output | Small (~500–1,000 tokens) |

Never concatenate all 7 category files or vendor entire third-party repositories into every prompt.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
