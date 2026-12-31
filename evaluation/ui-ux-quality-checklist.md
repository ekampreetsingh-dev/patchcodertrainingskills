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

# UI/UX Quality Evaluation Checklist

Use this checklist across **pre-implementation approval** and **final ship-readiness review**.  
**Related Skill:** [02-ui-ux-planning.md](../skills/02-ui-ux-planning.md)

## 1. Mandatory Pre-Implementation Gate
- [ ] Project intent, target users, and functional/non-functional requirements documented
- [ ] Information architecture (navigation, routes, hierarchy) defined
- [ ] User flows cover happy path, empty, loading, error, and permission states
- [ ] Design tokens specified (semantic colors, typography pairing, spacing scale, radii, elevation)
- [ ] Wireframes and/or hi-fi clickable prototype shared with user
- [ ] **Explicit user approval obtained BEFORE production implementation code began**

## 2. Visual Hierarchy & Anti-Slop Craft
- [ ] First viewport immediately reveals the real product, value proposition, and primary action
- [ ] Clear typographic hierarchy (display/heading/body/caption), readable measure (`60–75ch`), `tabular-nums` for data
- [ ] Cohesive palette using 60/30/10 visual balance (no random rainbow gradients or default template cloning)
- [ ] Consistent 4px/8px spacing rhythm—grouping achieved through proximity and surface contrast, not noisy nested borders
- [ ] Real, concise domain copy (zero Lorem Ipsum, zero vague marketing filler)

## 3. Interaction States & Microcopy
- [ ] Every interactive control defines: default, hover, `:focus-visible`, active, disabled
- [ ] Async screens cover loading (skeleton/spinner), empty (actionable CTA), error (human-readable recovery), and success states
- [ ] Button labels describe clear outcomes; destructive actions require confirmation

## 4. Accessibility (WCAG 2.2 AA) & Responsiveness
- [ ] Text contrast ≥ **4.5:1** (≥ **3:1** for large text and essential UI icons/borders)
- [ ] Logical heading hierarchy (`h1` → `h2` → `h3`), semantic landmarks (`header`, `nav`, `main`, `footer`), labeled form controls
- [ ] Full keyboard navigation works cleanly with visible focus indicators and no keyboard traps
- [ ] Touch targets ≥ 24×24px (prefer 44×44px on mobile)
- [ ] Responsive verified at ~375px (mobile), ~768px (tablet), ~1024px (laptop), ~1440px (desktop) with zero horizontal overflow
- [ ] `prefers-reduced-motion` honored

## 5. Priority Triage
- **P1 (Blocker — must fix before ship):** Broken flow, missing approval gate, severe contrast/a11y failure, keyboard trap, mobile overflow/clipping.
- **P2 (Polish — fix in same pass if scoped):** Spacing drift, weak empty-state copy, inconsistent radii, minor hierarchy tweaks.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
