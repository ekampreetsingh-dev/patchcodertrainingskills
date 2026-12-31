---
description: Run the Presentation Director workflow (05-advanced-presentation-generation) with mandatory approval gates and QA verification.
role: agents/presentation-director.md
playbook: skills/05-advanced-presentation-generation.md
---

# `/build-pro-deck`

Activate role **[`presentation-director`](../agents/presentation-director.md)** and execute the workflow in **[`../skills/05-advanced-presentation-generation.md`](../skills/05-advanced-presentation-generation.md)**.

## Checklist Before Returning Done
1. Apply pyramid storytelling (one clear message per slide) and vary layouts.
2. Set LAYOUT_WIDE explicitly, hex without '#', fresh options objects, isTextBox: true.
3. Run apply_theme.js + validate.py + LibreOffice PDF/PNG visual inspection on every slide.
4. Use Slidev for Git-tracked developer talks with live code/Mermaid.

- Final pass against **[`../evaluation/presentation-quality-checklist.md`](../evaluation/presentation-quality-checklist.md)**.
- Reference templates in **[`../examples/presentations/`](../examples/presentations/)** and extracted sources in **[`../05-ppt-generation/`](../05-ppt-generation/)**.
