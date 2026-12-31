<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-03-animations.svg" alt="Skill 03 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/animation-quality-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/animations/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 03 — Professional Web Animations

> **Category ID:** `03-web-animations`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 1 Official Agent Skills Pack · 2 Core Production Animation Libraries  
> **Companion Checklist:** [animation-quality-checklist.md](../evaluation/animation-quality-checklist.md) · **Examples:** [examples/animations/](../examples/animations/)

---

## A. Category Overview

### Purpose
Equip an AI agent to design and implement silky-smooth, purposeful, accessible, 60–120fps web motion—combining **GSAP** (timelines, ScrollTrigger, SVG/text/layout plugins), **Motion** (declarative React/JS/Vue spring physics, layout transitions, gestures, `AnimatePresence`), and **Lenis** (lightweight momentum smooth scrolling synced cleanly to ScrollTrigger and frame loops).

### What the AI Agent Should Be Capable Of Doing
- **GSAP timelines & choreography**: sequenced multi-step animations using position parameters, labels, nested timelines, and stagger curves rather than fragile `setTimeout`/chained delays.
- **ScrollTrigger**: scroll-linked scrubbed narratives, section pinning, horizontal scroll tracks, entrance triggers, and proper `ScrollTrigger.refresh()` lifecycle cleanup.
- **Motion (formerly Framer Motion)**: declarative React/JS/Vue UI transitions, `layout` / `layoutId` shared-element morphs, `AnimatePresence` exit animations, and gesture-driven controls (`whileHover`, `whileTap`, `drag`).
- **Spring physics**: calibrating stiffness, damping, and mass for tactile, interruptible UI motion that matches physical weight rather than robotic linear easing.
- **Page transitions & micro-interactions**: route transitions, drawers, modals, toasts, toggles, tabs, and hover/press feedback.
- **Parallax & smooth scrolling**: subtle layered depth motion using GPU-composited `transform` and Lenis smooth scrolling without breaking native browser accessibility or `position: sticky`.
- **3D-inspired interfaces**: subtle CSS 3D perspective (`perspective`, `rotateX/Y`, `transform-style: preserve-3d`) and lightweight scroll-driven depth without excessive GPU overdraw.
- **Performance optimization**: sticking strictly to compositor-friendly properties (`transform`, `opacity`, `clip-path`), avoiding layout thrashing (`width`, `height`, `top`, `left`), scoping React cleanup (`useGSAP`), and honoring `prefers-reduced-motion`.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | UI surface/component code or approved design mockup, framework (Vanilla JS, React, Next.js, Vue, Svelte), motion mood (editorial calm, tactile crisp, kinetic bold), target interactions, performance/accessibility constraints |
| **Output** | Modular animation code with zero layout-thrashing properties, framework-safe cleanup on unmount, `prefers-reduced-motion` handling, CSS/scroll integration (`lenis/dist/lenis.css` where used), and verification checklist |

### Important Limitations
- **Excessive motion harms UX and battery life:** Never animate everything at once. Motion must guide attention, clarify state change, or communicate spatial continuity.
- **Scroll-jacking risk:** Overly sluggish Lenis damping or broken native anchor/keyboard scrolling frustrates users—keep scroll feel light and verify keyboard/screen-reader usability.
- **Reduced motion is mandatory:** Always provide tiered `prefers-reduced-motion: reduce` alternatives (fade/instant snap instead of sweeping parallax or scaling zooms).

---

## B. Three GitHub Repositories

### 1. greensock / gsap-skills

1. **Repository name:** `greensock/gsap-skills` *(Classification: Official Agent Skills Pack)*
2. **Original GitHub URL:** https://github.com/greensock/gsap-skills
3. **Main purpose:** Official AI skills maintained by GreenSock teaching coding agents correct, idiomatic, performant GSAP usage across vanilla JS, React, Vue, Svelte, timelines, ScrollTrigger, utilities, and plugins.
4. **Important features:**
   - **8 official skills** under `skills/` (plus `llms.txt`):
     1. `gsap-core` — `gsap.to()` / `from()` / `fromTo()`, easing, duration, stagger, defaults
     2. `gsap-timeline` — sequencing, position parameter, labels, nesting, playback
     3. `gsap-scrolltrigger` — scroll-linked motion, pinning, `scrub`, triggers, refresh & cleanup
     4. `gsap-plugins` — `ScrollToPlugin`, `ScrollSmoother`, `Flip`, `Draggable`, `Inertia`, `Observer`, `SplitText`, `ScrambleText`, SVG & physics plugins, `CustomEase`, `EasePack`, `GSDevTools`
     5. `gsap-utils` — `clamp`, `mapRange`, `normalize`, `interpolate`, `random`, `snap`, `toArray`, `selector`, `wrap`, `pipe`
     6. `gsap-react` — `useGSAP` hook, refs, `gsap.context()`, cleanup, SSR
     7. `gsap-performance` — transforms over layout props, `will-change`, batching, ScrollTrigger tips
     8. `gsap-frameworks` — Vue, Svelte, lifecycle scoping, cleanup on unmount
   - Multi-agent plugin manifests (`.claude-plugin/`, `.cursor-plugin/`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`).
   - **Major Licensing Update documented in README:** Following Webflow's acquisition of GSAP, **GSAP is 100% free — including every formerly Club GSAP plugin (`SplitText`, `MorphSVG`, etc.) for commercial use** from the standard public `gsap` npm package (no private registry or `.npmrc` token needed).
5. **Technologies and frameworks:** Markdown (`SKILL.md`, `llms.txt`), JavaScript/TypeScript, GSAP (`gsap`, `@gsap/react`), React, Vue, Svelte.
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   # Install skills into 40+ supported coding agents
   npx skills add https://github.com/greensock/gsap-skills

   # Target a specific agent explicitly
   npx skills add https://github.com/greensock/gsap-skills --agent antigravity

   # Claude Code plugin marketplace
   /plugin marketplace add greensock/gsap-skills

   # Install the GSAP runtime library in your project
   npm install gsap
   # For React apps:
   npm install gsap @gsap/react
   ```
7. **API and integration information:** *(canonical pattern verified from `gsap-skills/README.md`)*
   ```javascript
   import { gsap } from "gsap";
   import { ScrollTrigger } from "gsap/ScrollTrigger";
   gsap.registerPlugin(ScrollTrigger);

   // Prefer transform aliases and autoAlpha
   gsap.to(".box", { x: 100, autoAlpha: 1, duration: 0.6, ease: "power2.inOut" });

   // Timeline sequencing (prefer over chained delays)
   const tl = gsap.timeline({ defaults: { duration: 0.5, ease: "power2" } });
   tl.to(".a", { x: 100 })
     .to(".b", { y: 50 }, "+=0.2")
     .to(".c", { opacity: 0 }, "-=0.1");

   // ScrollTrigger timeline
   const tl2 = gsap.timeline({
     scrollTrigger: {
       trigger: ".section",
       start: "top center",
       end: "bottom center",
       scrub: true,
     },
   });
   tl2.to(".panel", { x: 100 }).to(".panel", { rotation: 5, duration: 0.7 });
   // After DOM/layout changes:
   ScrollTrigger.refresh();
   ```
8. **Important folders and files:**
   - `skills/` (`gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-react`, `gsap-performance`, `gsap-frameworks`, `llms.txt`)
   - `examples/`, `assets/`, `.claude-plugin/`, `.cursor-plugin/`
   - `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `README.md`, `LICENSE`
9. **Best implementation examples:**
   - React Strict Mode safe usage using `useGSAP()` with `{ scope: containerRef }` so tweens/ScrollTriggers revert cleanly on unmount.
   - `gsap.matchMedia()` for responsive breakpoints AND `(prefers-reduced-motion: reduce)` handling.
10. **How an AI agent can use it:**
    - Load the *specific* sub-skill matching the task (`gsap-scrolltrigger` for scroll choreography, `gsap-react` for React lifecycle, `gsap-performance` for jank audits) instead of dumping all 8 files into context.
    - Default to GSAP when the user asks for complex multi-step timelines, pinned scroll storytelling, SVG morphing, or framework-agnostic JS animation.
11. **Strengths and limitations:**
    - *Strengths:* Official GreenSock guidance (20,722★, MIT), eliminates common AI GSAP anti-patterns (missing `registerPlugin`, missing cleanup, animating `top`/`left`), covers all formerly paid plugins.
    - *Limitations:* Skill Markdown repo only (does not contain runtime code itself — install `gsap` npm package separately).
12. **Licence and commercial-use considerations:**
    - **`greensock/gsap-skills` repo:** `MIT` License.
    - **`gsap` runtime package:** Free for commercial use (including former Club plugins such as `SplitText` and `MorphSVG`, per official GSAP README post-Webflow acquisition; verify standard GSAP license terms at `gsap.com/standard-license` for edge cases like no-code competing animation builders).
13. **Documentation links:**
    - Repository: https://github.com/greensock/gsap-skills
    - Official GSAP Docs: https://gsap.com/docs/v3/
    - Webflow Acquisition / Free Plugins Announcement: https://gsap.com/blog/webflow-GSAP/

---

### 2. motiondivision / motion

1. **Repository name:** `motiondivision/motion` *(Classification: Core Animation & Gesture Library)*
2. **Original GitHub URL:** https://github.com/motiondivision/motion
3. **Main purpose:** Production-ready, open-source animation and gesture library for **React, JavaScript, and Vue** (formerly **Framer Motion**), offering spring physics, layout morphing, gestures, exit animations, and hardware-accelerated scroll timelines.
4. **Important features:**
   - **Declarative React components (`motion.*`):** `initial`, `animate`, `exit`, `transition`, and orchestrated `variants`.
   - **Shared-element & layout transitions:** `layout` and `layoutId` powered by performant FLIP-style transforms.
   - **Exit animations:** `AnimatePresence` keeps unmounting components mounted until exit finishes.
   - **Gestures & drag:** `whileHover`, `whileTap`, `whileFocus`, `whileDrag`, `drag`, `dragConstraints`.
   - **Scroll-linked motion:** `useScroll()` + `useTransform()` + `useSpring()`, leveraging scroll timelines for smooth hardware-accelerated motion.
   - **Accessibility:** `<MotionConfig reducedMotion="user">` globally respects `prefers-reduced-motion`.
   - Monorepo contains `packages/motion`, `packages/framer-motion`, `packages/motion-dom`, `packages/motion-utils`, and `packages/config`.
5. **Technologies and frameworks:** TypeScript, React, Vue, Vanilla JS, Web Animations API (WAAPI), CSS Scroll Timelines, Turbo/Yarn monorepo, Playwright tests.
6. **Installation instructions:** *(verified official npm package & import migration)*
   ```bash
   npm install motion
   ```
   > **Important Import Update:** Modern projects import React APIs from `"motion/react"` (not the legacy `"framer-motion"` package name).
7. **API and integration information:**
   ```tsx
   import { motion, MotionConfig, AnimatePresence } from "motion/react";

   export function Card({ visible }: { visible: boolean }) {
     return (
       <MotionConfig reducedMotion="user">
         <AnimatePresence>
           {visible && (
             <motion.div
               initial={{ opacity: 0, y: 12 }}
               animate={{ opacity: 1, y: 0 }}
               exit={{ opacity: 0, y: -8 }}
               transition={{ type: "spring", stiffness: 380, damping: 32 }}
               whileHover={{ scale: 1.02 }}
               whileTap={{ scale: 0.98 }}
             >
               Smooth, interruptible card
             </motion.div>
           )}
         </AnimatePresence>
       </MotionConfig>
     );
   }
   ```
8. **Important folders and files:**
   - `packages/` (`motion`, `framer-motion`, `motion-dom`, `motion-utils`, `config`)
   - `dev/`, `tests/`, `scripts/`, `plans/`
   - `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `.agents/`, `.claude/`
   - `LICENSE.md`, `CHANGELOG.md`, `README.md`, `playwright.config.ts`, `turbo.json`
9. **Best implementation examples:**
   - Stateful UI tabs using shared `layoutId="active-tab-indicator"` pill animations.
   - Drawer/modal mount-unmount transitions wrapped in `<AnimatePresence>`.
   - App-root `<MotionConfig reducedMotion="user">` ensuring automatic reduced-motion compliance.
10. **How an AI agent can use it:**
    - Prefer **Motion** for **React/Next.js stateful UI micro-interactions** (mount/exit, tabs, modals, drag-and-drop, layout reordering, spring physics).
    - Always check `package.json` first: if a repo already uses `framer-motion`, respect its existing import unless asked to migrate; for greenfield React apps, install `motion` and import from `motion/react`.
    - Do not wrap huge static subtrees in unnecessary `motion.div` nodes; prefer `LazyMotion` when bundle size is tight.
11. **Strengths and limitations:**
    - *Strengths:* Best-in-class React DX, automatic layout animations, interruptible springs, MIT licensed, massive active repo (37,899★, pushed `2026-12-30`, default branch `main`).
    - *Limitations:* React/state-focused—for deeply choreographed multi-section pinned scroll stories or complex SVG path morphs, GSAP timelines + ScrollTrigger remain more specialized.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for personal and commercial software. (Note: the separate *Motion+* / paid examples platform offers optional commercial UI snippets/tools, while the core `motion` library itself is MIT.)
13. **Documentation links:**
    - Repository: https://github.com/motiondivision/motion
    - Official Website & Docs: https://motion.dev
    - React Quickstart: https://motion.dev/docs/react-quick-start

---

### 3. darkroomengineering / lenis

1. **Repository name:** `darkroomengineering/lenis` *(Classification: Lightweight Smooth-Scroll Library + Built-in Agent Skills)*
2. **Original GitHub URL:** https://github.com/darkroomengineering/lenis
3. **Main purpose:** A tiny, dependency-light smooth-scrolling library designed to deliver silky inertia scrolling without breaking CSS `position: sticky`, IntersectionObserver, WebGL sync, or accessibility.
4. **Important features:**
   - **Framework packages** under `packages/`: `core`, `react` (`lenis/react`), `vue`, and `snap` (scroll snapping plugin).
   - **Official stylesheet** (`lenis/dist/lenis.css`) handling edge cases (nested scrollable containers, `overscroll-behavior`, stopped scroll).
   - **Automatic or manual `requestAnimationFrame`:** `autoRaf: true` for simple setups, or `autoRaf: false` so you can drive `lenis.raf(time)` in lockstep with **GSAP's ticker** or Three.js/WebGL loops!
   - Includes **built-in `skills/`, `.agents/`, `plugin.json`, `MANIFESTO.md`, and `V2-ROADMAP.md`**.
5. **Technologies and frameworks:** TypeScript, Vanilla JS, React (`lenis/react`), Vue (`lenis/vue`), CSS, Vite, Bun lockfile.
6. **Installation instructions:** *(replaces deprecated `@studio-freight/lenis`!)*
   ```bash
   npm install lenis
   # or pnpm add lenis / yarn add lenis
   ```
7. **API and integration information:**
   ```javascript
   // Vanilla JS
   import Lenis from "lenis";
   import "lenis/dist/lenis.css";

   const lenis = new Lenis({ autoRaf: true });
   lenis.on("scroll", (e) => { /* sync scroll state */ });
   ```
   ```javascript
   // Synced with GSAP ScrollTrigger (avoid double rAF loops!)
   import Lenis from "lenis";
   import { gsap } from "gsap";
   import { ScrollTrigger } from "gsap/ScrollTrigger";
   gsap.registerPlugin(ScrollTrigger);

   const lenis = new Lenis();
   lenis.on("scroll", ScrollTrigger.update);
   gsap.ticker.add((time) => lenis.raf(time * 1000));
   gsap.ticker.lagSmoothing(0);
   ```
   React wrapper: `<ReactLenis root options={{ autoRaf: true }}>{children}</ReactLenis>` from `"lenis/react"`.
8. **Important folders and files:**
   - `packages/` (`core`, `react`, `snap`, `vue`)
   - `playground/`, `skills/`, `.agents/`, `plugin.json`, `scripts/`, `assets/`
   - `MANIFESTO.md`, `V2-ROADMAP.md`, `CONTRIBUTING.md`, `README.md`, `LICENSE`
9. **Best implementation examples:**
   - Single-ticker sync connecting Lenis → `ScrollTrigger.update` via `gsap.ticker.add(...)` (prevents frame jitter between scroll position and pinned elements).
   - Marking inner scrollable drawers/code blocks/modals with `data-lenis-prevent` so nested wheel scrolling works natively.
10. **How an AI agent can use it:**
    - Add Lenis **only** when the project benefits from editorial/showcase smooth scroll (marketing sites, portfolios, scrollytelling). Skip it on dense data-table dashboards or admin apps where native instant scrolling feels crisper!
    - Always import `lenis/dist/lenis.css`, disable or minimize smooth scroll under `prefers-reduced-motion: reduce`, and clean up (`lenis.destroy()`) on route/component unmount.
11. **Strengths and limitations:**
    - *Strengths:* Keeps native `position: sticky` working, zero heavy runtime bloat, first-class React/Vue/snap packages, active repo (18,103★, MIT, pushed `2026-12-30`).
    - *Limitations:* Smooth scrolling can feel intrusive in utility apps or when misconfigured with excessive lerp/duration; requires `data-lenis-prevent` on nested scrollable modals/sidebars and manual integration with `prefers-reduced-motion`.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for personal and commercial projects.
13. **Documentation links:**
    - Repository: https://github.com/darkroomengineering/lenis
    - Lenis Manifesto: https://github.com/darkroomengineering/lenis/blob/main/MANIFESTO.md
    - npm Package: https://www.npmjs.com/package/lenis

---

## C. Agent Skill Instructions

### 1. When to Activate This Skill
Activate when implementing, refining, or debugging web animations, page transitions, scroll-driven storytelling, micro-interactions, parallax, smooth scrolling, or fixing choppy/janky frame rates.

### 2. How to Understand User Requirements
- What is the **framework** (Vanilla, React/Next.js, Vue, Svelte) and which animation packages are already installed?
- What is the **motion personality** (restrained enterprise crisp, warm editorial flow, kinetic showcase)?
- What **specific problem** does the motion solve (orienting navigation, revealing hierarchy, confirming user action, showcasing a product narrative)?
- Are there **performance targets** (low-end mobile devices, 60fps minimum, small bundle budget)?

### 3. How to Plan the Task
1. Respect existing libraries in `package.json` first.
2. Assign **one clear role per library** (do not fight two engines over the same DOM node's `transform`!):
   - **Motion** → component state, layout morphs (`layoutId`), mount/exit (`AnimatePresence`), gestures.
   - **GSAP** → complex multi-step timelines, pinned `ScrollTrigger` storytelling, SVG/text plugins (`SplitText`, `MorphSVG`, `Flip`).
   - **Lenis** → optional page-level smooth scrolling synced to GSAP ticker.
3. Define **reduced-motion fallback** up front (e.g., `MotionConfig reducedMotion="user"`, `gsap.matchMedia()`, disable Lenis smoothing when `(prefers-reduced-motion: reduce)` matches).
4. List animated CSS properties—restrict strictly to `transform`, `opacity`, and subtle `clip-path` / `filter` (sparingly).

### 4. Which Tools and Libraries to Select

| Motion Need | Recommended Tool | Avoid |
| --- | --- | --- |
| Simple hover/press/color state | Pure CSS `transition` | JS animation libraries |
| React modal/drawer/tabs/list reorder | `motion` (`motion/react`) | Manual `setTimeout` DOM hacks |
| Multi-step hero/timeline/SVG morph | `gsap` (`gsap-timeline`, `gsap-plugins`) | Chained `delay:` guesses |
| Scrubbed/pinned scroll storytelling | `gsap` `ScrollTrigger` (+ optional `lenis`) | Unthrottled `window.onscroll` layout reads |
| Editorial smooth scroll | `lenis` (`lenis/dist/lenis.css`) | Deprecated `@studio-freight/lenis` |

### 5. How to Execute the Workflow
1. Add only required dependencies and CSS (`lenis/dist/lenis.css`).
2. Wrap React GSAP animations in `useGSAP(() => { ... }, { scope: containerRef })` — never attach unscoped global selectors.
3. Call `ScrollTrigger.refresh()` after dynamic images/fonts/content alter layout height.
4. Keep durations tight and intentional: micro-interactions `120–240ms`, UI panels `220–400ms`, hero/editorial entrances `450–800ms`.
5. Avoid `will-change` permanently sprayed on hundreds of elements; apply sparingly only to actively animating layers.

### 6. How to Validate the Result
Run the full rubric in [animation-quality-checklist.md](../evaluation/animation-quality-checklist.md):
- Zero layout-property animations (`top`, `left`, `width`, `height`, `margin`, `padding`).
- Clean teardown verified across React Strict Mode double-mount and route changes (no duplicate ScrollTriggers or ghost frames).
- Test with OS **Reduce Motion** enabled: motion gracefully reduces to instant/subtle opacity fade.
- Verify nested scrollable overlays work with mouse wheel/touch (`data-lenis-prevent`).

### 7. How to Handle Failures
- **Jitter between Lenis & ScrollTrigger:** Switch to single `gsap.ticker.add(...)` loop with `gsap.ticker.lagSmoothing(0)`.
- **ScrollTrigger pins jumping or miscalculating start/end:** Call `ScrollTrigger.refresh()` after fonts/images finish loading; avoid `transform` on ancestors of `position: fixed`/`sticky` elements.
- **React hydration mismatch / SSR errors:** Wrap client animation code in `"use client"` (Next.js App Router) and initialize ScrollTrigger/Lenis inside `useEffect`/`useGSAP`.
- **Frame drops on mobile:** Disable heavy blur filters/shadows during scroll, cut simultaneous animated nodes, replace JS parallax with simpler transform offsets.

### 8. When Human Approval Is Required
- Before adding smooth scrolling (`lenis`) to a data-heavy dashboard, form workflow, or SaaS admin console.
- Before introducing heavy WebGL/3D scenes or auto-playing kinetic backgrounds that impact battery life, LCP, or accessibility.
- Before migrating an existing `framer-motion` codebase to `motion/react`.

---

## D. Quality Standards

- [ ] Animates compositor-only properties (`transform`, `opacity`, `clip-path`) — zero layout thrashing
- [ ] Single cohesive easing/spring language across the entire interface
- [ ] `prefers-reduced-motion: reduce` respected in CSS, Motion, GSAP (`matchMedia`), and Lenis
- [ ] No double-rAF jitter; Lenis synced cleanly with `ScrollTrigger` where both are used
- [ ] Proper cleanup on unmount (no leaked listeners, timelines, or duplicate triggers in React Strict Mode)
- [ ] Native keyboard scrolling, focus states, and nested modal scrollbars work without obstruction
- [ ] Every animation serves a clear functional or narrative purpose

---

## E. Practical Examples

### Example 1 — Editorial Product Launch Landing Page
**Stack:** `gsap` + `ScrollTrigger` + `lenis` + `motion/react` (strict separation of concerns).
- **Lenis** drives page scroll synced to `gsap.ticker`.
- **GSAP Timeline** animates above-the-fold headline reveal (`SplitText` inside `useGSAP`, subtle `y` + `autoAlpha`) on mount.
- **ScrollTrigger** scrubs subtle product-card parallax and pins a 3-step feature narrative.
- **Motion (`motion/react`)** handles the interactive pricing toggle (`layoutId`), mobile menu drawer (`AnimatePresence`), and button tactile feedback (`whileTap`).
- Under `prefers-reduced-motion: reduce`, Lenis smoothing disables, parallax stops, and reveals fall back to gentle opacity fades.

### Example 2 — React SaaS Kanban Reorder + Drawer
**Stack:** `motion` (`motion/react`) only — **no Lenis, no GSAP needed!**
- Wrap app in `<MotionConfig reducedMotion="user">`.
- Use `layout` on task cards for smooth reflow on filter/sort changes and `AnimatePresence` for the slide-over detail drawer.
- Spring tuned crisp (`stiffness: 420, damping: 34`) so dragging and dismissing feel instant and grounded.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="02-ui-ux-planning.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/animation-quality-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="04-python-ppt-generation.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
