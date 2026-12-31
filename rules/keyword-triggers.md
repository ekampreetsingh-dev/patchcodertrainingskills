# Keyword Triggers (Mandatory Routing Map)

Canonical machine source: [`../references/keyword-triggers.json`](../references/keyword-triggers.json)

Match the user's prompt case-insensitively (plurals, derivatives, and Hinglish phrases count; separators optional). **On any match, load ONLY the matching playbook(s) — never dump the entire repository into context.**

| # | Category | Trigger Keywords (summary) | Load Playbook | Extracted Files | QA Gate |
| :-: | --- | --- | --- | --- | --- |
| **01** | Image Gen | image gen, ComfyUI, diffusers, Flux, LoRA, inpaint, upscale, banana-claude, ideogram, krea, hero image | `skills/01-image-generation.md` | `01-high-quality-image-generation/` | `evaluation/image-quality-checklist.md` |
| **02** | UI/UX Plan-First | website, landing page, dashboard, UI/UX, wireframe, mockup, design tokens, redesign, superpowers, impeccable, ui-ux-pro-max | `skills/02-ui-ux-planning.md` | `02-ui-ux-plan-before-implementing/` | `evaluation/ui-ux-quality-checklist.md` |
| **03** | Web Animations | animation, GSAP, ScrollTrigger, Motion, Framer Motion, Lenis, smooth scroll, parallax, 60fps, reduced motion | `skills/03-web-animations.md` | `03-web-animations/` | `evaluation/animation-quality-checklist.md` |
| **04** | Python PPT | `python-pptx`, OOXML, template fill, `slide_text`, `add_slide`, `validate.py`, `nbconvert`, `.ipynb` slides, Reveal.js | `skills/04-python-ppt-generation.md` | `04-python-ppt-gen/` | `evaluation/presentation-quality-checklist.md` |
| **05** | Advanced PPT | pptx, PowerPoint, presentation, pitch deck, slide deck, `PptxGenJS`, Slidev, speaker notes | `skills/05-advanced-presentation-generation.md` | `05-ppt-generation/` | `evaluation/presentation-quality-checklist.md` |
| **06** | Payment Gateways | payment, checkout, Razorpay, Stripe, webhook, HMAC, refund, subscription, UPI, idempotency, MCP pay | `skills/06-payment-gateway-integration.md` | `06-payment-gateway/` | `evaluation/payment-security-checklist.md` |
| **07** | Subtitles & Dubbing | subtitle, SRT, VTT, transcribe, diarize, WhisperX, dubbing, voice clone, Seamless, Coqui, XTTS, TTS | `skills/07-subtitles-and-auto-dubbing.md` | `07-subtitles-autodubbing-user-choice/` | `evaluation/dubbing-quality-checklist.md` |

## Multi-Category Tasks
When a request legitimately spans two domains (e.g., *"build a SaaS landing page with GSAP animations"*), load **both** playbooks (`02` + `03`), obey the stricter approval gate (`02` requires planning approval before coding!), and verify against both checklists.
