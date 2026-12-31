---
description: Run the Python Deck Engineer workflow (04-python-ppt-generation) with mandatory approval gates and QA verification.
role: agents/python-deck-engineer.md
playbook: skills/04-python-ppt-generation.md
---

# `/build-py-deck`

Activate role **[`python-deck-engineer`](../agents/python-deck-engineer.md)** and execute the workflow in **[`../skills/04-python-ppt-generation.md`](../skills/04-python-ppt-generation.md)**.

## Checklist Before Returning Done
1. Inspect template decks via slide_text.py and thumbnail.py first.
2. Edit run.text (never wipe styling with text_frame.text) and parse XML with defusedxml.
3. Validate every output .pptx with scripts/office/validate.py (--original for templates).
4. Use jupyter nbconvert --to slides --no-input when truth lives in .ipynb.

- Final pass against **[`../evaluation/presentation-quality-checklist.md`](../evaluation/presentation-quality-checklist.md)**.
- Reference templates in **[`../examples/presentations/`](../examples/presentations/)** and extracted sources in **[`../04-python-ppt-gen/`](../04-python-ppt-gen/)**.
