<!-- anim-header:start -->
<p align="center">
  <img src="../assets/docs-banner.svg" alt="Documentation Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="architecture.md">Architecture</a> •
  <a href="agent-integration-guide.md">Integration</a> •
  <a href="learning-roadmap.md">Roadmap</a> •
  <a href="security-and-licensing.md">Security &amp; Licensing</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Wave 2 Deep-Dive: Agent Core Skills, Browser Testing, Evals & Commercial-Safe TTS

After live web research and GitHub API verification on **2026-12-31**, **14 additional production repositories** (`3,443` files, `44.11 MB`) were extracted to close the biggest real-world gaps for launching a global multi-capability AI agent — bringing the repo to **8 folders · 44 extracted entries · 7,351 real files (`121.80 MB`)**.

> Note: The original `skills/` directory intentionally stays at **exactly 7 primary `.md` playbooks** (enforced by CI) so the core library contract stays clean.

---

## 1. New Meta-Layer Folder: `08-agent-core-skills-mcp-and-evals/`

Equips your agent with the **standards, package manager, browser QA, and evaluation/red-teaming harnesses** needed across *every* domain:

| Folder | Upstream Repo | Stars | License | Why It Matters |
| --- | --- | ---: | --- | --- |
| `agentskills-spec/` | [`agentskills/agentskills`](https://github.com/agentskills/agentskills) | 28,589 | `Apache-2.0` | Official open `SKILL.md` format specification (`agentskills.io`) |
| `vercel-skills-cli/` | [`vercel-labs/skills`](https://github.com/vercel-labs/skills) | 45,891 | `MIT` | Official `npx skills` CLI / `skills.sh` package manager |
| `openai-skills/` | [`openai/skills`](https://github.com/openai/skills) | 30,943 | Per-skill | Official OpenAI Codex skills catalog & patterns |
| `playwright-mcp/` | [`microsoft/playwright-mcp`](https://github.com/microsoft/playwright-mcp) | 41,709 | `Apache-2.0` | Deterministic accessibility-tree browser MCP automation & QA |
| `playwright-cli/` | [`microsoft/playwright-cli`](https://github.com/microsoft/playwright-cli) | 16,299 | `Apache-2.0` | Token-efficient browser CLI + Agent Skills for coding agents |
| `promptfoo/` | [`promptfoo/promptfoo`](https://github.com/promptfoo/promptfoo) | 29,084 | `MIT` | CI/CD prompt/agent evals, RAG checks & automated red-teaming (sparse docs/examples) |
| `inspect_ai/` | [`UKGovernmentBEIS/inspect_ai`](https://github.com/UKGovernmentBEIS/inspect_ai) | 3,727 | `MIT` | UK AISI sandboxed multi-turn agent benchmarking (sparse docs/examples) |

---

## 2. Critical Upgrades Added Inside Folders 02, 03, 05, 06 & 07

| Folder | Added Repo | Stars | License | Gap Closed |
| --- | --- | ---: | --- | --- |
| `02-ui-ux-plan-before-implementing/` | [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) | 36,583 | Per-skill | Official `web-design-guidelines`, React/Next.js perf & deploy skills |
| `02-ui-ux-plan-before-implementing/` | [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) | 127,648 | `MIT` | Production code review, TDD & requirements engineering |
| `03-web-animations/` | [`remotion-dev/skills`](https://github.com/remotion-dev/skills) | 10,683 | Check `LICENSE` | Official React programmatic video & motion-graphics skills |
| `05-ppt-generation/` | [`marp-team/marp-cli`](https://github.com/marp-team/marp-cli) | 3,987 | `MIT` | Clean Markdown → PPTX / PDF / HTML presentation CLI docs & converter |
| `06-payment-gateway/` | [`stripe/ai`](https://github.com/stripe/ai) | 2,181 | `MIT` | Official Stripe AI plugins, skills & remote MCP (`https://mcp.stripe.com`) — **replaces deprecated `@stripe/agent-toolkit`** |
| `07-subtitles-autodubbing-user-choice/` | [`hexgrad/kokoro`](https://github.com/hexgrad/kokoro) | 11,278 | **`Apache-2.0`** | **Commercial-safe** 82M open-weight TTS alternative to CPML XTTS! |
| `07-subtitles-autodubbing-user-choice/` | [`resemble-ai/chatterbox`](https://github.com/resemble-ai/chatterbox) | 29,441 | **`MIT`** | **Commercial-safe MIT** expressive zero-shot multilingual voice cloning (verify speaker consent & any bundled prompt audio!) |

---

## 3. Commercial-Use Alert for Folder 07 (Updated!)

You now have a **clear commercial-friendly TTS path** inside `07-subtitles-autodubbing-user-choice/`:
- **Commercial OK (with attribution & explicit speaker consent):** `hexgrad/kokoro` (**`Apache-2.0`**) and `resemble-ai/chatterbox` (**`MIT`**).
- **Non-Commercial Weights Only:** `facebookresearch/seamless_communication` (**`CC-BY-NC-4.0`**) and Coqui `XTTS` weights (**`CPML`** via `coqui-ai/TTS` or `idiap/coqui-ai-TTS`).

*(Large external link reference: [`Comfy-Org/workflow_templates`](https://github.com/Comfy-Org/workflow_templates) — MIT, `1,642★`, skipped from cloning because repo size is **7.02 GB**.)*

<!-- anim-footer:start -->
<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
