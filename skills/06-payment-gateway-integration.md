<!-- anim-header:start -->
<p align="center">
  <img src="../assets/skill-06-payments.svg" alt="Skill 06 Animated Header" width="100%"/>
</p>

<p align="center">
  <a href="../README.md">🏠 Home</a> •
  <a href="../evaluation/payment-security-checklist.md">✅ QA Checklist</a> •
  <a href="../examples/payments/">🧪 Examples</a> •
  <a href="../RESEARCH_METHODOLOGY.md">📊 Verification Matrix</a>
</p>

<img src="../assets/section-divider.svg" alt="" width="100%"/>
<!-- anim-header:end -->

# Skill 06 — Payment Gateway Integration

> **Category ID:** `06-payment-gateway-integration`  
> **Primary Repositories:** 3 (verified 2026-12-30 via GitHub API)  
> **Repository Mix:** 2 Official Payment SDKs · 1 Official MCP Server (Go)  
> **Companion Checklist:** [payment-security-checklist.md](../evaluation/payment-security-checklist.md) · **Examples:** [examples/payments/](../examples/payments/)

> [!CAUTION]
> **Financial Safety Mandate:** Payment integrations handle real money and legally regulated data. **Never** expose API secrets, **never** trust client-side payment status, **always** verify webhook signatures against raw request bodies, **always** use idempotency keys where supported, **never** store raw card numbers/CVVs, and **require explicit human confirmation before any live money-moving action** (captures, refunds, payouts, instant settlements, or switching from test to live keys).

---

## A. Category Overview

### Purpose
Equip an AI agent to design, implement, audit, and operate secure, production-ready payment integrations using **Razorpay** (official Python SDK + official Go MCP server) and **Stripe** (official Python SDK)—covering server-side order/intent creation, hosted checkout, cryptographic webhook verification, state reconciliation, refunds, retries, idempotency, and strict test/live environment isolation.

### What the AI Agent Should Be Capable Of Doing
- Creating orders, payment intents, Checkout Sessions, and payment links strictly **server-side** using server-authoritative pricing (never accepting client-supplied amounts!).
- Integrating hosted/standard checkouts (Razorpay Standard Checkout, Stripe Checkout) cleanly without touching raw card PAN/CVV data (PCI-DSS SAQ-A posture).
- Verifying webhook signatures cryptographically against the **raw, unparsed HTTP request body** before trusting or persisting any payment state transition.
- Implementing robust payment state machines (`created` → `authorized` / `pending` → `captured` / `succeeded` → `partially_refunded` / `refunded` / `failed` / `disputed`) with **idempotent** event handlers.
- Implementing refund workflows, error handling, retry policies, and clean reconciliation logging.
- Strictly separating **test/sandbox** vs. **live/production** keys, webhook secrets, and MCP connections.
- Using **Razorpay MCP Server** safely for developer workflows (`detect_stack`, `integrate_razorpay_checkout`, read-only payment/order/settlement inspection) with explicit human confirmation on write/money-moving tools.

### Expected Input and Output

| Direction | Artifacts |
| --- | --- |
| **Input** | Target gateway(s) (Razorpay, Stripe, or dual), business model (one-time, subscription, marketplace, UPI/QR), backend framework (FastAPI, Flask, Django), currency & region, environment (`test` vs `live` explicitly stated) |
| **Output** | Server-side SDK integration code, checkout client snippet (publishable/key_id only), raw-body webhook verification endpoint, `.env.example` (zero real secrets!), state-transition & refund handlers, automated test cases, and security checklist sign-off |

### Important Limitations
- **SDKs do NOT handle PCI compliance automatically if you build custom card inputs:** Prefer hosted Checkout / tokenized SDK elements so raw card details never touch your server.
- **MCP remote vs. local tool availability:** Razorpay's hosted remote MCP server (`https://mcp.razorpay.com/mcp`) intentionally excludes certain sensitive tools (`create_refund`, `close_qr_code`, `create_instant_settlement`, `create_registration_link`).
- **Regional regulations & tax:** UPI/eMandate/INR workflows (Razorpay), GST/VAT invoicing, SCA/3DS2, and payout KYC require business-level legal/compliance verification outside SDK code.

---

## B. Three GitHub Repositories

### 1. razorpay / razorpay-python

1. **Repository name:** `razorpay/razorpay-python` *(Classification: Official Python SDK)*
2. **Original GitHub URL:** https://github.com/razorpay/razorpay-python
3. **Main purpose:** Official Python bindings for interacting programmatically with the Razorpay REST API (orders, payments, refunds, subscriptions, payment links, UPI, QR codes, settlements, disputes, and signature verification).
4. **Important features:**
   - **31 documented API resources** inside `documents/`: Account, Addon, Item, Customer, Device Activity, POS Gateway Integration, Token, Fund, Order, Payments, Settlements, Refunds, Invoice, Subscriptions, Payment Links, Smart Collect (`virtualAccount.md`), Route (`transfer.md`), QR Code, Emandate, Cards, Paper NACH, UPI, Register Emandate/NACH, Payment Verification, Product Configuration, Stakeholder, Webhook, Document, Dispute, IIN.
   - Built-in retry control: `client.enable_retry(True)`.
   - App identification telemetry: `client.set_app_details({"title": "...", "version": "..."})`.
   - Cryptographic signature helpers under `client.utility`: `verify_webhook_signature()` and payment signature verification using HMAC-SHA256.
   - Includes `AGENTS.md` and `CLAUDE.md` in repository root.
5. **Technologies and frameworks:** Python, `requests`, HMAC-SHA256 (`hmac`, `hashlib`), REST JSON APIs.
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   ```bash
   pip install razorpay
   ```
7. **API and integration information:**
   ```python
   import os
   import razorpay
   from razorpay.errors import SignatureVerificationError

   client = razorpay.Client(
       auth=(os.environ["RAZORPAY_KEY_ID"], os.environ["RAZORPAY_KEY_SECRET"])
   )
   client.enable_retry(True)

   # 1. Server-side order creation (amount in smallest currency unit: paise for INR!)
   order = client.order.create({
       "amount": 49900,  # INR 499.00 — computed server-side from catalog!
       "currency": "INR",
       "receipt": "order_rcptid_1001",
   })

   # 2. Webhook signature verification (raw request body string/bytes!)
   def handle_webhook(raw_body: str, signature_header: str) -> bool:
       webhook_secret = os.environ["RAZORPAY_WEBHOOK_SECRET"]
       try:
           client.utility.verify_webhook_signature(
               raw_body, signature_header, webhook_secret
           )
           return True
       except SignatureVerificationError:
           return False
   ```
   *(Never pass parsed/re-serialized JSON dicts to `verify_webhook_signature` — whitespace or key reordering breaks HMAC-SHA256 verification!)*
8. **Important folders and files:**
   - `razorpay/` (client, resources, utility, errors)
   - `documents/` (31 official resource Markdown guides including `order.md`, `payment.md`, `refund.md`, `paymentVerfication.md`, `webhook.md`, `subscription.md`, `upi.md`)
   - `tests/`, `setup.py`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `LICENSE`
9. **Best implementation examples:**
   - Checking `documents/paymentVerfication.md` and `documents/webhook.md` directly inside the repo for exact resource signatures.
   - Verifying **both** Checkout callback signature (`razorpay_order_id|razorpay_payment_id`) and asynchronous webhook (`X-Razorpay-Signature`), treating the **webhook** as the authoritative fulfillment source.
10. **How an AI agent can use it:**
    - Use as the canonical backend SDK for Indian/INR payments (UPI, Cards, Netbanking, Wallets, QR, Subscriptions, Route).
    - Always check exact parameter names in `documents/*.md` before writing calls.
    - Store `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, and `RAZORPAY_WEBHOOK_SECRET` strictly in environment variables or a secret manager.
11. **Strengths and limitations:**
    - *Strengths:* Official Razorpay SDK, actively maintained (pushed `2026-12-27`, default branch `master`, 177★), comprehensive 31-resource docs, MIT licensed, built-in retry & HMAC helpers.
    - *Limitations:* Synchronous HTTP client (use async worker/threadpool inside async FastAPI endpoints); note repo doc filename typo `paymentVerfication.md` when linking.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for commercial software (note Razorpay payment processing fees and merchant terms apply separately to transactions).
13. **Documentation links:**
    - Repository: https://github.com/razorpay/razorpay-python
    - Razorpay API Docs: https://razorpay.com/docs/api/
    - Webhooks Docs: https://razorpay.com/docs/webhooks/
    - Dashboard Keys: https://dashboard.razorpay.com/#/app/keys

---

### 2. razorpay / razorpay-mcp-server

1. **Repository name:** `razorpay/razorpay-mcp-server` *(Classification: Official Model Context Protocol [MCP] Server)*
2. **Original GitHub URL:** https://github.com/razorpay/razorpay-mcp-server
3. **Main purpose:** Official Go-based **Model Context Protocol (MCP)** server connecting AI assistants/agents (Cursor, Claude Desktop, VS Code, agentic workflows) directly to Razorpay APIs and checkout integration helpers.
4. **Important features (45 verified tools in `README.md`):**
   - **Payments (8):** `capture_payment`, `fetch_payment`, `fetch_payment_card_details`, `fetch_all_payments`, `update_payment`, `initiate_payment`, `resend_otp`, `submit_otp`.
   - **Payment Links (6):** `create_payment_link`, `create_payment_link_upi`, `fetch_all_payment_links`, `fetch_payment_link`, `send_payment_link`, `update_payment_link`.
   - **Orders (5):** `create_order`, `fetch_order`, `fetch_all_orders`, `update_order`, `fetch_order_payments`.
   - **Refunds (6):** `create_refund` *(local only ❌ remote)*, `fetch_refund`, `fetch_all_refunds`, `update_refund`, `fetch_multiple_refunds_for_payment`, `fetch_specific_refund_for_payment`.
   - **QR Codes (7):** `create_qr_code`, `fetch_qr_code`, `fetch_all_qr_codes`, `fetch_qr_codes_by_customer_id`, `fetch_qr_codes_by_payment_id`, `fetch_payments_for_qr_code`, `close_qr_code` *(local only ❌ remote)*.
   - **Settlements & Payouts (8):** `fetch_all_settlements`, `fetch_settlement_with_id`, `fetch_settlement_recon_details`, `create_instant_settlement` *(local only ❌ remote)*, `fetch_all_instant_settlements`, `fetch_instant_settlement_with_id`, `fetch_all_payouts`, `fetch_payout_by_id`.
   - **Tokens & Registration Links (3):** `fetch_tokens`, `revoke_token`, `create_registration_link` *(local only ❌ remote)*.
   - **AI Integration Helpers (2):** `detect_stack` (detects project framework), `integrate_razorpay_checkout` (generates end-to-end Razorpay Standard Checkout code!).
5. **Technologies and frameworks:** Go (`go.mod`, `cmd/`, `pkg/razorpay/`), Model Context Protocol (MCP), OAuth (remote server), Docker (`razorpay/mcp`), Node.js `npx` (`mcp-remote@0.18.3`).
6. **Installation instructions:** *(verified directly from repository `README.md`)*
   - **Remote MCP Server (Recommended — OAuth, zero infra):**
     ```json
     {
       "mcpServers": {
         "rzp-mcp-server": {
           "command": "npx",
           "args": [
             "-y",
             "mcp-remote@0.18.3",
             "https://mcp.razorpay.com/mcp"
           ]
         }
       }
     }
     ```
   - **VS Code format:**
     ```json
     {
       "mcp": {
         "servers": {
           "razorpay-remote": {
             "command": "npx",
             "args": ["-y", "mcp-remote@0.18.3", "https://mcp.razorpay.com/mcp"]
           }
         }
       }
     }
     ```
   - **Local MCP Server:** Self-host via public Docker image `razorpay/mcp` (or pinned tag like `razorpay/mcp:v1.0.0`) with local API keys when local-only tools are required.
7. **API and integration information:**
   - Remote server authenticates via **OAuth** (browser sign-in to Razorpay Dashboard) — no hardcoded API secrets in JSON config!
   - **Remote-excluded tools (local Docker only):** `create_refund`, `close_qr_code`, `create_instant_settlement`, `create_registration_link`.
8. **Important folders and files:**
   - `cmd/`, `pkg/razorpay/` (`orders.go`, `payments.go`, `payment_links.go`, `refunds.go`, `qr_codes.go`, `settlements.go`, `payouts.go`, `tokens.go`, `registration_links.go`, `integrations/`, `server.go`, `tools.go`, `tools_params.go`, `id_patterns.go`, `mock/`)
   - `Dockerfile`, `.goreleaser.yaml`, `Makefile`, `SECURITY.md`, `AGENTS.md`, `README.md`, `LICENSE`
9. **Best implementation examples:**
   - Running `detect_stack` → `integrate_razorpay_checkout` inside Cursor/VS Code to scaffold framework-accurate checkout code, then reviewing security before committing.
   - Using read-only tools (`fetch_order`, `fetch_payment`, `fetch_settlement_recon_details`) for finance support triage and anomaly investigation.
10. **How an AI agent can use it:**
    - Prefer **read-only inspection & code-scaffolding helpers** by default.
    - **HARD STOP & confirm with the human** (amount, currency, ID, environment `test`/`live`) before invoking *any* state-changing or money-moving tool (`capture_payment`, `initiate_payment`, `create_refund`, `create_instant_settlement`, `revoke_token`, `create_payment_link`, `close_qr_code`).
11. **Strengths and limitations:**
    - *Strengths:* Official Razorpay MCP server (235★, pushed `2026-12-27`, default branch `main`), OAuth remote mode avoids pasting secrets into editor configs, MIT licensed, includes framework checkout helper tools.
    - *Limitations:* Giving an LLM direct write access to live payment APIs is high-risk without strict human-in-the-loop approval gates; 4 sensitive tools intentionally unavailable in remote mode.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free to use, self-host, and extend commercially (standard Razorpay platform & security terms apply).
13. **Documentation links:**
    - Repository: https://github.com/razorpay/razorpay-mcp-server
    - Security Policy: https://github.com/razorpay/razorpay-mcp-server/blob/main/SECURITY.md
    - Docker Hub: https://hub.docker.com/r/razorpay/mcp
    - MCP Specification: https://modelcontextprotocol.io/introduction

---

### 3. stripe / stripe-python

1. **Repository name:** `stripe/stripe-python` *(Classification: Official Python SDK)*
2. **Original GitHub URL:** https://github.com/stripe/stripe-python
3. **Main purpose:** Official Python client library for the Stripe API—supporting global payments (`PaymentIntent`, `Checkout`), subscriptions/billing, Connect marketplaces, Radar fraud tools, Tax, Terminal, Disputes, Refunds, and both v1 snapshot and v2 thin event webhooks.
4. **Important features:**
   - Modern **`StripeClient`** interface (`stripe/_stripe_client.py`) with isolated configuration per client instance, typed params/responses (`py.typed`), and clean `v1`/`v2` service namespaces (`client.v1.*`, `client.v2.*`).
   - Built-in **idempotency** support (`options={"idempotency_key": "..."}` / `idempotency_key=...`) and automatic retry configuration.
   - **Webhook verification** for both v1 snapshot events (`stripe.Webhook.construct_event()`) and v2 thin event notifications (`client.parse_event_notification()`), validating HMAC signature + timestamp tolerance to defeat replay attacks.
   - Massive modular domain coverage (`billing/`, `checkout/`, `connect`, `entitlements/`, `financial_connections/`, `identity/`, `issuing/`, `radar/`, `reporting/`, `tax/`, `terminal/`, `treasury/`, `v2/`).
   - Built-in `test_helpers` for simulating test-mode clocks and webhook lifecycle events safely.
5. **Technologies and frameworks:** Python, full type annotations (`py.typed`), HTTPS/TLS REST clients (`_http_client.py`), Stripe API `v1` and `v2`.
6. **Installation instructions:**
   ```bash
   pip install stripe
   ```
7. **API and integration information:** *(verified against modern `stripe-python` `StripeClient` API)*
   ```python
   import os
   import stripe

   client = stripe.StripeClient(os.environ["STRIPE_SECRET_KEY"])
   ENDPOINT_SECRET = os.environ["STRIPE_WEBHOOK_SECRET"]

   # 1. Server-side PaymentIntent or Checkout Session with idempotency key
   intent = client.v1.payment_intents.create(
       params={"amount": 2500, "currency": "usd", "automatic_payment_methods": {"enabled": True}},
       options={"idempotency_key": "order-1001-intent-v1"},
   )

   # 2a. Verify v1 snapshot webhook (raw bytes body!)
   event = stripe.Webhook.construct_event(raw_body, sig_header, ENDPOINT_SECRET)

   # 2b. Verify v2 thin event notification (raw bytes body!)
   event_notification = client.parse_event_notification(raw_body, sig_header, ENDPOINT_SECRET)
   ```
   *(Always catch `ValueError` for invalid payload and `stripe.SignatureVerificationError` / `stripe.error.SignatureVerificationError` depending on version, returning HTTP `400`!)*
8. **Important folders and files:**
   - `stripe/` (`_stripe_client.py`, `_webhook.py`, `_event_notification_handler.py`, `_v1_services.py`, `_v2_services.py`, `_payment_intent_service.py`, `_checkout_service.py`, `_refund_service.py`, `_subscription_service.py`, `checkout/`, `billing/`, `v2/`, `params/`, `py.typed`)
   - `README.md`, `CHANGELOG.md`, `LICENSE`, `pyproject.toml`, `tests/`
9. **Best implementation examples:**
   - Hosted Stripe Checkout Session created server-side using Stripe Price IDs (`price_...`) + fulfilling orders asynchronously inside `checkout.session.completed` webhook handler after signature verification and database idempotency check (`event.id` deduplication table).
   - Refund flow via `client.v1.refunds.create()` with an idempotency key tied to the internal refund request ID.
10. **How an AI agent can use it:**
    - Prefer **`StripeClient`** over legacy global `stripe.api_key = ...` mutation for new Python projects (safer in multi-tenant/concurrent apps and better typed).
    - Always check whether the webhook is a **v1 snapshot event** (`Webhook.construct_event`) or a **v2 event notification** (`client.parse_event_notification`).
    - Use `sk_test_...` / Stripe CLI (`stripe listen --forward-to ...`) strictly during development and testing.
11. **Strengths and limitations:**
    - *Strengths:* Gold-standard global payments SDK, super active (2,067★, pushed `2026-12-30`, default branch `master`), full type hints, clean `StripeClient` v1/v2 architecture, replay-safe webhook verification, MIT licensed.
    - *Limitations:* Merchant account availability varies by country (pair with Razorpay for India domestic UPI/eMandate workflows); evolving v1/v2 surfaces require checking installed SDK version.
12. **Licence and commercial-use considerations:**
    - **`MIT` License** — free for commercial software (Stripe transaction fees, PCI obligations, and Services Agreement apply separately).
13. **Documentation links:**
    - Repository: https://github.com/stripe/stripe-python
    - Stripe API Reference: https://docs.stripe.com/api
    - Stripe Webhooks Guide: https://docs.stripe.com/webhooks
    - Thin Events / v2 Notifications: https://docs.stripe.com/event-destinations

---

## C. Agent Skill Instructions

### 1. When to Activate This Skill
Activate when implementing, reviewing, debugging, or automating checkout, orders, subscriptions, payment links, webhooks, refunds, reconciliation, or MCP payment tools with Razorpay or Stripe.

### 2. Mandatory Security Rules (Non-Negotiable)
1. **Never expose API secrets** (`RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`) in frontend code, client bundles, git commits, logs, or chat output.
2. **Never trust client-side prices or payment statuses** — compute totals server-side from authoritative DB/catalog records and fulfill orders **only** after server-verified webhooks or server-to-server status checks.
3. **Always verify webhook signatures on the raw request body** before parsing JSON; reject invalid signatures with HTTP `400`.
4. **Always enforce idempotency** — send `idempotency_key` on Stripe mutations and deduplicate processed webhook event IDs (`event.id` / Razorpay `x-razorpay-event-id`) in your database inside a transaction.
5. **Never store raw card data** (PAN, CVV, full magnetic stripe) — use hosted Checkout or gateway tokenization only.
6. **Strictly isolate `test` and `live` environments** — never mix keys, webhook secrets, or database records.
7. **Require explicit human confirmation** for *every* money-moving action (captures, refunds, payouts, settlements, charging stored mandates, or switching to live keys).

### 3. How to Plan & Execute the Workflow
1. Identify gateway(s), currency/region, flow (one-time vs. recurring), and existing framework.
2. Design **server-side endpoints**: `POST /orders` (or `/checkout-session`), `POST /webhooks/<gateway>` (raw body, signature verified, idempotent, fast `200 OK`), `GET /orders/:id` (read-only status from DB), `POST /refunds` (authenticated admin-only + human confirmation).
3. Implement client integration using **only public keys** (`RAZORPAY_KEY_ID` / `pk_test_...`) and hosted Checkout UI.
4. Model explicit **payment state transitions** so duplicate/out-of-order webhooks cannot downgrade a `captured`/`succeeded` order or double-fulfill it!
5. Provide `.env.example` with placeholder names only, unit tests for valid + **invalid** webhook signatures, duplicate webhook replay tests, and amount mismatch tests.

### 4. Which Tools and Libraries to Select

| Scenario | Recommended Tool | Notes |
| --- | --- | --- |
| India domestic payments (UPI, Cards, Netbanking, QR, Route) | `razorpay/razorpay-python` | Use `documents/*.md` + HMAC webhook check |
| AI-assisted Razorpay checkout scaffolding & read-only ops | `razorpay/razorpay-mcp-server` | Remote OAuth recommended; gate all write tools |
| Global cards, SaaS billing, Connect marketplaces, multi-currency | `stripe/stripe-python` (`StripeClient`) | Use `idempotency_key` + `Webhook.construct_event` / `parse_event_notification` |

### 5. How to Validate the Result
Complete every item in [evaluation/payment-security-checklist.md](../evaluation/payment-security-checklist.md), including testing bad signatures (`400`), duplicate event replay (no double fulfillment), timeout/retry handling, and secret-scanning the git diff.

### 6. How to Handle Failures
- **Webhook signature failure:** Confirm middleware didn't pre-parse JSON or alter encoding/whitespace; verify right secret for `test` vs `live` endpoint.
- **Ambiguous network timeout on payment/refund:** Do **NOT** retry blindly without an idempotency key! Query the gateway by order/receipt/payment ID first to reconcile true state.
- **Out-of-order webhooks** (e.g., `payment.captured` arrives before `order.paid`): Handle gracefully using idempotent monotonic state transitions.

### 7. When Human Approval Is Required
- **ALWAYS** before capturing, refunding, voiding, settling, or initiating any live payment/payout (via SDK, script, or Razorpay MCP tool).
- **ALWAYS** before deploying live API keys (`rzp_live_...`, `sk_live_...`) or changing webhook URLs in production dashboards.
- **ALWAYS** before modifying pricing/tax calculation logic or refund policy rules.

---

## D. Quality Standards

- [ ] Zero hardcoded secrets; `.env.example` uses placeholders only; `.env` is gitignored
- [ ] All amounts computed server-side in integer minor units (paise/cents) — never floating point!
- [ ] Raw-body webhook signature verified cryptographically; bad signatures return HTTP `400`
- [ ] Event deduplication + idempotency keys implemented (no double-charging or double-fulfillment)
- [ ] Zero raw card PAN/CVV handling or logging
- [ ] Clean test vs. live separation documented
- [ ] All error, declined, timeout, partial-refund, and dispute states handled explicitly

---

## E. Practical Examples

### Example 1 — FastAPI + Razorpay Checkout & Verified Webhook
**User prompt:** *"Add a secure Razorpay one-time checkout and webhook handler in FastAPI for INR course purchases."*

**Agent workflow:**
1. Create `.env.example` (`RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`).
2. `POST /api/orders`: look up course price on the server (in integer **paise**), create Razorpay order, store `pending` order row in DB.
3. `POST /api/webhooks/razorpay`: read `raw_body = (await request.body()).decode("utf-8")` + `request.headers.get("X-Razorpay-Signature")` → verify via `client.utility.verify_webhook_signature()` → deduplicate `x-razorpay-event-id` → atomically mark order `paid` & grant access → return `200 OK`.
4. Add tests mocking valid signature, tampered body (`400`), and duplicate delivery (idempotent no-op).

### Example 2 — Stripe SaaS Billing with `StripeClient`
**User prompt:** *"Implement Stripe Checkout + idempotent refund helper in Python using test mode."*

**Agent workflow:**
1. Initialize `client = stripe.StripeClient(os.environ["STRIPE_SECRET_KEY"])` (verify `sk_test_` prefix in dev guard!).
2. Create Checkout Session referencing server-side Price ID (`mode="subscription"` or `"payment"`).
3. Verify `checkout.session.completed` with `stripe.Webhook.construct_event(raw_body, sig, whsec)` and deduplicate `event.id`.
4. Implement admin-only refund helper requiring explicit confirmation flag and passing `options={"idempotency_key": f"refund-{request_id}"}`.

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="05-advanced-presentation-generation.md">← Previous</a> &nbsp;•&nbsp; <a href="../README.md">Home</a> &nbsp;•&nbsp; <a href="../evaluation/payment-security-checklist.md">QA Checklist</a> &nbsp;•&nbsp; <a href="07-subtitles-and-auto-dubbing.md">Next →</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
