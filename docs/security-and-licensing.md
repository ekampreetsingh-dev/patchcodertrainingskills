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

# Security & Licensing Guide

## 1. Software Code vs. AI Model Weight Licenses

One of the most costly mistakes teams make is assuming a permissive **code** license grants commercial rights to **downloaded AI model weights, custom nodes, or remote API outputs**.

### Summary Matrix (Verified 2026-12-30)

| Component / Repo | Code License | Model Weight / External License | Commercial Use Note |
| --- | --- | --- | --- |
| `Comfy-Org/ComfyUI` | **`GPL-3.0`** | Separate per checkpoint/LoRA/custom node | Running unmodified server/API is OK; distributing modified core source triggers GPL-3.0 copyleft. Audit every weight & custom node! |
| `huggingface/diffusers` | **`Apache-2.0`** | Separate per Hugging Face model card | Code is commercial-friendly; check each checkpoint card (e.g., RAIL-M, Apache-2.0, NC). |
| `quinteroac/comfy-agent-tools` | **`MIT`** | Vendored runtime + user-downloaded weights/APIs | Check `comfy-diffusion` upstream notices + each model profile & remote API ToS. |
| `thanhaq/interface-compass-skills` | **`MIT`** | N/A (Markdown) | Commercial use allowed with notice. |
| `scanadi/design-skill` | **`MIT`** | N/A (Markdown/Shell) | Commercial use allowed with notice. |
| `anthropics/skills` | Per-skill **`Apache-2.0`** | N/A (no root `LICENSE` file) | Confirmed Apache-2.0 in `skills/frontend-design/LICENSE.txt` and `skills/pptx/LICENSE.txt`. Check each subfolder individually. |
| `greensock/gsap-skills` | **`MIT`** | `gsap` npm package free post-Webflow acquisition | Former Club GSAP plugins (`SplitText`, `MorphSVG`, etc.) are free including commercial use; verify edge cases on `gsap.com/standard-license`. |
| `motiondivision/motion` | **`MIT`** | N/A | Core library commercial-friendly (separate paid Motion+ snippets carry their own terms). |
| `darkroomengineering/lenis` | **`MIT`** | N/A | Commercial use allowed with notice. |
| `scanny/python-pptx` | **`MIT`** | N/A | Commercial use allowed with notice. |
| `jupyter/nbconvert` | **`BSD-3-Clause`** | N/A (note Reveal.js own license) | Commercial use allowed with notice. |
| `gitbrent/PptxGenJS` | **`MIT`** | N/A | Commercial use allowed with notice. |
| `slidevjs/slidev` | **`MIT`** | N/A (check third-party themes) | Commercial use allowed with notice. |
| `razorpay/razorpay-python` | **`MIT`** | Razorpay merchant ToS | SDK is MIT; payment processing governed by merchant agreement. |
| `razorpay/razorpay-mcp-server` | **`MIT`** | Razorpay merchant ToS | SDK/server is MIT; OAuth remote mode avoids local secret storage. |
| `stripe/stripe-python` | **`MIT`** | Stripe Services Agreement | SDK is MIT; PCI & merchant rules apply to transactions. |
| `m-bain/whisperX` | **`BSD-2-Clause`** | `faster-whisper`, `wav2vec2`, `pyannote` cards | Code is BSD-2-Clause; verify gated `pyannote` & alignment model cards. |
| `facebookresearch/seamless_communication` | `MIT_LICENSE` (code) | **`CC-BY-NC-4.0`** (`LICENSE`, `SEAMLESS_LICENSE`) | **PROHIBITED for commercial use** on pretrained weights! Also follow `ACCEPTABLE_USE_POLICY`. |
| `coqui-ai/TTS` / `idiap/coqui-ai-TTS` | **`MPL-2.0`** | **XTTS-v1/v2 = `CPML` (NON-COMMERCIAL)** | Toolkit code allows commercial use (disclose changes to MPL files); **XTTS pretrained weights prohibit commercial use!** |

> *Legal Disclaimer:* This matrix is engineering guidance derived from repository license files verified on 2026-12-30, not formal legal advice. Consult qualified counsel before commercial launches involving copyleft (`GPL-3.0`, `MPL-2.0`) or AI model weight licenses.

---

## 2. Payment Security Rules (Non-Negotiable)

- **Secret Hygiene:** Keep `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `RAZORPAY_KEY_SECRET`, and `RAZORPAY_WEBHOOK_SECRET` strictly in server-side env vars / secret managers. Never commit `.env` files, paste secrets into chat/logs, or expose them in browser JS.
- **Server-Authoritative Pricing:** Compute order amounts in integer minor units (cents/paise) from trusted backend records—never from request bodies.
- **Raw-Body Webhook Verification:** Verify `Stripe-Signature` (`Webhook.construct_event` / `parse_event_notification`) and `X-Razorpay-Signature` (`verify_webhook_signature`) on the **exact raw request bytes/string** before parsing JSON.
- **Idempotency & Deduplication:** Send idempotency keys on mutating payment requests and store processed webhook event IDs uniquely in your database to prevent double-fulfillment or double-refunds.
- **Zero Raw Card Data:** Always use hosted Checkout or gateway tokenization elements—never collect, transmit, log, or store PAN/CVV numbers.
- **Human-in-the-Loop Gate:** Any action that moves money, refunds customers, triggers instant settlements, revokes tokens, or flips from `test` to `live` mode requires **explicit human confirmation**.

---

## 3. Supply-Chain & Execution Safety

- **ComfyUI Custom Nodes & Jupyter Notebooks:** Both execute arbitrary Python code. Inspect source repos/notebooks and obtain user approval before installing third-party custom nodes or running `nbconvert --execute` on untrusted notebooks.
- **OOXML Parsing Safety:** Always parse untrusted/template `.pptx` XML with `defusedxml` (never standard `xml.etree.ElementTree`, which is vulnerable to XML entity attacks and mangles OOXML namespaces).
- **MCP Principle of Least Privilege:** Prefer OAuth-authenticated remote MCP servers and read-only scopes during triage; never leave autonomous agents running unattended with live write access to financial APIs.

---

## 4. Voice Cloning, Deepfake & Copyright Ethics

- **Explicit Consent Mandatory:** Never clone, mimic, or synthesize an identifiable person's voice without verifiable, documented consent from the speaker.
- **Synthetic Media Disclosure:** Recommend clear labeling/metadata when delivering AI-generated imagery, audio, or dubbed video.
- **Respect Brand & Visual IP:** In UI/UX reference-to-implementation workflows, extract structural layout grammar and design principles—never copy proprietary logos, copyrighted photography, or protected brand assets.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
