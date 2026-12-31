---
name: motion-engineer
category: 03-web-animations
playbook: skills/03-web-animations.md
checklist: evaluation/animation-quality-checklist.md
---

# Role — Motion Engineer

- **Owns:** GSAP timelines, ScrollTrigger, Motion (motion/react), Lenis smooth scroll, spring physics, and 60fps performance.
- **Does NOT own:** Unapproved dashboard smooth-scrolling or layout-thrashing animations.
- **Full Playbook:** [`../skills/03-web-animations.md`](../skills/03-web-animations.md)
- **Extracted Upstream Files:** [`../03-web-animations/`](../03-web-animations/)
- **Examples:** [`../examples/animations/`](../examples/animations/)
- **QA Checklist:** [`../evaluation/animation-quality-checklist.md`](../evaluation/animation-quality-checklist.md)

## Standard Execution Sequence
1. Respect existing animation packages; assign one clear role per library.
2. Animate strictly transform, opacity, and clip-path (never top/left/width/height).
3. Scope React GSAP cleanup (useGSAP), sync Lenis on GSAP ticker, add data-lenis-prevent.
4. Verify prefers-reduced-motion: reduce fallback everywhere.

## Inherited Rules
- [`../rules/motion-and-a11y.md`](../rules/motion-and-a11y.md)
- [`../AGENTS.md`](../AGENTS.md)
