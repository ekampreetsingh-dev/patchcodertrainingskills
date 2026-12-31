<!-- anim-header:start -->
<p align="center">
  <img src="../assets/eval-banner.svg" alt="Quality & Security QA Gate Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="image-quality-checklist.md">Image</a> •
  <a href="ui-ux-quality-checklist.md">UI/UX</a> •
  <a href="animation-quality-checklist.md">Animation</a> •
  <a href="presentation-quality-checklist.md">Deck</a> •
  <a href="payment-security-checklist.md">Payments</a> •
  <a href="dubbing-quality-checklist.md">Dubbing</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Web Animation Quality Evaluation Checklist

Use this checklist to verify motion craft, 60–120fps runtime smoothness, and accessibility.  
**Related Skill:** [03-web-animations.md](../skills/03-web-animations.md)

## 1. Purpose & Visual Restraint
- [ ] Every animation clarifies a state change, guides attention, or reinforces spatial hierarchy (no gratuitous motion)
- [ ] Consistent easing/spring personality across the whole interface (no jarring mix of bouncy + linear)
- [ ] Durations tuned to purpose: micro-interactions `120–240ms`, panels/drawers `220–400ms`, hero/editorial reveals `450–800ms`
- [ ] Smooth scrolling (`lenis`) only used where appropriate (skipped on dense admin/data dashboards unless requested)

## 2. 60fps Compositor Performance
- [ ] Animations strictly target compositor-friendly properties: `transform`, `opacity`, `clip-path`
- [ ] **Zero** animation of layout-triggering properties (`top`, `left`, `right`, `bottom`, `width`, `height`, `margin`, `padding`)
- [ ] No permanent `will-change` sprayed across large numbers of DOM nodes
- [ ] No heavy uncached CSS `filter: blur()` or massive dynamic `box-shadow` animated continuously during scroll
- [ ] `lenis` (if used) driven in **single ticker sync** with GSAP (`gsap.ticker.add(...)`, `lagSmoothing(0)`)—no competing double rAF loops

## 3. Framework Lifecycle & Stability
- [ ] Correct package imports used (`motion/react` for `motion`, `gsap` + `gsap/ScrollTrigger` registered once, `lenis` not deprecated `@studio-freight/lenis`)
- [ ] React GSAP animations scoped inside `useGSAP(..., { scope: ref })` with clean teardown
- [ ] Zero duplicate triggers or leaked listeners under React Strict Mode double-mount and route navigation
- [ ] `ScrollTrigger.refresh()` invoked after dynamic content/fonts/images alter layout height
- [ ] SSR / Next.js App Router hydration-clean (`"use client"`, browser APIs guarded)

## 4. Accessibility & Scroll Usability
- [ ] `prefers-reduced-motion: reduce` respected in CSS, Motion (`<MotionConfig reducedMotion="user">`), GSAP (`gsap.matchMedia()`), and Lenis (smoothing disabled)
- [ ] Native keyboard navigation, anchor links, `position: sticky`, and screen-reader reading order remain intact
- [ ] Nested scrollable containers (modals, drawers, code panes) marked with `data-lenis-prevent` when Lenis is active
- [ ] Flashing/strobing motion strictly avoided (WCAG 2.3.1 safety)

## Verification Note
Test both **normal motion** and **reduced motion** in a real browser (and throttled CPU/mobile viewport when possible) before marking complete.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
