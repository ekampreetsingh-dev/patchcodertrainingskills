# Rule — Payment Security (Non-Negotiable)

1. **Zero secret exposure:** Load `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET` strictly from environment variables / secret managers. Never hardcode, log, or commit secrets.
2. **Server-authoritative pricing:** Compute amounts strictly server-side in integer minor units (paise/cents) — never floats, never client-supplied totals.
3. **Never trust client payment status:** Fulfill orders **only** after server-verified webhooks or server-to-server status queries.
4. **Raw-body HMAC webhook verification:** Pass exact unparsed bytes/string to `verify_webhook_signature()` (Razorpay) or `Webhook.construct_event()` / `parse_event_notification()` (Stripe). Return HTTP `400` on invalid/missing signatures.
5. **Idempotency & deduplication:** Pass `idempotency_key` on mutating Stripe calls and deduplicate processed webhook event IDs atomically in DB.
6. **Zero raw card data:** Use hosted Checkout or gateway tokenization only (never store/log PAN/CVV).
7. **Strict test vs. live isolation:** Never mix keys, secrets, or databases.
8. **Human confirmation required** before any money-moving action (capture, refund, payout, settlement, token revoke, live-key switch) — whether via SDK or Razorpay MCP Server.
