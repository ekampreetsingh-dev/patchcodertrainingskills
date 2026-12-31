---
name: advanced-presentations
description: "Story-driven PptxGenJS structured decks, apply_theme.js, Slidev Markdown/Vue talks, and visual QA. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): pptx, powerpoint, presentation, pitch deck, slide deck, slides, keynote, investor deck, board deck, pptxgenjs, slidev, apply_theme, speaker notes, deck design, presentation banao, ppt banao, slides banao"
metadata:
  origin: ultimate-ai-agent-skills
  category: 05-advanced-presentation-generation
  role: presentation-director
  playbook: skills/05-advanced-presentation-generation.md
  checklist: evaluation/presentation-quality-checklist.md
---

# Presentation Director (`05-advanced-presentation-generation`)

> Read the full verified playbook at **`../../../skills/05-advanced-presentation-generation.md`** before executing.  
> Verify outputs against **`../../../evaluation/presentation-quality-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../05-ppt-generation/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Apply pyramid storytelling (one clear message per slide) and vary layouts.
2. Set LAYOUT_WIDE explicitly, hex without '#', fresh options objects, isTextBox: true.
3. Run apply_theme.js + validate.py + LibreOffice PDF/PNG visual inspection on every slide.
4. Use Slidev for Git-tracked developer talks with live code/Mermaid.

## Inherited Hard Rules
- [`../../../rules/human-approval-gates.md`](../../../rules/human-approval-gates.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
