<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-02-uiux.svg" alt="Skill 02 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/ui-ux-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/ui-ux/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 02 — UI/UX Planning Before Implementation

> **Category ID:** `02-ui-ux-planning`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 1 Official Agent Skills Reference Repo · 2 Community Agent Skill Packs  
> **Companion Checklist:** [ui-ux-quality-checklist.md](../evaluation/ui-ux-quality-checklist.md) · **Examples:** [examples/ui-ux/](../examples/ui-ux/)

---

## A. Category Overview

### Purpose
Prevent the single most common failure mode of AI coding agents: **jumping straight into code and producing generic, template-shaped "AI slop" interfaces.** This skill enforces a disciplined, human-approved **11-step UI/UX planning workflow** covering discovery, research, information architecture, user flows, design tokens, wireframes, high-fidelity concepts, and accessibility before a single line of production frontend code is written.

### Mandatory Golden Rule
> **NEVER start coding immediately when a user asks for a website, landing page, dashboard, or app UI.** Complete planning, wireframing/concept exploration, and obtain explicit user approval first.

### What the AI Agent Should Be Capable Of Doing
- Turning vague briefs into structured product intent, audience definitions, and measurable screen acceptance criteria.
- Producing information architecture (sitemaps, navigation hierarchies, route trees) and end-to-end user flows (happy path, empty, loading, error, edge states).
- Grounding every design decision in an existing repository's design system via a binding context file (e.g., `.claude/design-context.md`) or proposing cohesive, intentional design tokens (color roles, typography scale, spacing grid, radii, elevation, motion).
- Generating low-fidelity greyscale wireframes, clickable HTML/CSS prototypes, and multiple distinct high-fidelity visual variations *before* production integration.
- Writing concise, clear UX microcopy (navigation labels, empty states, form helpers, error recovery messages).
- Running structured design quality audits: visual hierarchy & rhythm, interaction-state contracts, anti-slop defect checks, responsive viewport verification, and WCAG 2.2 AA accessibility reviews.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | Product idea/brief, target users & goals, optional brand assets/screenshots/reference URLs, existing repository (if redesign/feature), target platform/breakpoints |
| **Output** | Project discovery summary, IA & user flow diagrams, design token spec (`DESIGN.md` or `.claude/design-context.md`), low-fi wireframe(s), clickable hi-fi prototype/variations, microcopy spec, accessibility/quality audit report, and **explicit user approval gate** before implementation |

### Important Limitations
- **No substitute for real user testing:** Agent-led heuristic audits catch layout, contrast, hierarchy, and state issues, but cannot replace usability testing with real target users.
- **Small community repos:** `thanhaq/interface-compass-skills` and `scanadi/design-skill` are newer MIT community packs (0★ each as of `2026-12-30`). Their workflows are strong and verified, though community maintenance should be monitored (see supplementary ecosystem note below).
- **Design artifacts ≠ production code:** Standalone HTML/CSS mockups explore UX decisions rapidly; final implementation must still integrate cleanly with the project's framework, security, and state architecture.

---

## B. Three GitHub Repositories

### 1. thanhaq / interface-compass-skills

1. **Repository name:** `thanhaq/interface-compass-skills` *(Classification: Community Agent Skill Pack — Portable Markdown Skills)*
2. **Original GitHub URL:** https://github.com/thanhaq/interface-compass-skills
3. **Main purpose:** Portable agent skills for deliberate, production-minded frontend design—guiding AI agents from rough product briefs and visual references through small design systems, motion/copy polish, UI audits, and release-readiness passes.
4. **Important features:**
   - **7 focused skills** indexed in `SKILL_INDEX.md`:
     1. `brief-to-interface` — product intent, composition mode, first-viewport strategy, acceptance checks
     2. `design-system-starter` — color roles, typography, spacing, radius, elevation, component contracts
     3. `reference-to-implementation` — safe translation of screenshots/mockups without copying protected assets
     4. `motion-and-interaction` — purposeful hover/press/page/scroll motion + reduced-motion rules
     5. `product-surface-copy` — concise button labels, empty states, errors, onboarding, UX microcopy
     6. `interface-quality-audit` — static UI heuristics + prioritized P1/P2 repair plans
     7. `shipshape-frontend` — final responsive, keyboard, focus, content-fit, and state-coverage pass
   - Built-in validator (`npm run validate`) checking skill frontmatter, install names, missing TODOs, and placeholder content.
   - CI validation workflow (`.github/workflows/validate.yml`), `examples/`, and `docs/showcase.md`.
5. **Technologies and frameworks:** Markdown (`SKILL.md`), Node.js/npm validation scripts (`package.json`, `scripts/`), Shell (`skill.sh`), Agent Skills specification.
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   # Install all 7 skills
   npx skills add https://github.com/thanhaq/interface-compass-skills

   # Or install a single skill
   npx skills add https://github.com/thanhaq/interface-compass-skills --skill "interface-quality-audit"
   ```
7. **API and integration information:**
   - Plain Markdown skills invoked inside compatible runners (Codex, Claude Code, Cursor, etc.), e.g.:
     - `Use $brief-to-interface to turn this idea into a first-screen UI direction: ...`
     - `Use $interface-quality-audit to review this React dashboard and return only P1/P2 issues...`
     - `Use $shipshape-frontend to run a final responsive, accessibility, content-fit, and state coverage pass...`
   - Repository validation command: `npm run validate`.
8. **Important folders and files:**
   - `skills/` (`brief-to-interface`, `design-system-starter`, `interface-quality-audit`, `motion-and-interaction`, `product-surface-copy`, `reference-to-implementation`, `shipshape-frontend`)
   - `SKILL_INDEX.md` (source of truth for skill catalog)
   - `docs/`, `examples/`, `scripts/`, `skill.sh`, `package.json`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`
9. **Best implementation examples:**
   - The architecture-studio proposal tracker example in `README.md` demonstrating how `brief-to-interface` produces Product Intent, Composition Mode, First Viewport layout, Design Direction, and testable Acceptance Checks before any coding begins.
   - Before/after showcase notes in `docs/showcase.md`.
10. **How an AI agent can use it:**
    - Activate **`brief-to-interface`** first on every new UI request.
    - Chain into **`design-system-starter`** → **`product-surface-copy`** → **`motion-and-interaction`** during planning and design.
    - Finish with **`interface-quality-audit`** and **`shipshape-frontend`** as objective release gates.
11. **Strengths and limitations:**
    - *Strengths:* Complete lifecycle coverage from rough brief to final QA, crystal-clear P1/P2 prioritization, ethical reference handling (never clones protected assets), MIT licensed, includes automated CI validation.
    - *Limitations:* Early-stage community repo (v0.1.0, 0★, last push `2026-07-22`); pairs best with interactive prototyping tools like `scanadi/design-skill` and richer anti-slop guides.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for personal, open-source, and commercial use with copyright notice retained.
13. **Documentation links:**
    - Repository: https://github.com/thanhaq/interface-compass-skills
    - Skill Index: https://github.com/thanhaq/interface-compass-skills/blob/main/SKILL_INDEX.md
    - Live Landing Page: https://thanhaq.github.io/interface-compass-skills/
    - Release v0.1.0: https://github.com/thanhaq/interface-compass-skills/releases/tag/v0.1.0

---

### 2. scanadi / design-skill

1. **Repository name:** `scanadi/design-skill` *(Classification: Community Agent Skill — Brand-Neutral Prototyping & Review Engine)*
2. **Original GitHub URL:** https://github.com/scanadi/design-skill
3. **Main purpose:** A brand-neutral, harness-independent design skill that builds standalone HTML/CSS/JS/SVG artifacts (low-fi wireframes, clickable prototypes, hi-fi variations, live-tweakable mockups) rooted in an existing project's real design system, followed by five structured design-review passes.
4. **Important features:**
   - **Auto-detecting Setup Wizard (`setup-wizard.md`):** Inspects framework, package manager, CSS framework (`tailwind-v4`, `tailwind-v3`, `css-vars`), fonts, icon library, dark-mode mechanism, and real components; writes `.claude/design-context.md` (with `## Rejects`, `## Signature patterns`, `## State contract`, `## Unresolved`).
   - **Full pre-implementation toolkit under `skills/design/`:**
     - `discovery-questions.md` — consolidated clarifying question round
     - `write-design-doc.md` — derives a design doc traceable to real source files
     - `wireframe.md` — low-fi, greyscale, disposable exploration
     - `make-a-prototype.md` — clickable prototype with real state/feedback
     - `make-tweakable.md` — in-page tweak panel persisted locally
     - `generate-variations.md` — 3+ options exploring substantive axes
   - **5 structured audit/fix passes:** `accessibility-audit.md` (WCAG AA), `ai-slop-check.md`, `hierarchy-rhythm-review.md`, `interaction-states-pass.md`, and `polish-pass.md` (runs the four reviews in parallel, degrading gracefully to sequential when subagents aren't available).
   - **CSS compiler helper:** `scripts/build-mockup-css.sh` compiles the real project stylesheet (`tailwind-v4`, `tailwind-v3`, or `css-vars`) directly into `design-mockups/`.
5. **Technologies and frameworks:** Markdown (`SKILL.md` + modular procedure files), Bash (`install.sh`, `build-mockup-css.sh`), HTML/CSS/JS/SVG, Tailwind v4/v3 CLI, optional Playwright/browser CLI + `python3 -m http.server`.
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   # Claude Code plugin marketplace
   /plugin marketplace add scanadi/design-skill
   /plugin install design@scanadi-design

   # Codex, Cursor, Gemini CLI, or any harness (project-local recommended)
   git clone https://github.com/scanadi/design-skill.git
   bash design-skill/install.sh /path/to/your/project

   # Or global install
   bash install.sh --global
   ```
7. **API and integration information:**
   - First-run trigger: *"run the design setup wizard"* → creates `.claude/design-context.md` binding file.
   - Update mode: *"re-run the design setup wizard"* → diffs detections and preserves human-authored prose (`Rejects`, `UX nuances`, `State contract`).
   - Serves mockups locally via `python3 -m http.server` for visual browser verification (avoids `file://` restrictions).
8. **Important folders and files:**
   - `install.sh`, `AGENTS.md`, `CLAUDE.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`
   - `skills/design/SKILL.md`, `setup-wizard.md`, `write-design-doc.md`, `design-principles.md`, `discovery-questions.md`
   - `skills/design/wireframe.md`, `make-a-prototype.md`, `make-tweakable.md`, `generate-variations.md`
   - `skills/design/accessibility-audit.md`, `ai-slop-check.md`, `hierarchy-rhythm-review.md`, `interaction-states-pass.md`, `polish-pass.md`
   - `skills/design/assets/design-context.template.md`, `skills/design/scripts/build-mockup-css.sh`
9. **Best implementation examples:**
   - Using `## Rejects` and `## State contract` in `.claude/design-context.md` so review passes enforce *your project's real design rules* instead of generic tips.
   - Building 3 substantive hi-fi variations in `design-mockups/` (gitignored) before writing a single React/Next.js component.
10. **How an AI agent can use it:**
    - Run the setup wizard before designing inside any *existing* codebase.
    - Never guess missing nav labels or domain terms—surface unknowns inside `## Unresolved`.
    - Run `wireframe.md` → `make-a-prototype.md` → `polish-pass.md` and present mockups for human sign-off before implementing production code.
11. **Strengths and limitations:**
    - *Strengths:* Exceptional anti-hallucination design ("never guess; log in `## Unresolved`"), real Tailwind v4/v3 CSS compilation, multi-reviewer polish pipeline, degrades cleanly on single-agent harnesses, MIT licensed.
    - *Limitations:* Early-stage community repo (0★, last push `2026-08-05`); explicitly states *"for exploring UI before it is built — does not ship production components"*.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — permissive for commercial and internal use.
13. **Documentation links:**
    - Repository: https://github.com/scanadi/design-skill
    - Cross-Harness Setup: https://github.com/scanadi/design-skill/blob/main/AGENTS.md
    - Core Skill: https://github.com/scanadi/design-skill/blob/main/skills/design/SKILL.md

---

### 3. anthropics / skills

1. **Repository name:** `anthropics/skills` *(Classification: Official Agent Skills Reference Repository)*
2. **Original GitHub URL:** https://github.com/anthropics/skills
3. **Main purpose:** Anthropic's official open-source repository implementing the **Agent Skills standard** (`agentskills.io`)—folders of `SKILL.md` instructions, scripts, and resources that agents load dynamically to perform specialized tasks repeatably.
4. **Important features:**
   - **19 official skills** verified in `skills/` including design-relevant skills:
     - `frontend-design` — distinctive, production-grade aesthetics preventing generic AI templates
     - `canvas-design`, `algorithmic-art`, `brand-guidelines`, `theme-factory`, `web-artifacts-builder`, `webapp-testing`
     - Document skills: `pptx`, `docx`, `pdf`, `xlsx`, `doc-coauthoring`
     - Engineering & agent skills: `mcp-builder`, `skill-creator`, `claude-api`, `academy-guide`, `discernment-nudge`, `internal-comms`, `slack-gif-creator`
   - Includes the official **`spec/`** (Agent Skills specification) and **`template/`** (minimal `SKILL.md` starter).
   - Progressive disclosure architecture: only YAML frontmatter (`name`, `description`) loads upfront; full instructions and scripts load dynamically on activation.
5. **Technologies and frameworks:** Markdown with YAML frontmatter (`SKILL.md`), Python scripts, Node.js/JS scripts, HTML/React/Tailwind artifacts (in `web-artifacts-builder`), Agent Skills specification (`agentskills.io`).
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   # Claude Code plugin marketplace
   /plugin marketplace add anthropics/skills

   # Direct plugin install
   /plugin install document-skills@anthropic-agent-skills
   /plugin install example-skills@anthropic-agent-skills
   ```
   Or copy individual skill directories under `skills/` into your agent's skills directory (or install via compatible CLI tools supporting `agentskills.io`).
7. **API and integration information:**
   - Minimum `SKILL.md` frontmatter contract:
     ```yaml
     ---
     name: my-skill-name
     description: A clear description of what this skill does and when to use it
     ---
     ```
   - Supported across Claude Code, Claude.ai, and the Claude API Skills endpoint (`https://docs.claude.com/en/api/skills-guide#creating-a-skill`).
8. **Important folders and files:**
   - `skills/` (19 self-contained skill folders)
   - `spec/` (Agent Skills specification)
   - `template/` (`SKILL.md` starter template)
   - `README.md`
9. **Best implementation examples:**
   - `skills/frontend-design/` for anti-slop visual identity and aesthetic commitment.
   - `skills/web-artifacts-builder/` for complex multi-component interactive UI prototypes.
   - `skills/webapp-testing/` for automated Playwright verification of built interfaces.
   - `skills/pptx/` (documented in detail in Skills 04 and 05).
10. **How an AI agent can use it:**
    - Use `anthropics/skills` both as **ready-to-load design & testing skills** (`frontend-design`, `brand-guidelines`, `theme-factory`, `webapp-testing`) and as the **architectural blueprint** for authoring new skills in this library (`spec/`, `template/`, `skill-creator`).
11. **Strengths and limitations:**
    - *Strengths:* Authoritative industry-standard reference (213,745★, active `2026-12-22`), clean progressive-disclosure design, Apache-2.0 licensed skills verified individually, covers both UI taste and automated testing.
    - *Limitations:* Root repository lacks a top-level `LICENSE` file (verify individual skill `LICENSE.txt` files — e.g., `frontend-design/LICENSE.txt` and `pptx/LICENSE.txt` are both `Apache-2.0`). README includes disclaimer that skills are provided for demonstration/educational patterns—always test before critical production use.
12. **Licence and commercial-use considerations:**
    - Verified individual skills (`skills/frontend-design/LICENSE.txt`, `skills/pptx/LICENSE.txt`) are **Apache License 2.0** (permissive, commercial use allowed with attribution/notice). Always check the `LICENSE.txt` inside any specific subfolder before copying or redistributing.
13. **Documentation links:**
    - Repository: https://github.com/anthropics/skills
    - Agent Skills Standard: https://agentskills.io
    - Engineering Blog: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
    - Skills API Quickstart: https://docs.claude.com/en/api/skills-guide#creating-a-skill

> **Supplementary Verified Ecosystem Note:** While the three repositories above satisfy this category's exact curated selection, two widely adopted open-source UI/UX skill repositories were also verified live during research on 2026-12-30 and serve as strong optional complements: `nextlevelbuilder/ui-ux-pro-max-skill` (176,532★, MIT — searchable design-system datasets) and `pbakaus/impeccable` (133,855★, Apache-2.0 — iterative `/critique`, `/polish`, `/audit` design direction commands).

---

## C. Agent Skill Instructions — The Mandatory 11-Step Planning Protocol

### 1. When to Activate This Skill
Activate whenever a user asks to design, redesign, build, mock up, improve, or audit any website, landing page, web app, dashboard, mobile interface, or component system.

### 2. Mandatory Pre-Implementation Sequence (NEVER Skip!)
The agent **MUST NOT** emit production React/Next.js/Vue/HTML app code until steps 1–10 are complete and approved:

1. **Understand the project** — Core goal, business model, scope, constraints, existing repo/stack.
2. **Identify target users** — Primary personas, roles, technical comfort, device mix, top jobs-to-be-done.
3. **Establish requirements** — Functional features, non-functional constraints (performance, WCAG 2.2 AA, i18n, dark mode), success metrics.
4. **Research design references** — Relevant domain patterns, visual benchmarks, competitor gaps (never copy protected brand assets).
5. **Create information architecture (IA)** — Sitemap, primary/secondary navigation, content hierarchy, URL/route structure.
6. **Plan user flows** — Step-by-step journeys including **happy path, empty states, loading states, error recovery, and permissions**.
7. **Establish design tokens** — Semantic color roles (60/30/10 visual balance, verified AA contrast), typography pairing & fluid type scale, 4px/8px spacing system, radii, elevation, border rules, motion timing/easing.
8. **Design wireframes** — Low-fidelity greyscale wireframes exploring layout structure, hierarchy, and responsive breakpoints (mobile-first: 375px → 768px → 1024px → 1440px).
9. **Create high-fidelity UI concepts** — Standalone clickable HTML/CSS prototypes or 2–3 substantive visual variations using real copy (no Lorem Ipsum!).
10. **Obtain explicit human approval** — Present design summary, rationale, trade-offs, and previews; collect feedback and finalize changes.
11. **Only then begin implementation** — Build production code strictly adhering to approved tokens, flows, and acceptance checks; verify visually in a browser and run accessibility/audit passes.

### 3. Professional Design Principles to Enforce
- **Visual Hierarchy:** One clear primary focal point per viewport; size/weight/contrast distinguish H1, H2, body, and metadata effortlessly.
- **Responsive Layouts:** Fluid CSS Grid/Flexbox, container queries where helpful, zero horizontal overflow across 320px–1920px.
- **Accessibility (WCAG 2.2 AA minimum):** Text contrast ≥ 4.5:1 (≥ 3:1 large text/UI controls), visible `:focus-visible` outlines, semantic landmarks & headings, keyboard-reachable interactive controls, touch targets ≥ 24×24px (prefer 44×44px on mobile), `prefers-reduced-motion` respected.
- **Typography:** Deliberate pairing (never mindless default stack), readable line measure (`60–75ch`), generous line-height (`1.5–1.65` body, `1.05–1.2` display), tabular numerals (`tabular-nums`) for data tables and metrics.
- **Spacing & Rhythm:** Consistent 4px/8px scale; breathing room communicates grouping (Law of Proximity) better than heavy nested borders.
- **Anti-Slop Discipline:** Avoid gratuitous purple/neon gradients, cloned 3-card icon grids, accent stripes on every card, placeholder copy, and fake stats.

### 4. Which Tools and Libraries to Select

| Phase | Primary Source | Action |
| --- | --- | --- |
| Discovery, IA, flows, acceptance checks | `interface-compass-skills` (`brief-to-interface`, `product-surface-copy`) | Turn raw brief into concrete direction |
| Token system & binding context | `scanadi/design-skill` (`setup-wizard.md`) + `design-system-starter` | Lock `.claude/design-context.md` / `DESIGN.md` |
| Wireframes, variations, clickable prototype | `scanadi/design-skill` (`wireframe.md`, `generate-variations.md`, `make-a-prototype.md`) | Validate UX before production coding |
| Aesthetic craft & visual identity | `anthropics/skills` (`frontend-design`, `brand-guidelines`, `theme-factory`) | Ensure distinctive, brand-fit visuals |
| Final QA & release gate | `interface-quality-audit`, `shipshape-frontend`, `scanadi/design-skill` 5 review passes, `webapp-testing` | Fix P1/P2 defects before handoff |

### 5. How to Handle Failures
- **Vague user brief:** Run *one consolidated* round of focused multiple-choice discovery questions (never 20 scattered questions).
- **Existing repo design conflict:** Report exact file path where conflict occurs and ask whether to align with the existing system or modernize it.
- **Browser preview unavailable:** Clearly state visual checks were skipped and provide structured static checklist + exact command (`python3 -m http.server`) for local verification.

### 6. When Human Approval Is Required
- **Mandatory Gate:** After Step 10 (IA + flows + design tokens + wireframes/hi-fi concepts) **before writing production implementation code**.
- Also require approval when overriding an existing brand design system, removing features, or introducing new paid fonts/icon libraries.

---

## D. Quality Standards

Full checklist: [evaluation/ui-ux-quality-checklist.md](../evaluation/ui-ux-quality-checklist.md)

- [ ] Discovery, personas, IA, user flows, tokens, wireframes, and hi-fi preview completed and **approved before coding**
- [ ] First viewport immediately communicates the product and primary action
- [ ] Cohesive palette with verified WCAG 2.2 AA contrast (light & dark if applicable)
- [ ] Deliberate typography hierarchy with readable measure and `tabular-nums` for data
- [ ] Every interactive element covers default, hover, focus-visible, active, disabled, loading, empty, and error states
- [ ] Responsive verified at mobile, tablet, laptop, and wide desktop without clipping or overflow
- [ ] Full keyboard navigation works logically with visible focus indicators
- [ ] Zero generic AI-slop tropes or Lorem Ipsum placeholder copy

---

## E. Practical Examples

### Example 1 — New SaaS Dashboard (Enforcing Planning Before Code)
**User prompt:** *"Build me a Next.js analytics dashboard for a boutique fitness studio."*

**Correct agent response (NO code written yet!):**
1. Ask one concise clarifying round (key metrics for owners vs. trainers? booking management included? dark/light preference? brand colors?).
2. Deliver brief summary (`brief-to-interface`): Product Intent, primary views (Overview, Class Schedule, Members, Revenue), first-viewport Command Center layout, acceptance checks.
3. Produce IA + user flow diagram + design token sheet (e.g., high-contrast slate/stone surfaces, single energetic accent, tabular numerals for KPIs).
4. Build standalone greyscale wireframe + clickable HTML hi-fi concept in `design-mockups/` (`scanadi/design-skill`).
5. Ask: *"Please review this wireframe/concept and approve or request edits before I scaffold the Next.js codebase."*

### Example 2 — Auditing an Existing React App
**User prompt:** *"Review our checkout page UI and tell me what to fix first."*

**Agent workflow:**
1. Run `interface-quality-audit` + `accessibility-audit.md` + `ai-slop-check.md`.
2. Return prioritized **P1 (blocking usability/a11y)** and **P2 (hierarchy/spacing/microcopy)** findings with exact file paths, screenshots (if browser available), and surgical patch recommendations.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="01-image-generation.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/ui-ux-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="03-web-animations.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
