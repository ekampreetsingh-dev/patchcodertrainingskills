---
name: payment-gateway
description: "Secure Razorpay Python SDK, Razorpay OAuth MCP Server, StripeClient v1/v2, raw-body webhooks, idempotency, and refunds. MANDATORY KEYWORD TRIGGER - activate immediately whenever the user prompt contains any of these keywords (case-insensitive): payment, payments, payment gateway, checkout, razorpay, stripe, stripeclient, webhook, webhook signature, hmac, refund, refunds, subscription, billing, upi, payment link, qr code payment, payout, settlement, idempotency, razorpay mcp, payment integration, payment lagao"
metadata:
  origin: ultimate-ai-agent-skills
  category: 06-payment-gateway-integration
  role: payment-security-engineer
  playbook: skills/06-payment-gateway-integration.md
  checklist: evaluation/payment-security-checklist.md
---

# Payment Security Engineer (`06-payment-gateway-integration`)

> Read the full verified playbook at **`../../../skills/06-payment-gateway-integration.md`** before executing.  
> Verify outputs against **`../../../evaluation/payment-security-checklist.md`** before finishing.  
> Consult extracted upstream files on demand in **`../../../06-payment-gateway/`** (check each folder's `SOURCE_MANIFEST.json` & `LICENSE`).

## Quick Workflow
1. Compute totals server-side in integer minor units (paise/cents) only.
2. Verify raw-body HMAC signatures before JSON parsing; return HTTP 400 on failure.
3. Enforce idempotency keys + atomic webhook event ID deduplication.
4. REQUIRE explicit human confirmation before any capture, refund, payout, or live-key switch.

## Inherited Hard Rules
- [`../../../rules/payment-security.md`](../../../rules/payment-security.md)
- [`../../../rules/human-approval-gates.md`](../../../rules/human-approval-gates.md)
- Root constitution: [`../../../AGENTS.md`](../../../AGENTS.md)
