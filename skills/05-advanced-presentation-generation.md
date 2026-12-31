<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-05-advanced-ppt.svg" alt="Skill 05 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/presentation-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/presentations/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 05 — Advanced Presentation Generation

> **Category ID:** `05-advanced-presentation-generation`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 1 JavaScript/TypeScript PPTX Library · 1 Official Agent Skill *(shared subfolder also referenced in Skill 04)* · 1 Developer Markdown Presentation Framework  
> **Companion Checklist:** [presentation-quality-checklist.md](../evaluation/presentation-quality-checklist.md) · **Examples:** [examples/presentations/](../examples/presentations/)

---

## A. Category Overview

### Purpose
Elevate AI-generated presentations from "generic bullet-list dumps" to **agency-grade, story-driven, visually cohesive slide decks**—combining native declarative `.pptx` engineering (**`gitbrent/PptxGenJS`**), production structured-deck design rules and theme injection (**`anthropics/skills/tree/main/skills/pptx`**), and modern interactive Markdown/Vue web decks with PPTX export (**`slidevjs/slidev`**).

### What the AI Agent Should Be Capable Of Doing
- **Presentation storytelling:** Applying pyramid principle / executive summary flows, one message per slide, clear narrative arcs (context → evidence → insight → action), and sizing live decks (~1.5–2 min per slide).
- **Slide hierarchy & visual consistency:** Enforcing a 60–70% dominant color balance, repeating one subtle visual motif, maintaining fixed title anchors, and varying slide layouts across consecutive slides.
- **Professional layouts:** Two-column narratives, icon-and-text rows, 2×2 / 2×3 grids, half-bleed photography with overlays, large stat callouts (60–72pt), comparison columns, and numbered timelines.
- **Charts & infographics:** Native editable PowerPoint charts (bar, column, line, pie, combo with dual axes), custom styled tables, high-DPI rasterized icons, and clean diagrams for chart types PowerPoint lacks natively (e.g., Sankey, chord, network).
- **Animations where supported:** Rich step-by-step clicks, magic-move transitions, and interactive embeds in **Slidev** web presentations; restrained purposeful slide transitions where exporting to `.pptx`.
- **Speaker notes & template systems:** Proper `slide.addNotes()` / Slidev presenter notes, reusable `defineSlideMaster()` layouts, OOXML theme colors (`apply_theme.js`), and section organization.
- **Slide rendering & visual inspection:** Automated validation (`validate.py`), LibreOffice PDF conversion, and inspecting full-resolution slide renders to eliminate overlaps, clipped text, and low contrast.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | Topic/narrative brief, raw data/metrics/charts, target audience (board, investor, conference, workshop), delivery mode (live talk vs. offline pre-read), brand colors/fonts, required format (editable `.pptx`, interactive web deck, or PDF) |
| **Output** | Professionally designed `.pptx` (validated + visually QA'd) or Slidev project (plus optional `--format pptx` / `pptx-editable` export), reproducible generator code, speaker notes, and QA summary |

### Important Limitations
- **PowerPoint XML footguns:** Native `.pptx` libraries have strict OOXML constraints (hex format, option mutation, axis declarations, font substitution)—ignoring them silently corrupts files.
- **Animations don't survive image-based export:** `slidev export --format pptx` flattens slides into images (preserving speaker notes); `--format pptx-editable` reconstructs DOM shapes/text boxes but complex CSS/Vue animations remain web-only.
- **Shared official reference:** `anthropics/skills/tree/main/skills/pptx` is intentionally listed in both **Skill 04** (Python/OOXML tooling) and **Skill 05** (advanced `PptxGenJS` design rules, structured theming, and QA).

---

## B. Three GitHub Repositories

### 1. gitbrent / PptxGenJS

1. **Repository name:** `gitbrent/PptxGenJS` *(Classification: Core JavaScript/TypeScript Library)*
2. **Original GitHub URL:** https://github.com/gitbrent/PptxGenJS
3. **Main purpose:** Feature-rich JavaScript/TypeScript library for creating native Microsoft PowerPoint (`.pptx`) presentations from Node.js, browsers, and serverless runtimes with full TypeScript types.
4. **Important features:**
   - Fluent declarative API for slides, shapes, text boxes, formatted runs, tables (with `autoPage`!), images, video/audio embeds, speaker notes, and **native editable charts** (including combo charts).
   - Built-in layout definitions (`LAYOUT_16x9` = 10"×5.625", `LAYOUT_WIDE` = 13.3"×7.5", `LAYOUT_4x3`, custom sizes).
   - `defineSlideMaster()` for defining reusable slide layouts with named placeholders, footers, logos, and slide numbers.
   - Section management (`addSection()`), presentation metadata (`title`, `author`, `subject`, `company`), and clean TypeScript definitions (`types/`).
   - Works in both **Node.js** (`pres.writeFile()`) and **browser** downloads.
5. **Technologies and frameworks:** TypeScript, JavaScript, Node.js, Rollup, Gulp, OOXML (`.pptx`), npm/Yarn.
6. **Installation instructions:**
   ```bash
   npm install pptxgenjs
   # or
   yarn add pptxgenjs
   ```
7. **API and integration information:**
   ```javascript
   import PptxGenJS from "pptxgenjs";

   const pres = new PptxGenJS();
   pres.layout = "LAYOUT_WIDE"; // 13.3" × 7.5" (default LAYOUT_16x9 is 10" × 5.625"!)
   pres.title = "Product Strategy 2027";
   pres.author = "Strategy Team";

   const slide = pres.addSlide();
   slide.background = { color: "0F172A" }; // Never use "#" or 8-digit hex!
   slide.addText("Product Strategy 2027", {
     x: 0.8, y: 2.2, w: 11.7, h: 1.2,
     fontSize: 44, bold: true, color: "F8FAFC",
     isTextBox: true, // ensures screen readers announce as text box, not graphic
   });
   slide.addNotes("Open with the three strategic bets driving 2027 growth.");

   await pres.writeFile({ fileName: "strategy-2027.pptx" });
   ```
8. **Important folders and files:**
   - `src/` (library implementation), `dist/` (built bundles), `types/` (TypeScript declarations)
   - `demos/` (comprehensive example decks covering charts, tables, masters, images)
   - `docs` (published via GitHub Pages), `tools/`, `libs/`
   - `package.json`, `tsconfig.json`, `rollup.config.mjs`, `CHANGELOG.md`, `TESTING.md`, `LICENSE`
9. **Best implementation examples:**
   - Official demo scripts in `demos/` showcasing native charts, auto-paged tables, and slide masters.
   - Structured-deck pattern (theme → `SchemeColor` → sections → `defineSlideMaster()` layouts → named placeholders → `applyTheme()`) documented in `anthropics/skills/skills/pptx`.
10. **How an AI agent can use it:**
    - Use **`PptxGenJS`** as the **#1 engine for net-new, high-design `.pptx` generation** in Node.js/TypeScript workflows—declarative layout coordinates, rich table/chart options, and crisp TypeScript safety make it significantly faster to author styled decks than raw XML or imperative `python-pptx` calls.
    - Always pair with `apply_theme.js` + `validate.py` from `anthropics/skills/skills/pptx`!
11. **Strengths and limitations:**
    - *Strengths:* Best declarative API for creating polished native `.pptx` from scratch, works in browser & Node.js, MIT licensed, 6,530★, solid demos and docs (last push `2025-11-28`, default branch `master`).
    - *Limitations:* **Cannot edit/parse existing `.pptx` files** (use `python-pptx` or OOXML unpack/repack for edits); mutates option objects in place; lacks native gradient fills; cannot write full OOXML theme color palettes without post-processing (`apply_theme.js`).
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for commercial, SaaS, internal, and closed-source applications with notice preserved.
13. **Documentation links:**
    - Repository: https://github.com/gitbrent/PptxGenJS
    - Official Docs & API: https://gitbrent.github.io/PptxGenJS/
    - npm Package: https://www.npmjs.com/package/pptxgenjs

---

### 2. anthropics / skills — `skills/pptx` *(Structured Design & `PptxGenJS` Craft Focus)*

1. **Repository name:** `anthropics/skills/tree/main/skills/pptx` *(Classification: Official Agent Skill — Shared Reference)*
   > *Transparency Note:* Same official Apache-2.0 subfolder referenced in Skill 04. Here we highlight its **advanced `PptxGenJS` gotchas, structured deck theming (`apply_theme.js`), visual design rules, and anti-slop presentation standards**.
2. **Original GitHub URL:** https://github.com/anthropics/skills/tree/main/skills/pptx
3. **Main purpose:** Battle-tested reference specification encoding exact `pptxgenjs` bug workarounds, structured theme injection, typography/palette design systems, anti-slop rules, and visual QA loops for AI-generated decks.
4. **Important features (Design & `PptxGenJS` subset verified in `SKILL.md`):**
   - **Critical `pptxgenjs` footguns prevented:**
     - Default `LAYOUT_16x9` is **10" × 5.625"**, NOT 13.3"×7.5" (`LAYOUT_WIDE`).
     - Hex colors: **never `#`**, **never 8-digit alpha hex** (corrupts file!). Use `transparency: 0-100` on fills/images and `opacity: 0.0-1.0` on shadows.
     - **Option mutation trap:** `pptxgenjs` mutates option objects in place to EMU—never reuse one `shadow`/options object across two `add*` calls!
     - Shadow `offset` must be `≥ 0` (use `angle: 270` for upward shadows).
     - Use `charSpacing` (NOT `letterSpacing`, which is silently ignored).
     - Use `bullet: true` (never literal `•`), `breakLine: true` on all items except last, `paraSpaceAfter` instead of `lineSpacing`.
     - Stacked bar/column `dataLabelPosition`: only `ctr`, `inEnd`, or `inBase` (**`outEnd` corrupts the file!**).
     - Combo charts using secondary axes **must declare both `valAxes` and `catAxes` (two entries each)** or PowerPoint discards the chart!
     - Every non-placeholder `addText` needs `isTextBox: true` for screen-reader accessibility.
     - Escape `&` as `&amp;` in `pres.company` and `defineSlideMaster()` `title`/`masterName`.
   - **`scripts/apply_theme.js`:** Writes custom `THEME` colors/name directly into the `.pptx` theme XML after `pres.writeFile()`, unlocking real `pres.SchemeColor` support!
   - **Structured Deck Architecture:** Theme first → `pres.SchemeColor` everywhere → `addSection()` → one `defineSlideMaster()` layout per frame → fill by named placeholder → `applyTheme()`.
   - **Anti-Slop Presentation Rules:** Banned accent lines under titles, banned decorative edge stripes/sidebars, banned default beige backgrounds, banned text-only bullet walls, mandatory ≥0.5" margins, 36–44pt titles / 14–16pt body / 10–12pt captions, safe-list fonts (`Arial`, `Calibri`, `Cambria`, `Times New Roman`, `Courier New`, `Bookman Old Style`, `Century Schoolbook`; never default to `Aptos`).
   - **10 Curated Topic-Matched Palettes** (e.g., *Midnight Executive*, *Forest & Moss*, *Warm Terracotta*, *Teal Trust*, *Charcoal Minimal*, *Cherry Bold*).
5. **Technologies and frameworks:** Node.js (`apply_theme.js`), `pptxgenjs`, `react-icons` + `sharp` (for crisp ≥256px rasterized icons), Python QA scripts (`validate.py`, `soffice.py`), Markdown (`SKILL.md`).
6. **Installation instructions:**
   ```bash
   npx skills add https://github.com/anthropics/skills --skill pptx
   ```
   Theme helper invocation:
   ```bash
   node scripts/apply_theme.js deck.pptx theme.json
   ```
7. **API and integration information:**
   ```javascript
   const { applyTheme } = require("<pptx-skill-dir>/scripts/apply_theme.js");
   await pres.writeFile({ fileName: "deck.pptx" });
   await applyTheme("deck.pptx", THEME);
   ```
   Followed by `python scripts/office/validate.py deck.pptx` and LibreOffice visual rendering.
8. **Important folders and files:**
   - `skills/pptx/SKILL.md`
   - `skills/pptx/scripts/apply_theme.js`
   - `skills/pptx/scripts/office/validate.py` & `soffice.py`
   - `skills/pptx/LICENSE.txt` (`Apache-2.0`)
9. **Best implementation examples:**
   - Pairing **Cambria** (serif heading) + **Calibri** (sans body) for zero-risk LibreOffice overflow checks with distinct editorial hierarchy.
   - Using `react-icons` → `ReactDOMServer.renderToStaticMarkup` → `sharp` PNG (≥256px) → `addImage({ data: "image/png;base64," + buf.toString("base64") })` for crisp vector-sourced slide icons.
10. **How an AI agent can use it:**
    - Treat `skills/pptx/SKILL.md` as the **mandatory preflight checklist and design constitution** before generating any `PptxGenJS` deck.
11. **Strengths and limitations:**
    - *Strengths:* Prevents catastrophic file-corruption bugs, encodes real visual design taste, Apache-2.0 licensed, actively maintained (`2026-12-22`).
    - *Limitations:* LibreOffice font substitution still differs for non-safe-list fonts (e.g., Georgia, Garamond, Consolas)—allow ~10% extra container slack if requested.
12. **Licence and commercial-use considerations:**
    - **`Apache-2.0`** (verified in `skills/pptx/LICENSE.txt`).
13. **Documentation links:**
    - Skill Folder: https://github.com/anthropics/skills/tree/main/skills/pptx
    - SKILL.md: https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md

---

### 3. slidevjs / slidev

1. **Repository name:** `slidevjs/slidev` *(Classification: Presentation Framework — Markdown + Vue + Web Tech)*
2. **Original GitHub URL:** https://github.com/slidevjs/slidev
3. **Main purpose:** Developer-focused, Markdown-based presentation framework powered by Vite and Vue 3—supporting live code execution, interactive components, smooth animations, Mermaid/LaTeX/Shiki syntax highlighting, presenter mode, and export to PDF, PNG, and **PowerPoint (`.pptx`)**.
4. **Important features:**
   - **Plain-text Markdown authoring (`slides.md`):** Version-controllable in Git with YAML frontmatter themes, layouts, and transitions.
   - **Rich animations & storytelling:** `v-click` progressive reveals, `v-motion` (powered by Motion/Vue), and **magic-move** code transitions.
   - **Developer & infographic power:** Built-in Shiki syntax highlighting, Monaco live editor, Mermaid diagrams, KaTeX math, UnoCSS/Tailwind styling, and reusable Vue layouts/themes.
   - **Dual PPTX export modes** (via Playwright Chromium):
     - `slidev export --format pptx` — high-fidelity image slides preserving **speaker notes** per slide.
     - `slidev export --format pptx-editable` — measures rendered DOM and reconstructs native editable PowerPoint shapes & selectable text boxes where possible!
   - **Built-in `.claude-plugin/`** in repository root.
5. **Technologies and frameworks:** TypeScript, Vue 3, Vite, UnoCSS, Markdown, Playwright Chromium (for exports), Shiki, Mermaid, KaTeX, pnpm.
6. **Installation instructions:** *(verified directly from official docs; Node.js ≥ 22.22.0 recommended)*
   ```bash
   npm init slidev
   # or: pnpm init slidev / yarn init slidev

   # Run local dev server
   npm run dev

   # Required for PDF / PPTX exports
   pnpm add -D playwright-chromium
   # or: npx playwright install chromium
   ```
7. **API and integration information:**
   ```bash
   # Image-based PPTX (pixel-perfect visuals + speaker notes)
   slidev export --format pptx

   # Editable PPTX (native shapes & selectable text reconstruction)
   slidev export --format pptx-editable

   # PDF / PNG export
   slidev export --format pdf
   slidev export --format png
   ```
8. **Important folders and files:**
   - `packages/` (Slidev CLI, client, parser, themes, types)
   - `docs/`, `demo/`, `e2e/`, `assets/`, `scripts/`, `skills/` (if present via `.claude-plugin/`)
   - `package.json`, `pnpm-workspace.yaml`, `README.md`, `LICENSE`
9. **Best implementation examples:**
   - Conference talks, architecture reviews, and interactive product demos authored in Git-tracked `slides.md` with Mermaid diagrams, `v-click` pacing, and presenter notes.
   - Exporting `--format pptx` when stakeholders demand a `.pptx` wrapper around pixel-perfect HTML/CSS infographics.
10. **How an AI agent can use it:**
    - Prefer **Slidev** for **technical talks, developer keynotes, live code demos, Git-reviewed decks, and ultra-modern visual layouts** where CSS Grid, custom typography, web fonts, and Mermaid/KaTeX outperform PowerPoint's native engine.
    - Note clearly to users whether they will receive the live web deck, image-based `.pptx`, or experimental `pptx-editable`.
11. **Strengths and limitations:**
    - *Strengths:* Unmatched developer UX and web-grade visual polish, massive active community (50,002★, pushed `2026-12-29`, default branch `main`), MIT licensed, supports editable PPTX export.
    - *Limitations:* Requires Node.js + Playwright Chromium for exports; `pptx-editable` is DOM-measured reconstruction (complex overlapping CSS/animations may still need manual touch-up in PowerPoint).
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — permissive for personal, corporate, and commercial presentations.
13. **Documentation links:**
    - Repository: https://github.com/slidevjs/slidev
    - Official Website & Docs: https://sli.dev/
    - Export Guide: https://sli.dev/guide/exporting

---

## C. Agent Skill Instructions

### 1. When to Activate This Skill
Activate when the user wants a pitch deck, board presentation, keynote, investor deck, visual storytelling report, custom-designed `.pptx`, or interactive Slidev web deck.

### 2. How to Understand User Requirements
Confirm:
- **Purpose:** Decision, consensus, pitch/fundraise, education, keynote, or executive update?
- **Consumption mode:** Live narrated talk (minimal text, bold visuals) vs. offline pre-read (self-contained prose, clear callouts)?
- **Audience & slide budget:** ~1.5–2 minutes per slide for live talks.
- **Format requirement:** Strictly editable PowerPoint (`.pptx`) vs. web/PDF/Slidev?
- **Brand identity:** Existing colors, fonts, logos, or template?

### 3. How to Plan the Task
1. Write a **pyramid-structured outline**: lead with the main takeaway, preview sections, deliver evidence slides (1 core claim per slide), end with concrete next steps.
2. Assign a **specific layout pattern to every slide**—never use the same layout twice in a row.
3. Choose a **domain-matched color palette** (1 dominant 60–70%, 1–2 supporting, 1 crisp accent) and **one repeating visual motif** (e.g., rounded image frames or circular icon badges—*never* edge stripes/underlines!).
4. Choose typography pairing (safe-list fonts for `.pptx` reliability) and minimum sizes (Title 36–44pt, Section 20–24pt, Body 14–16pt, Captions 10–12pt).
5. Build every new `PptxGenJS` deck as a **structured deck** (theme → `SchemeColor` → sections → `defineSlideMaster()` → `applyTheme()`).

### 4. Which Tools and Libraries to Select

| Use Case | Primary Engine | Why |
| --- | --- | --- |
| High-polish editable `.pptx` from scratch | `PptxGenJS` + `skills/pptx` (`apply_theme.js`, `validate.py`) | Declarative layouts, full control, native charts/tables |
| Editing/filling an existing brand `.pptx`/`.potx` | `skills/pptx` OOXML scripts / `python-pptx` (Skill 04) | Preserves master templates without corruption |
| Technical/dev keynote, live code, Mermaid, web-grade layout | `slidevjs/slidev` | Markdown + Vue + CSS + optional `--format pptx` / `pptx-editable` |

### 5. How to Execute the Workflow
1. Lock palette, fonts, layout list, and slide-by-slide claims before coding.
2. Generate native charts (`addChart()`), styled tables, high-DPI icons (`≥256px` PNG), and concise speaker notes (`addNotes()`).
3. Apply theme (`applyTheme()`), run `validate.py`, fix any warnings/errors in the generator script (never hand-patch final ZIP unless editing a template).
4. Render every slide via LibreOffice (`soffice.py`) → PDF → PNG and **visually inspect every single slide**.
5. Fix overflow, collisions, drift, alignment, or contrast issues; re-render changed slides and verify.

### 6. How to Validate the Result
Apply [evaluation/presentation-quality-checklist.md](../evaluation/presentation-quality-checklist.md) covering storytelling, visual hierarchy, typography floor (≥14pt body), native charts, speaker notes, structural validation (`validate.py`), and rendered visual QA.

### 7. How to Handle Failures
- **PowerPoint reports corrupt file:** Check hex colors (no `#`, no 8-digit), negative shadow offset, `outEnd` on stacked bars, missing `catAxes` on combo charts, unescaped `&` in `company`/`masterName`, or modified `<p:presentation>` element order.
- **Text overflow in LibreOffice preview:** Cut words, widen container, or split the slide—never shrink body text below 14pt!
- **Slidev export fails:** Verify Playwright Chromium is installed (`npx playwright install chromium`) and Node.js version meets requirements.

### 8. When Human Approval Is Required
- Before locking final brand colors/narrative claims for executive, investor, or client-facing decks.
- Before substituting unverified financial/metric placeholders (never invent numbers!).
- Before switching a requested editable `.pptx` deliverable to an image-flattened export.

---

## D. Quality Standards

- [ ] One clear core message per slide; action-oriented slide titles without trailing periods
- [ ] Cohesive domain-matched palette (no lazy blue default, no beige fallback, no edge stripes/title underlines)
- [ ] Varied visual layouts across slides—zero walls of plain bullets
- [ ] Body text ≥ 14pt, captions ≥ 10pt, left-aligned body prose, safe-list fonts for `.pptx`
- [ ] Native editable charts with consistent axis/label styling and quiet gridlines
- [ ] Concise speaker notes stored in presenter notes (never hidden on canvas)
- [ ] Zero schema/validation errors (`validate.py`) and zero visual overlaps in rendered PNG QA

---

## E. Practical Examples

### Example 1 — Series A Investor Pitch Deck (`PptxGenJS` + `skills/pptx`)
**User prompt:** *"Create a 10-slide Series A pitch deck for an AI supply-chain logistics startup using a confident dark/light sandwich theme."*

**Agent workflow:**
1. Structure narrative: Dark Title → Problem (big stat callouts) → Solution (2-col visual) → Product Workflow (numbered timeline) → Market → Business Model → Traction (native column/line chart) → Competition (comparison table) → Team → Dark Closing/Ask.
2. Define *Charcoal Minimal / Teal Trust* custom `THEME`, `defineSlideMaster()` layouts (Dark Title, Light Content, Divider), named placeholders, `pres.SchemeColor`.
3. Build generator script respecting all `pptxgenjs` gotchas → call `applyTheme()` → run `validate.py` → render PDF/PNG via `soffice.py` → visually inspect all 10 slides → polish spacing and deliver.

### Example 2 — Engineering Architecture Talk (`Slidev`)
**User prompt:** *"Build a 12-slide conference talk on zero-downtime Postgres migrations with animated code diffs and speaker notes, plus a PPTX backup."*

**Agent workflow:**
1. Author `slides.md` with Shiki magic-move code blocks, Mermaid migration diagram, `v-click` pacing, and presenter notes in HTML comments (`<!-- ... -->`).
2. Preview locally with `npm run dev` and export backup via `slidev export --format pptx` (preserving notes).

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="04-python-ppt-generation.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/presentation-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="06-payment-gateway-integration.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
