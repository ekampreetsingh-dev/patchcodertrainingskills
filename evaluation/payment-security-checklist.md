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

# Payment Security & Reliability Checklist

**Mandatory gate** for every Razorpay, Stripe, or MCP payment implementation.  
**Related Skill:** [06-payment-gateway-integration.md](../skills/06-payment-gateway-integration.md)

## 1. Secret Management & Environment Isolation
- [ ] Zero API secrets or webhook secrets hardcoded in source code, client bundles, tests, logs, or git history
- [ ] `.env` is gitignored; `.env.example` contains placeholder variable names only
- [ ] Strict separation between **test/sandbox** (`sk_test_`, `rzp_test_`) and **live/production** (`sk_live_`, `rzp_live_`) keys, webhook secrets, and databases
- [ ] Public frontend code receives *only* public identifiers (`pk_...` / `RAZORPAY_KEY_ID`)

## 2. Server-Authoritative Pricing & PCI Posture
- [ ] All payment amounts calculated strictly **server-side** from trusted DB/catalog records in **integer minor units** (paise / cents) — never floats, never client-supplied totals
- [ ] Currency explicitly validated against allowed order currency
- [ ] **Zero raw card data** (PAN, CVV, expiry/track data) accepted, stored, or logged by backend or AI agent (use hosted Checkout / tokenized SDK elements only)

## 3. Webhook Verification & Idempotency
- [ ] Client-side success callback is treated as **UI hint only** — order fulfillment happens ONLY after server-verified webhook or server-to-server status verification
- [ ] Webhook signature verified cryptographically on the **raw unparsed request body** (`client.utility.verify_webhook_signature` for Razorpay; `stripe.Webhook.construct_event` / `client.parse_event_notification` for Stripe)
- [ ] Tampered or missing signatures rejected immediately with **HTTP `400`**
- [ ] Stripe mutations pass unique **`idempotency_key`** options
- [ ] Processed webhook event IDs stored uniquely in DB inside an atomic transaction (duplicate replay = safe `200 OK` no-op!)
- [ ] Out-of-order webhooks handled via monotonic state transitions (cannot downgrade `captured`/`succeeded` or double-grant access)

## 4. Error Handling, Refunds & Reconciliation
- [ ] Timeout/network ambiguity reconciles state by querying gateway order/payment ID *before* retrying
- [ ] Declined, abandoned, expired, partially refunded, fully refunded, and disputed states handled explicitly
- [ ] Refund endpoint protected by strong admin authentication + audit log (actor, reason, amount, timestamp, gateway refund ID)
- [ ] Razorpay/Stripe SDK retries enabled safely only on idempotent reads/keyed writes

## 5. MCP & Human-in-the-Loop Governance
- [ ] Remote Razorpay MCP configured via OAuth (`https://mcp.razorpay.com/mcp`) rather than hardcoded local keys whenever possible
- [ ] **Explicit human confirmation** obtained before ANY money-moving action (capture, refund, payout, instant settlement, revoke token, live-key switch)
- [ ] Automated test suite covers: valid webhook, tampered signature (`400`), duplicate event replay, amount mismatch rejection, and refund flow (in test mode)

<!-- anim-footer:start -->

<img src="../assets/section-divider.svg" alt="" width="100%"/>

<p align="center"><a href="../README.md">← Back to Ultimate-AI-Agent-Skills</a></p>

<p align="center">
  <img src="../assets/footer-banner.svg" alt="Ultimate-AI-Agent-Skills Footer" width="100%"/>
</p>
<!-- anim-footer:end -->
