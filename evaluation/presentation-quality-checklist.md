<!-- anim-header:start -->
<p align="center">
  <img src="../assets/eval-banner.svg" alt="Quality & Security QA Gate Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="image-quality-checklist.md">Image</a> •
  <a href="ui-ux-quality-checklist.md">UI/UX</a> •
  <a href="animation-quality-checklist.md">Animation</a> •
  <a href="presentation-quality-checklist.md">Deck</a> •
  <a href="payment-security-checklist.md">Payments</a> •
  <a href="dubbing-quality-checklist.md">Dubbing</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Presentation Quality Evaluation Checklist

Use this checklist for both Python (`python-pptx`, `nbconvert`) and advanced (`PptxGenJS`, `Slidev`) decks.  
**Related Skills:** [04-python-ppt-generation.md](../skills/04-python-ppt-generation.md) · [05-advanced-presentation-generation.md](../skills/05-advanced-presentation-generation.md)

## 1. Storytelling & Structure
- [ ] One clear core message per slide; logical arc (pyramid / context → evidence → insight → action)
- [ ] Action-oriented slide titles without trailing periods
- [ ] Slide count appropriate to delivery mode (live talk ≈ 1.5–2 min/slide; offline pre-read self-contained)
- [ ] Concise speaker notes placed properly in presenter notes (`notes_slide`, `slide.addNotes()`, or Slidev comments)—never hidden on the slide canvas

## 2. Visual Hierarchy, Palette & Layout Craft
- [ ] Explicit consistent slide dimensions (`13.3" × 7.5"` widescreen `16:9` recommended; watch `PptxGenJS` 10"×5.625" default!)
- [ ] Domain-matched color palette (60–70% dominant, 1–2 supporting, 1 crisp accent; strong foreground/background contrast)
- [ ] Varied layouts across consecutive slides (no monotonous bullet-wall repetition)
- [ ] **No AI-slop fillers:** zero accent lines under titles, zero decorative side-stripes/color bars, zero lazy beige defaults
- [ ] Consistent margins (≥ `0.5"`) and uniform inter-block gaps (`0.3"–0.5"`)
- [ ] Consistent title anchor position, font, size, and alignment across slides of the same type

## 3. Typography & Data Visuals
- [ ] Body text **≥ 14pt**, captions **≥ 10pt**, slide titles **36–44pt bold**, left-aligned body prose
- [ ] Metric-safe font pairing for `.pptx` QA reliability (`Arial`, `Calibri`, `Cambria`, `Times New Roman`, `Courier New`, `Bookman Old Style`, `Century Schoolbook`; never default to `Aptos`)
- [ ] Native editable PowerPoint charts and tables used wherever supported (consistent label/axis styles, quiet gridlines)
- [ ] Complex icons rasterized crisp (`≥256px` PNG); descriptive alt text added on images

## 4. OOXML Integrity & Technical Footguns
- [ ] **PptxGenJS checks:** hex colors have **no `#`** and **no 8-digit alpha**; fresh options objects per call; shadow `offset ≥ 0`; `isTextBox: true` on non-placeholder text; `outEnd` NOT used on stacked bar/column; combo secondary axes declare **both** `valAxes` and `catAxes`; `&` escaped in `company`/`masterName`; `applyTheme()` run after `writeFile()`
- [ ] **python-pptx / template checks:** `run.text` mutated instead of `text_frame.text`; unused template slots completely deleted; `defusedxml.minidom` used for XML edits; `<p:presentation>` child order preserved
- [ ] `scripts/office/validate.py` passes with **0 errors** (using `--original` for template-derived decks)

## 5. Visual Render QA
- [ ] Deck converted to PDF/images (`soffice.py` or Playwright for Slidev) and **every single slide visually inspected**
- [ ] Zero clipped text, shape overlaps, out-of-bounds elements, missing images, or orphaned template visuals
- [ ] Opens cleanly with zero PowerPoint repair dialogs

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
