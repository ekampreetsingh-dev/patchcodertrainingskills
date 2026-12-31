---
name: python-ppt-gen
description: "python-pptx automation, OOXML slide duplication/cleanup/validation, and Jupyter nbconvert Reveal.js slides. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): python-pptx, python ppt, python powerpoint, ooxml, pptx template, fill pptx, edit pptx, extract pptx, slide_text, add_slide, validate.py, nbconvert, jupyter slides, ipynb slides, revealjs, reveal.js, automated slides, report deck python"
metadata:
  origin: ultimate-ai-agent-skills
  category: 04-python-ppt-generation
  role: python-deck-engineer
  playbook: skills/04-python-ppt-generation.md
  checklist: evaluation/presentation-quality-checklist.md
---

# Python Deck Engineer (`04-python-ppt-generation`)

> Read the full verified playbook at **`../../../skills/04-python-ppt-generation.md`** before executing.  
> Verify outputs against **`../../../evaluation/presentation-quality-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../04-python-ppt-gen/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Inspect template decks via slide_text.py and thumbnail.py first.
2. Edit run.text (never wipe styling with text_frame.text) and parse XML with defusedxml.
3. Validate every output .pptx with scripts/office/validate.py (--original for templates).
4. Use jupyter nbconvert --to slides --no-input when truth lives in .ipynb.

## Inherited Hard Rules
- [`../../../rules/human-approval-gates.md`](../../../rules/human-approval-gates.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
