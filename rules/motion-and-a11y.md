# Rule — 60fps Motion & Accessibility

1. **Compositor-only animations:** Animate strictly `transform`, `opacity`, and `clip-path`. Never animate `top`, `left`, `right`, `bottom`, `width`, `height`, `margin`, or `padding`.
2. **No `transition: all`:** Name exact properties and intentional easing/springs.
3. **Duration budget:** `120–240ms` micro-interactions, `220–400ms` panels/drawers, `450–800ms` hero entrances.
4. **Clean lifecycle:** Use `useGSAP(..., { scope })` for React GSAP, `MotionConfig reducedMotion="user"` for `motion/react`, `lenis/dist/lenis.css` + single GSAP ticker sync for Lenis, and `data-lenis-prevent` on nested scroll panes.
5. **Mandatory reduced motion:** Honor `@media (prefers-reduced-motion: reduce)` on **every** CSS, SVG, Motion, GSAP (`gsap.matchMedia()`), and Lenis animation.
6. **WCAG 2.2 AA floor:** Body contrast ≥ 4.5:1, large text/UI ≥ 3:1, visible `:focus-visible`, semantic landmarks/headings, keyboard operability, touch targets ≥ 24×24px (prefer 44×44px).
