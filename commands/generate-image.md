---
description: Run the Image Director workflow (01-image-generation) with mandatory approval gates and QA verification.
role: agents/image-director.md
playbook: skills/01-image-generation.md
---

# `/generate-image`

Activate role **[`image-director`](../agents/image-director.md)** and execute the workflow in **[`../skills/01-image-generation.md`](../skills/01-image-generation.md)**.

## Checklist Before Returning Done
1. Confirm commercial vs. personal use and target aspect ratio/resolution.
2. Check disk/API cost and get approval before downloading weights or calling paid APIs.
3. Generate draft seeds -> refine via edit/inpaint -> upscale -> run VLM/visual QA.
4. Save reproducible metadata (model ID, seed, prompt, license).

- Final pass against **[`../evaluation/image-quality-checklist.md`](../evaluation/image-quality-checklist.md)**.
- Reference templates in **[`../examples/image-generation/`](../examples/image-generation/)** and extracted sources in **[`../01-high-quality-image-generation/`](../01-high-quality-image-generation/)**.
