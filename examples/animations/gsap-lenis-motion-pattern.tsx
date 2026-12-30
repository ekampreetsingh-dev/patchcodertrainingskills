/**
 * Reference Pattern: Coordinated Motion + GSAP ScrollTrigger + Lenis Smooth Scroll
 * Sources:
 *   - https://github.com/greensock/gsap-skills (MIT)
 *   - https://github.com/motiondivision/motion (MIT)
 *   - https://github.com/darkroomengineering/lenis (MIT)
 *
 * Role separation:
 *   - Lenis: page-level smooth scroll synced to GSAP's ticker (disabled if reduced motion)
 *   - GSAP + ScrollTrigger: scroll-linked hero/section choreography with useGSAP cleanup
 *   - Motion (`motion/react`): stateful UI tabs, modals, hover/tap springs
 */

"use client";

import { useEffect, useRef, useState } from "react";
import { MotionConfig, motion, AnimatePresence } from "motion/react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
import Lenis from "lenis";
import "lenis/dist/lenis.css";

gsap.registerPlugin(ScrollTrigger, useGSAP);

export function AnimatedShowcasePage() {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const [drawerOpen, setDrawerOpen] = useState(false);

  // 1. Single-ticker Lenis <-> ScrollTrigger sync (respects reduced motion)
  useEffect(() => {
    const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReduced) return;

    const lenis = new Lenis();
    lenis.on("scroll", ScrollTrigger.update);

    const onTick = (time: number) => lenis.raf(time * 1000);
    gsap.ticker.add(onTick);
    gsap.ticker.lagSmoothing(0);

    return () => {
      gsap.ticker.remove(onTick);
      lenis.destroy();
    };
  }, []);

  // 2. Scoped GSAP choreography (safe under React Strict Mode)
  useGSAP(
    () => {
      const mm = gsap.matchMedia();

      mm.add("(prefers-reduced-motion: no-preference)", () => {
        gsap.from(".hero-stagger", {
          y: 20,
          autoAlpha: 0,
          duration: 0.65,
          stagger: 0.08,
          ease: "power2.out",
        });

        gsap.to(".scroll-parallax", {
          yPercent: -12,
          ease: "none",
          scrollTrigger: {
            trigger: ".story-band",
            start: "top bottom",
            end: "bottom top",
            scrub: true,
          },
        });
      });

      mm.add("(prefers-reduced-motion: reduce)", () => {
        gsap.from(".hero-stagger", { autoAlpha: 0, duration: 0.25 });
      });

      return () => mm.revert();
    },
    { scope: containerRef }
  );

  return (
    <MotionConfig reducedMotion="user">
      <div ref={containerRef}>
        <section>
          <h1 className="hero-stagger">Purposeful Web Motion</h1>
          <p className="hero-stagger">Compositor-only transforms, clean teardown, accessible defaults.</p>
          <motion.button
            className="hero-stagger"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            transition={{ type: "spring", stiffness: 420, damping: 32 }}
            onClick={() => setDrawerOpen(true)}
          >
            Open details
          </motion.button>
        </section>

        <section className="story-band">
          <div className="scroll-parallax">Subtle GPU-composited scroll parallax</div>
        </section>

        <AnimatePresence>
          {drawerOpen && (
            <motion.aside
              data-lenis-prevent // allow native wheel scrolling inside modal/drawer
              initial={{ x: "100%", opacity: 0 }}
              animate={{ x: 0, opacity: 1 }}
              exit={{ x: "100%", opacity: 0 }}
              transition={{ type: "spring", stiffness: 360, damping: 34 }}
            >
              <button onClick={() => setDrawerOpen(false)}>Close</button>
            </motion.aside>
          )}
        </AnimatePresence>
      </div>
    </MotionConfig>
  );
}
