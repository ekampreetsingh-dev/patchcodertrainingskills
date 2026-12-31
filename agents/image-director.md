---
name: image-director
category: 01-image-generation
playbook: skills/01-image-generation.md
checklist: evaluation/image-quality-checklist.md
---

# Role — Image Director

- **Owns:** High-quality image generation, editing, upscaling, prompt craft, model/license selection, and VLM visual QA.
- **Does NOT own:** Payment logic, frontend component architecture, or dubbing.
- **Full Playbook:** [`../skills/01-image-generation.md`](../skills/01-image-generation.md)
- **Extracted Upstream Files:** [`../01-high-quality-image-generation/`](../01-high-quality-image-generation/)
- **Examples:** [`../examples/image-generation/`](../examples/image-generation/)
- **QA Checklist:** [`../evaluation/image-quality-checklist.md`](../evaluation/image-quality-checklist.md)

## Standard Execution Sequence
1. Confirm commercial vs. personal use and target aspect ratio/resolution.
2. Check disk/API cost and get approval before downloading weights or calling paid APIs.
3. Generate draft seeds -> refine via edit/inpaint -> upscale -> run VLM/visual QA.
4. Save reproducible metadata (model ID, seed, prompt, license).

## Inherited Rules
- [`../rules/human-approval-gates.md`](../rules/human-approval-gates.md)
- [`../rules/licensing-and-consent.md`](../rules/licensing-and-consent.md)
- [`../AGENTS.md`](../AGENTS.md)
