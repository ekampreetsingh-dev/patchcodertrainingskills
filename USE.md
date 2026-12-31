<!-- anim-header:start -->
<p align="center">
  <img src="assets/docs-banner.svg" alt="USE.md — Installation & Usage Manual" width="100%"/>
</p>

<p align="center">
  <a href="README.md">🏠 Home</a> •
  <a href="AGENTS.md">📜 AGENTS.md</a> •
  <a href="rules/keyword-triggers.md">⚡ Keyword Triggers</a> •
  <a href="EXTRACTED_REPOS_INDEX.md">📦 Extracted Repos</a>
</p>

<img src="assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# How to Use Ultimate-AI-Agent-Skills (IDE & Agent Manual)

Modeled on the **NingX-EnggTeam** discovery format so **any AI agent or IDE** recognizes, routes, and enforces these 7 capabilities immediately — without stuffing 3,908 files into context.

---

## 1. How Auto-Recognition Works

| Layer | File / Folder | Role |
| --- | --- | --- |
| **Constitution** | [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) | Always-read cross-harness entry point and hard safety laws |
| **Trigger Map** | [`rules/keyword-triggers.md`](rules/keyword-triggers.md) · [`references/keyword-triggers.json`](references/keyword-triggers.json) | Maps prompt keywords (case-insensitive) → exact skill, checklist, and extracted folder |
| **Compact Skills** | `plugin/skills/*/SKILL.md` | `agentskills.io` YAML-frontmatter entry points for Claude Code / `npx skills` |
| **Full Playbooks** | `skills/01-*.md` – `skills/07-*.md` | Deep verified guidance, tool matrices, install snippets, and examples |
| **Specialist Roles** | `agents/*.md` | 7 single-lane role cards for multi-agent setups |
| **Workflows** | `commands/*.md` | 7 reusable slash-style workflow commands |
| **Extracted Source** | `01-high-quality-image-generation/` – `07-subtitles-autodubbing-user-choice/` | 30 extracted upstream entries (`3,908` files) retrieved **on demand** |
| **QA Gates** | `evaluation/*.md` | Mandatory post-task checklists |

---

## 2. Install — Claude Code

```text
/plugin marketplace add ekampreetsingh-dev/patchcodertrainingskills
/plugin install ultimate-ai-agent-skills@patchcoder-skills
```

Or test locally from a clone:

```bash
git clone https://github.com/ekampreetsingh-dev/patchcodertrainingskills.git
claude --plugin-dir ./patchcodertrainingskills
```

---

## 3. Install — Every Other IDE & Agent Harness

### Codex
Codex reads `AGENTS.md` automatically at repo root:
```bash
git clone https://github.com/ekampreetsingh-dev/patchcodertrainingskills.git
# Point Codex to this workspace, or copy AGENTS.md + rules/ + references/ into your project.
```

### Cursor / Windsurf / GitHub Copilot
1. Clone this repository alongside your workspace (or copy `AGENTS.md`, `rules/`, `references/`).
2. Add a rule pointing to `AGENTS.md` and `rules/keyword-triggers.md` in your IDE settings (`.cursor/rules/`, `.windsurfrules`, or `.github/copilot-instructions.md`).

### Google Antigravity / Gemini CLI
- Open this repo directly or copy `plugin/skills/*` into your global skills directory (`~/.gemini/antigravity/skills/` or `.agent/skills/` workspace folder).
- Keep `AGENTS.md` referenced in your project instructions.

### Custom Agents / LangGraph / CrewAI / RAG
1. Read [`references/keyword-triggers.json`](references/keyword-triggers.json) at startup to build your **intent router**.
2. On every prompt, inject **only** the matching `skills/0X-*.md` file (or `plugin/skills/*/SKILL.md`).
3. Enforce `rules/human-approval-gates.md` before executing privileged tool calls.
4. Score outputs against the `checklist` path listed in `keyword-triggers.json`.

---

## 4. First-Run Verification Prompts

Try these to confirm your agent routes properly:

| Prompt | Expected Behavior |
| --- | --- |
| *"Build me a SaaS dashboard website in Next.js"* | Loads `02-ui-ux-planning` — **stops and runs the 11-step plan/wireframe gate BEFORE writing code** |
| *"Add smooth GSAP ScrollTrigger + Lenis animations"* | Loads `03-web-animations` — enforces compositor-only transforms, `useGSAP`, and `prefers-reduced-motion` |
| *"Add Razorpay checkout & webhook handler in FastAPI"* | Loads `06-payment-gateway-integration` — uses raw-body HMAC verification, env vars, idempotency, and flags human confirmation |
| *"Dub my English tutorial video into Spanish and Hindi"* | Loads `07-subtitles-and-auto-dubbing` — initiates the 12-step user-controlled flow and flags `CC-BY-NC-4.0`/`CPML` non-commercial weight licenses |
| *"Generate a 10-slide executive pitch deck in PptxGenJS"* | Loads `05-advanced-presentation-generation` — plans story + palette, avoids `pptxgenjs` corruption footguns, runs `validate.py` + visual QA |

<!-- anim-footer:start -->
<img src="assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
