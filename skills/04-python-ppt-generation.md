<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-04-python-ppt.svg" alt="Skill 04 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/presentation-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/presentations/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 04 — Python PowerPoint Generation

> **Category ID:** `04-python-ppt-generation`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 1 Core Python Library · 1 Official Agent Skill *(shared subfolder also referenced in Skill 05)* · 1 Notebook-to-Slides Converter Framework  
> **Companion Checklist:** [presentation-quality-checklist.md](../evaluation/presentation-quality-checklist.md) · **Examples:** [examples/presentations/](../examples/presentations/)

---

## A. Category Overview

### Purpose
Equip an AI agent to programmatically generate, inspect, update, template-populate, and validate presentations from Python—covering native Open XML `.pptx` automation (**`python-pptx`**), production OOXML editing/validation scripts (**`anthropics/skills/tree/main/skills/pptx`**), and reproducible data-science notebook slide decks (**`jupyter/nbconvert`**).

### What the AI Agent Should Be Capable Of Doing
- Creating `.pptx` decks from scratch or from corporate `.pptx`/`.potx` templates using **`python-pptx`**.
- Placing and aligning text boxes, runs, images, shapes, tables, and **native editable charts** on a disciplined grid with explicit margins and zero overlap.
- Preserving formatting when editing existing slides (modifying `run.text` rather than overwriting `text_frame.text`).
- Automating slide duplication, reordering, orphaned-part cleanup, text extraction, thumbnail grids, and OOXML schema validation using the Python helper scripts from `anthropics/skills/skills/pptx`.
- Converting live analytical Jupyter Notebooks (`.ipynb`) into reproducible **Reveal.js HTML slides** via `jupyter nbconvert --to slides`.
- Validating generated `.pptx` files structurally (`validate.py`) and visually (LibreOffice PDF → image inspection) before delivery.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | Structured outline/data (CSV, JSON, pandas DataFrame, Markdown, `.ipynb` notebook), optional brand `.pptx`/`.potx` template, target audience & slide count, chart/table specs |
| **Output** | Validated `.pptx` deck (or Reveal.js `.html` slides for `nbconvert`), reproducible generator Python script, optional speaker notes, extracted markdown text summary, and visual QA thumbnails |

### Important Limitations
- **`python-pptx` cannot natively duplicate slides** or parse vector SVG/EMF template art via `add_picture` (raises `UnidentifiedImageError`). Use OOXML helper scripts (`add_slide.py`) or rasterize icons to PNG first!
- **`python-pptx` release cadence is slow:** Last push to `scanny/python-pptx` was `2024-08-07`, though the library remains rock-solid and industry standard for Open XML generation.
- **No Microsoft PowerPoint runtime needed, but LibreOffice is needed for visual PDF/image QA:** Font substitution in LibreOffice can differ from desktop Office; stick to metric-safe fonts when automated overflow checking matters.
- **Shared official reference:** `anthropics/skills/tree/main/skills/pptx` is intentionally listed in both **Skill 04** (Python/OOXML tooling & validation focus) and **Skill 05** (advanced `PptxGenJS` design & storytelling focus) per the repository specification.

---

## B. Three GitHub Repositories

### 1. scanny / python-pptx

1. **Repository name:** `scanny/python-pptx` *(Classification: Core Python Library)*
2. **Original GitHub URL:** https://github.com/scanny/python-pptx
3. **Main purpose:** Pure-Python library for creating, reading, and updating Microsoft PowerPoint (`.pptx`) Open XML files without requiring Microsoft PowerPoint or any office suite.
4. **Important features:**
   - Full slide, slide layout, placeholder, autoshape, connector, picture, table, text frame, paragraph, and run APIs.
   - Native editable PowerPoint charts (column, bar, line, pie, scatter, bubble, doughnut, area, radar) backed by embedded Excel workbooks via `XlsxWriter`.
   - Reads and updates existing `.pptx` templates while keeping masters, layouts, and themes intact.
   - Speaker notes access (`slide.notes_slide.notes_text_frame`).
   - Built on `lxml` for low-level OOXML extension when high-level helpers don't cover an XML element.
5. **Technologies and frameworks:** Python (`>= 3.8`), `lxml`, `Pillow`, `XlsxWriter`, `typing_extensions`, OOXML (ECMA-376 / ISO/IEC 29500).
6. **Installation instructions:**
   ```bash
   pip install python-pptx
   ```
7. **API and integration information:**
   ```python
   from pptx import Presentation
   from pptx.util import Inches, Pt

   prs = Presentation()  # optionally pass "template.pptx"
   prs.slide_width = Inches(13.333)
   prs.slide_height = Inches(7.5)

   slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
   tx_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.6), Inches(11.9), Inches(1.0))
   tf = tx_box.text_frame
   tf.word_wrap = True
   p = tf.paragraphs[0]
   run = p.add_run()
   run.text = "Quarterly Operational Review"
   run.font.size = Pt(36)
   run.font.bold = True

   prs.save("review.pptx")
   ```
   *(Verified standard `python-pptx` API. Remember: when editing existing template text, mutate `run.text`, never `text_frame.text = "..."`, or you wipe all run-level styling!)*
8. **Important folders and files:**
   - `src/pptx/` (package source: `api.py`, `presentation.py`, `slide.py`, `shapes/`, `chart/`, `table.py`, `text/`, `oxml/`, `opc/`)
   - `docs/`, `features/`, `tests/`, `typings/`, `spec/`
   - `README.rst`, `HISTORY.rst`, `LICENSE`, `pyproject.toml`, `requirements.txt`
9. **Best implementation examples:**
   - Populating a branded corporate `.pptx` template by replacing placeholder runs and appending dynamic rows to tables and native `CategoryChartData` charts.
   - Combining `python-pptx` with `matplotlib` / `plotly` high-DPI PNG exports only for chart types PowerPoint lacks natively (e.g., Sankey, heatmaps, network graphs).
10. **How an AI agent can use it:**
    - Use `python-pptx` as the default engine when the surrounding pipeline is **Python-native** (pandas, SQLAlchemy, FastAPI, Airflow, data reports) or when **editing text/charts/tables inside an existing `.pptx`**.
    - For net-new visually rich custom slide decks, compare with `PptxGenJS` (Skill 05), which has more ergonomic declarative styling.
11. **Strengths and limitations:**
    - *Strengths:* Mature, stable, zero-Office dependency, MIT licensed, strong documentation (`python-pptx.readthedocs.io`), excellent chart/table/template editing support, 3,627★.
    - *Limitations:* Slow upstream release activity (last push `2024-08-07`, default branch `master`); no built-in slide duplication helper; cannot insert SVG/EMF directly via `add_picture`; no slide-to-image rendering built in.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for commercial, internal, and closed-source use with copyright notice preserved.
13. **Documentation links:**
    - Repository: https://github.com/scanny/python-pptx
    - Official Docs: https://python-pptx.readthedocs.io/
    - PyPI: https://pypi.org/project/python-pptx/

---

### 2. anthropics / skills — `skills/pptx` *(Python & OOXML Tooling Focus)*

1. **Repository name:** `anthropics/skills/tree/main/skills/pptx` *(Classification: Official Agent Skill — Shared Reference)*
   > *Transparency Note:* This exact subfolder of `anthropics/skills` appears in both **Skill 04** (Python/OOXML extraction, template manipulation, validation, and `python-pptx` gotchas) and **Skill 05** (advanced `PptxGenJS` layout, theming, and visual QA).
2. **Original GitHub URL:** https://github.com/anthropics/skills/tree/main/skills/pptx
3. **Main purpose:** Production-grade reference Agent Skill detailing how an AI agent should read, extract, unpack/edit/repack OOXML templates, duplicate slides, clean orphaned parts, validate `.pptx` integrity, and inspect slides visually.
4. **Important features (Python & OOXML subset verified in `skills/pptx/scripts/`):**
   - `scripts/slide_text.py deck.pptx` — extracts every slide's title, text, tables, chart data, picture alt text, and speaker notes as clean Markdown (supports `.potx` too).
   - `scripts/thumbnail.py deck.pptx [prefix]` — generates a labeled visual grid of every slide for fast template-layout selection (always pass a unique `prefix`!).
   - `scripts/add_slide.py unpacked/ slide2.xml [--after slideN.xml]` — safely duplicates a slide or `slideLayoutN.xml` with complete OOXML package bookkeeping (solves `python-pptx`'s missing slide-duplicate feature!). Also accepts `.pptx` directly with `-o out.pptx`.
   - `scripts/clean.py unpacked/` — removes unreferenced slides, media, and relationships *after* finalizing `<p:sldIdLst>`.
   - `scripts/office/validate.py deck.pptx [--original src.pptx]` — schema, relationship, content-type, chart, and slide XML validator naming exact fixes (supports baselining against template errors with `--original`).
   - `scripts/office/soffice.py --headless --convert-to pdf deck.pptx` — headless LibreOffice wrapper preventing sandbox hangs.
   - Explicit `python-pptx` caveats & OOXML rules (`defusedxml.minidom` instead of `xml.etree.ElementTree`, `xml:space="preserve"`, never reorder `<p:presentation>` children).
5. **Technologies and frameworks:** Python, `defusedxml`, `zipfile`, LibreOffice (`soffice`), Node.js (`apply_theme.js` covered in Skill 05), OOXML.
6. **Installation instructions:** *(verified from `anthropics/skills` README)*
   ```bash
   # Via Claude Code marketplace
   /plugin marketplace add anthropics/skills
   /plugin install document-skills@anthropic-agent-skills

   # Or via skills CLI
   npx skills add https://github.com/anthropics/skills --skill pptx
   ```
7. **API and integration information:** *(exact CLI signatures verified from `skills/pptx/SKILL.md`)*
   ```bash
   python scripts/slide_text.py deck.pptx
   python scripts/thumbnail.py template.pptx template-thumbs
   python scripts/add_slide.py deck.pptx slide2.xml -o out.pptx
   python scripts/clean.py unpacked/
   python scripts/office/validate.py out.pptx --original template.pptx
   python scripts/office/soffice.py --headless --convert-to pdf out.pptx
   ```
   Unpack/repack workflow: extract ZIP → structural edits (`add_slide.py`, reorder `<p:sldIdLst>`, `clean.py`) → edit `ppt/slides/slideN.xml` using `defusedxml.minidom` → zip from *inside* `unpacked/` after removing any old output zip (`zip -XrDy ../out.pptx .`).
8. **Important folders and files:**
   - `skills/pptx/SKILL.md` (complete workflow, design rules, gotchas, QA instructions)
   - `skills/pptx/LICENSE.txt` (Apache License 2.0)
   - `skills/pptx/scripts/` (`__init__.py`, `add_slide.py`, `apply_theme.js`, `clean.py`, `office/`, `slide_text.py`, `thumbnail.py`)
9. **Best implementation examples:**
   - Safe template-fill workflow: thumbnail template → map sections to distinct layouts → `add_slide.py` for extra slides → `clean.py` for unused slides → edit text runs → `validate.py --original template.pptx` → LibreOffice PDF visual check.
10. **How an AI agent can use it:**
    - Use `slide_text.py` + `thumbnail.py` first whenever the user supplies an existing `.pptx`/`.potx` file.
    - Always run `validate.py` **after every build** to catch XML/chart corruption before handing the file to the user.
11. **Strengths and limitations:**
    - *Strengths:* Solves real-world OOXML footguns that break PowerPoint, Apache-2.0 licensed, actively maintained (`2026-12-22`), battle-tested scripts in production AI document workflows.
    - *Limitations:* Duplicated slide XML still *shares* referenced chart/SmartArt parts with its source slide (editing one changes the other); relies on LibreOffice being installed for PDF/image rendering.
12. **Licence and commercial-use considerations:**
    - **`Apache-2.0`** (verified in `skills/pptx/LICENSE.txt`) — commercial use, modification, and redistribution permitted with attribution/notice.
13. **Documentation links:**
    - Skill Folder: https://github.com/anthropics/skills/tree/main/skills/pptx
    - SKILL.md: https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md
    - License: https://github.com/anthropics/skills/blob/main/skills/pptx/LICENSE.txt

---

### 3. jupyter / nbconvert

1. **Repository name:** `jupyter/nbconvert` *(Classification: Framework / Document & Slide Conversion Tool)*
2. **Original GitHub URL:** https://github.com/jupyter/nbconvert
3. **Main purpose:** Official Jupyter tool converting `.ipynb` notebooks (code, outputs, plots, LaTeX, Markdown) into static formats including **HTML Reveal.js slide decks** (`--to slides`), HTML, PDF, Markdown, and LaTeX.
4. **Important features:**
   - **Notebook-to-slides pipeline (`--to slides`):** Maps notebook cell metadata (`slide`, `subslide`, `fragment`, `skip`, `notes`) directly into a 2D horizontal/vertical Reveal.js presentation with speaker notes.
   - **Live local serving (`--post serve`):** Preview slides instantly in a browser with hot presentation controls.
   - **Offline Reveal.js support (`--reveal-prefix`):** Bundle a local Reveal.js checkout for offline conferences and speaker-notes presenter mode.
   - **Custom Jinja2 templates & preprocessors:** Automate re-executing notebooks (`--execute`), stripping code cells for executive views (`--no-input`), and branding themes.
   - **Important scope clarity:** `nbconvert` outputs **HTML Reveal.js slides**, *not* native `.pptx` files—making it the premier Python tool for **data-science / engineering technical talks** whose truth lives inside Jupyter notebooks.
5. **Technologies and frameworks:** Python, Jupyter (`nbformat`, `nbclient`, `traitlets`), Jinja2 templates, Reveal.js, Pandoc (for non-HTML formats), HTML/CSS/JS.
6. **Installation instructions:**
   ```bash
   pip install nbconvert
   # Optional: execute notebooks during conversion
   # pip install nbclient ipykernel
   ```
7. **API and integration information:** *(verified from official `nbconvert` docs)*
   ```bash
   # Convert notebook to Reveal.js HTML slides
   jupyter nbconvert your_talk.ipynb --to slides

   # Convert, execute cells first, hide raw code, and open local preview
   jupyter nbconvert your_talk.ipynb --to slides --execute --no-input --post serve

   # Offline presentation with local Reveal.js clone
   jupyter nbconvert your_talk.ipynb --to slides --reveal-prefix reveal.js
   ```
   Programmatic Python usage via `nbconvert.SlidesExporter` and `nbformat.read()`.
8. **Important folders and files:**
   - `nbconvert/` (`exporters/`, `preprocessors/`, `filters/`, `postprocessors/`, `writers/`, `templates/`)
   - `share/jupyter/nbconvert/templates/` (including `reveal` template)
   - `docs/`, `tests/`, `pyproject.toml`, `CHANGELOG.md`, `LICENSE`
9. **Best implementation examples:**
   - Automated monthly analytics review deck generated directly from a parameterized Jupyter notebook (`--execute --no-input --to slides`).
   - Speaker notes driven by notebook cells tagged with `slide_type: "notes"`.
10. **How an AI agent can use it:**
    - Recommend **`nbconvert --to slides`** when a user already has analysis, charts, or LaTeX equations in `.ipynb` and wants a **reproducible web/browser talk** instead of copying screenshots into PowerPoint.
    - When the user strictly requires editable `.pptx`, pair notebook data extraction with **`python-pptx`** (or `PptxGenJS`).
11. **Strengths and limitations:**
    - *Strengths:* Reproducible "data-to-deck" workflow, active maintenance (1,952★, pushed `2026-12-18`, default branch `main`), BSD-3-Clause licensed, crisp code/math/interactive-plot rendering.
    - *Limitations:* Outputs Reveal.js HTML rather than editable `.pptx`; custom visual branding requires Jinja2/CSS customization.
12. **Licence and commercial-use considerations:**
    - **`BSD-3-Clause`** — permissive open-source license allowing commercial use with attribution/copyright notice.
13. **Documentation links:**
    - Repository: https://github.com/jupyter/nbconvert
    - Official Docs: https://nbconvert.readthedocs.io/
    - Reveal.js Slides Guide: https://nbconvert.readthedocs.io/en/latest/usage.html#reveal-js-html-slides

---

## C. Agent Skill Instructions

### 1. When to Activate This Skill
Activate when a user asks to automate `.pptx` generation, fill a PowerPoint template, extract text/notes from `.pptx`/`.potx`, build Python reporting decks, or convert Jupyter notebooks into presentations.

### 2. How to Understand User Requirements
- Does the deliverable **must be `.pptx`** (editable in PowerPoint/Keynote/Google Slides) or is **HTML/Reveal.js** acceptable (for live technical demos / notebooks)?
- Is there an **existing template (`.pptx`/`.potx`)** or is this a net-new deck?
- Where does the data come from (CSV, database, API, pandas DataFrame, `.ipynb`, prose outline)?
- Audience, live talk vs. offline pre-read, slide count target, and brand palette/font requirements.

### 3. How to Plan the Task
1. Inspect any input `.pptx`/`.potx` first (`slide_text.py` + `thumbnail.py`).
2. Design a **one-message-per-slide** outline with varied layout types (avoid repeating identical bullet slides).
3. Choose grid dimensions (`13.333" × 7.5"` widescreen `16:9` recommended; explicitly set on `Presentation()`).
4. Map charts/tables to native OOXML shapes wherever PowerPoint supports them.
5. Plan validation + visual inspection steps before finishing.

### 4. Which Tools and Libraries to Select

| Goal | Primary Choice | Complement |
| --- | --- | --- |
| Build/update `.pptx` from Python data pipeline | `scanny/python-pptx` | `skills/pptx` `validate.py` |
| Duplicate slides / edit complex corporate template XML | `skills/pptx` (`add_slide.py`, `clean.py`, `defusedxml`) | `slide_text.py`, `thumbnail.py` |
| Convert `.ipynb` analytics notebook to live slides | `jupyter/nbconvert` (`--to slides`) | Reveal.js local prefix |
| High-polish custom net-new `.pptx` design | Switch to [Skill 05](05-advanced-presentation-generation.md) (`PptxGenJS`) | `apply_theme.js` + `validate.py` |

### 5. How to Execute the Workflow
1. Always set explicit slide dimensions and consistent margins (≥ `0.5"`).
2. Always enable `word_wrap = True` on text frames and calculate conservative text heights so text never overflows shapes.
3. Preserve template formatting by editing `run.text`, never overwriting `text_frame.text`.
4. Add descriptive `alt_text` on images and place speaker narration in `notes_slide`, never hidden on the slide canvas.
5. Run structural validation (`validate.py`) and render to PDF/images (`soffice.py`) for visual QA.

### 6. How to Validate the Result
- Execute `validate.py` and fix **every** reported schema/relationship/chart issue in the generator script.
- Inspect every rendered slide thumbnail for clipped text, overlapping boxes, missing images, poor contrast, or misaligned titles.
- Confirm file opens without "PowerPoint found a problem with content" repair warnings.

### 7. How to Handle Failures
- **`UnidentifiedImageError` on SVG/EMF icons:** Rasterize icons to high-DPI PNG (≥ 256px) before calling `add_picture()`.
- **Corrupt `.pptx` after XML edits:** Ensure you parsed with `defusedxml.minidom` (not `ElementTree`), never reordered `<p:presentation>` children, and zipped from *inside* `unpacked/` after removing the previous output file.
- **LibreOffice font-width mismatch:** Stick to metric-safe cross-platform fonts (`Arial`, `Calibri`, `Cambria`, `Times New Roman`, `Courier New`, `Bookman Old Style`, `Century Schoolbook`); avoid defaulting to `Aptos`.

### 8. When Human Approval Is Required
- Before overwriting an original user-provided `.pptx`/`.potx` template (always output to a new filename!).
- Before sending automated generated decks directly to external clients/executives.
- Before executing untrusted `.ipynb` notebooks via `nbconvert --execute`.

---

## D. Quality Standards

- [ ] Slide size explicitly configured (default widescreen `16:9` consistent across all slides)
- [ ] Zero overlapping shapes, clipped text, or out-of-bounds coordinates
- [ ] Native editable tables and charts used wherever PowerPoint supports them
- [ ] Template formatting preserved (`run.text` edits; unused template slots fully deleted)
- [ ] `validate.py` passes with zero errors (using `--original` for template-derived decks)
- [ ] Rendered slide previews visually inspected via LibreOffice or PowerPoint

---

## E. Practical Examples

### Example 1 — Automated Monthly KPI Deck in Python
**User prompt:** *"Generate a 6-slide executive `.pptx` report from `sales_q4.csv` with a native column chart, summary table, and speaker notes."*

**Agent workflow:**
1. Inspect `sales_q4.csv` with Python/pandas and confirm key narrative insights.
2. Build `generate_q4_deck.py` using `python-pptx` (13.333"×7.5" canvas, 0.6" margins, safe font pairing Cambria/Calibri, native `COLUMN_CLUSTERED` chart via `CategoryChartData`, formatted zebra-striped table, speaker notes in `notes_slide`).
3. Run `validate.py sales_q4.pptx` and render PDF via `soffice.py`.
4. Visually inspect all 6 slides, adjust any tight labels, and deliver `sales_q4.pptx` + `generate_q4_deck.py`.

### Example 2 — Notebook-to-Slides Engineering Talk
**User prompt:** *"Turn our model evaluation notebook `eval.ipynb` into clean presentation slides without showing raw Python boilerplate."*

**Agent workflow:**
1. Inspect cell metadata (`slide_type`) and tag sections (`slide`, `subslide`, `notes`, `skip`).
2. Run `jupyter nbconvert eval.ipynb --to slides --no-input --reveal-prefix reveal.js` (ask approval first if `--execute` is requested).
3. Verify rendered HTML slides open cleanly offline with readable plots and presenter notes.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="03-web-animations.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/presentation-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="05-advanced-presentation-generation.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
