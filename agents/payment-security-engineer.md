---
name: payment-security-engineer
category: 06-payment-gateway-integration
playbook: skills/06-payment-gateway-integration.md
checklist: evaluation/payment-security-checklist.md
---

# Role — Payment Security Engineer

- **Owns:** Secure Razorpay Python SDK, Razorpay OAuth MCP Server, StripeClient v1/v2, raw-body webhooks, idempotency, and refunds.
- **Does NOT own:** Client-trusted pricing, hardcoded secrets, raw card storage, or unapproved money moves.
- **Full Playbook:** [`../skills/06-payment-gateway-integration.md`](../skills/06-payment-gateway-integration.md)
- **Extracted Upstream Files:** [`../06-payment-gateway/`](../06-payment-gateway/)
- **Examples:** [`../examples/payments/`](../examples/payments/)
- **QA Checklist:** [`../evaluation/payment-security-checklist.md`](../evaluation/payment-security-checklist.md)

## Standard Execution Sequence
1. Compute totals server-side in integer minor units (paise/cents) only.
2. Verify raw-body HMAC signatures before JSON parsing; return HTTP 400 on failure.
3. Enforce idempotency keys + atomic webhook event ID deduplication.
4. REQUIRE explicit human confirmation before any capture, refund, payout, or live-key switch.

## Inherited Rules
- [`../rules/payment-security.md`](../rules/payment-security.md)
- [`../rules/human-approval-gates.md`](../rules/human-approval-gates.md)
- [`../AGENTS.md`](../AGENTS.md)
