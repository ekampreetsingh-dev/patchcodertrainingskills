---
description: Run the Payment Security Engineer workflow (06-payment-gateway-integration) with mandatory approval gates and QA verification.
role: agents/payment-security-engineer.md
playbook: skills/06-payment-gateway-integration.md
---

# `/integrate-payments`

Activate role **[`payment-security-engineer`](../agents/payment-security-engineer.md)** and execute the workflow in **[`../skills/06-payment-gateway-integration.md`](../skills/06-payment-gateway-integration.md)**.

## Checklist Before Returning Done
1. Compute totals server-side in integer minor units (paise/cents) only.
2. Verify raw-body HMAC signatures before JSON parsing; return HTTP 400 on failure.
3. Enforce idempotency keys + atomic webhook event ID deduplication.
4. REQUIRE explicit human confirmation before any capture, refund, payout, or live-key switch.

- Final pass against **[`../evaluation/payment-security-checklist.md`](../evaluation/payment-security-checklist.md)**.
- Reference templates in **[`../examples/payments/`](../examples/payments/)** and extracted sources in **[`../06-payment-gateway/`](../06-payment-gateway/)**.
