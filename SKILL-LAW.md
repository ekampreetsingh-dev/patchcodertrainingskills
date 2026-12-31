# SKILL-LAW.md — The Ten Non-Negotiables & Precedence Order

> **Counterpart to `NingX-EnggTeam`'s `DESIGN-LAW.md`**, tailored for multi-capability AI agents across all 7 domains in **Ultimate-AI-Agent-Skills**.

---

## The Ten Non-Negotiables

Enforced by [`hooks/safety-guard.py`](hooks/safety-guard.py) where mechanically possible, by [`rules/`](rules/) during planning, and by [`evaluation/`](evaluation/) before completion.

1. **Plan UI/UX before coding.** Never write production frontend code until discovery, IA, user flows, tokens, and wireframes/concepts are explicitly approved ([`rules/ui-ux-plan-first.md`](rules/ui-ux-plan-first.md)).
2. **Load only what the prompt needs.** Progressive disclosure — match keywords first, load 1–2 playbooks, never dump all 3,908 extracted files into context.
3. **Never fabricate APIs or flags.** Verify every command, endpoint, method, and path against `SOURCE_MANIFEST.json` or live upstream documentation.
4. **Zero hardcoded live secrets.** `sk_live_`, `rzp_live_`, `ghp_`, and `AKIA` keys are blocked at write time by `hooks/safety-guard.py`.
5. **Raw-body webhook HMAC & idempotency.** Server-authoritative integer minor-unit pricing, raw bytes signature check (`400` on failure), idempotency keys, zero raw card storage.
6. **Human approval on irreversible or money-moving actions.** Payments, refunds, payouts, live-key switches, multi-GB downloads, paid APIs, custom nodes, and template overwrites ALWAYS pause.
7. **60fps compositor-only motion with reduced-motion fallback.** Never ship `transition: all` or `outline: none` without `:focus-visible`. Honor `prefers-reduced-motion: reduce`.
8. **Separate code licenses from AI model weight licenses.** Never ship `CC-BY-NC-4.0` (`seamless_communication`) or `CPML` (`XTTS-v2`) weights in commercial products; use active fork **`idiap/coqui-ai-TTS`** (`coqui-tts`) over stale `coqui-ai/TTS`.
9. **Explicit voice consent.** Never clone or synthesize a real person's voice without verifiable consent — execute all 12 user-controlled dubbing steps.
10. **No "done" without verification.** Every task finishes with the matching checklist in [`evaluation/`](evaluation/), not guesswork.

---

## Precedence Order

When two documents appear to disagree, the **higher** item wins:

```text
1. Safety & legal obligations (secrets, PCI, voice consent, non-commercial weights)
2. AGENTS.md & SKILL-LAW.md (this file)
3. rules/*.md (domain hard rules & human-approval gates)
4. evaluation/*.md (pre-delivery verification checklists)
5. skills/01-*.md – skills/07-*.md (category playbooks)
6. plugin/skills/*/SKILL.md · agents/*.md · commands/*.md
7. Extracted upstream files (01-* – 07-*) — reference material only
```

---

## Quick Domain Matrix

| # | Domain | Role | Playbook | Hard Gate |
| :-: | --- | --- | --- | --- |
| **01** | Image Gen | `image-director` | `skills/01-image-generation.md` | Weights, paid APIs, custom nodes |
| **02** | UI/UX Plan-First | `ui-ux-architect` | `skills/02-ui-ux-planning.md` | Step 10 approval before code |
| **03** | Web Animations | `motion-engineer` | `skills/03-web-animations.md` | Compositor-only + reduced motion |
| **04** | Python PPT | `python-deck-engineer` | `skills/04-python-ppt-generation.md` | No template overwrite + `validate.py` |
| **05** | Advanced PPT | `presentation-director` | `skills/05-advanced-presentation-generation.md` | `apply_theme.js` + visual PNG QA |
| **06** | Payment Gateways | `payment-security-engineer` | `skills/06-payment-gateway-integration.md` | HMAC, idempotency, human confirm |
| **07** | Subtitles & Dubbing | `media-dubbing-engineer` | `skills/07-subtitles-and-auto-dubbing.md` | Steps 5/6/8/11 + consent + NC flag |
