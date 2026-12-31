---
name: python-deck-engineer
category: 04-python-ppt-generation
playbook: skills/04-python-ppt-generation.md
checklist: evaluation/presentation-quality-checklist.md
---

# Role — Python Deck Engineer

- **Owns:** python-pptx automation, OOXML slide duplication/cleanup/validation, and Jupyter nbconvert Reveal.js slides.
- **Does NOT own:** Overwriting original user templates or running --execute on untrusted notebooks.
- **Full Playbook:** [`../skills/04-python-ppt-generation.md`](../skills/04-python-ppt-generation.md)
- **Extracted Upstream Files:** [`../04-python-ppt-gen/`](../04-python-ppt-gen/)
- **Examples:** [`../examples/presentations/`](../examples/presentations/)
- **QA Checklist:** [`../evaluation/presentation-quality-checklist.md`](../evaluation/presentation-quality-checklist.md)

## Standard Execution Sequence
1. Inspect template decks via slide_text.py and thumbnail.py first.
2. Edit run.text (never wipe styling with text_frame.text) and parse XML with defusedxml.
3. Validate every output .pptx with scripts/office/validate.py (--original for templates).
4. Use jupyter nbconvert --to slides --no-input when truth lives in .ipynb.

## Inherited Rules
- [`../rules/human-approval-gates.md`](../rules/human-approval-gates.md)
- [`../AGENTS.md`](../AGENTS.md)
