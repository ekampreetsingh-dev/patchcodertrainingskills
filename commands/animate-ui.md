---
description: Run the Motion Engineer workflow (03-web-animations) with mandatory approval gates and QA verification.
role: agents/motion-engineer.md
playbook: skills/03-web-animations.md
---

# `/animate-ui`

Activate role **[`motion-engineer`](../agents/motion-engineer.md)** and execute the workflow in **[`../skills/03-web-animations.md`](../skills/03-web-animations.md)**.

## Checklist Before Returning Done
1. Respect existing animation packages; assign one clear role per library.
2. Animate strictly transform, opacity, and clip-path (never top/left/width/height).
3. Scope React GSAP cleanup (useGSAP), sync Lenis on GSAP ticker, add data-lenis-prevent.
4. Verify prefers-reduced-motion: reduce fallback everywhere.

- Final pass against **[`../evaluation/animation-quality-checklist.md`](../evaluation/animation-quality-checklist.md)**.
- Reference templates in **[`../examples/animations/`](../examples/animations/)** and extracted sources in **[`../03-web-animations/`](../03-web-animations/)**.
