---
name: web-animations
description: "GSAP timelines, ScrollTrigger, Motion (motion/react), Lenis smooth scroll, spring physics, and 60fps performance. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): animation, animations, animate, web animation, gsap, greensock, scrolltrigger, scroll trigger, timeline, splittext, morphsvg, flip, motion, framer motion, motion/react, animatepresence, layoutid, spring physics, lenis, smooth scroll, parallax, scrollytelling, micro-interaction, microinteraction, page transition, 60fps, 60 fps, janky, prefers-reduced-motion, reduced motion, emilkowalski, motion-ai-kit"
metadata:
  origin: ultimate-ai-agent-skills
  category: 03-web-animations
  role: motion-engineer
  playbook: skills/03-web-animations.md
  checklist: evaluation/animation-quality-checklist.md
---

# Motion Engineer (`03-web-animations`)

> Read the full verified playbook at **`../../../skills/03-web-animations.md`** before executing.  
> Verify outputs against **`../../../evaluation/animation-quality-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../03-web-animations/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Respect existing animation packages; assign one clear role per library.
2. Animate strictly transform, opacity, and clip-path (never top/left/width/height).
3. Scope React GSAP cleanup (useGSAP), sync Lenis on GSAP ticker, add data-lenis-prevent.
4. Verify prefers-reduced-motion: reduce fallback everywhere.

## Inherited Hard Rules
- [`../../../rules/motion-and-a11y.md`](../../../rules/motion-and-a11y.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
