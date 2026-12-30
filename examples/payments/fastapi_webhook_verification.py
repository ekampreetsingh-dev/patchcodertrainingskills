"""
Reference Pattern: Secure FastAPI Webhook Handlers for Razorpay & Stripe
Sources:
  - https://github.com/razorpay/razorpay-python (MIT)
  - https://github.com/stripe/stripe-python (MIT)

Security Checklist Applied:
- Secrets loaded strictly from environment variables (NEVER hardcoded).
- Raw, unparsed HTTP request body passed to signature verification.
- Invalid or missing signatures rejected with HTTP 400.
- Idempotency deduplication hook prevents double-fulfillment on replay.
- Zero raw card data handled or logged.
"""

import os
from fastapi import FastAPI, HTTPException, Request
import razorpay
from razorpay.errors import SignatureVerificationError as RazorpaySigError
import stripe

app = FastAPI(title="Secure Payment Webhook Reference")

# Test-mode keys MUST be injected via env vars (e.g., rzp_test_*, sk_test_*)
razorpay_client = razorpay.Client(
    auth=(os.environ["RAZORPAY_KEY_ID"], os.environ["RAZORPAY_KEY_SECRET"])
)
razorpay_client.enable_retry(True)

stripe_client = stripe.StripeClient(os.environ["STRIPE_SECRET_KEY"])

# Replace with an atomic UNIQUE DB table in production!
_processed_event_ids: set[str] = set()


def _already_processed(event_id: str) -> bool:
    return event_id in _processed_event_ids


def _mark_processed(event_id: str) -> None:
    _processed_event_ids.add(event_id)


@app.post("/webhooks/razorpay")
async def razorpay_webhook(request: Request):
    raw_body = (await request.body()).decode("utf-8")
    sig_header = request.headers.get("X-Razorpay-Signature")
    event_id = request.headers.get("x-razorpay-event-id", "")

    if not sig_header:
        raise HTTPException(status_code=400, detail="Missing X-Razorpay-Signature")

    webhook_secret = os.environ["RAZORPAY_WEBHOOK_SECRET"]
    try:
        razorpay_client.utility.verify_webhook_signature(
            raw_body, sig_header, webhook_secret
        )
    except RazorpaySigError as exc:
        raise HTTPException(status_code=400, detail="Invalid Razorpay signature") from exc

    if event_id and _already_processed(f"rzp:{event_id}"):
        return {"status": "duplicate_ignored"}

    # Parse JSON ONLY AFTER signature verification passes, update order state atomically
    if event_id:
        _mark_processed(f"rzp:{event_id}")
    return {"status": "ok"}


@app.post("/webhooks/stripe")
async def stripe_webhook(request: Request):
    raw_body = await request.body()
    sig_header = request.headers.get("Stripe-Signature")

    if not sig_header:
        raise HTTPException(status_code=400, detail="Missing Stripe-Signature")

    webhook_secret = os.environ["STRIPE_WEBHOOK_SECRET"]
    try:
        # For v1 snapshot events:
        event = stripe.Webhook.construct_event(raw_body, sig_header, webhook_secret)
        # For v2 thin event notifications, use instead:
        # event = stripe_client.parse_event_notification(raw_body, sig_header, webhook_secret)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid payload") from exc
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid Stripe signature") from exc

    event_id = getattr(event, "id", "")
    if event_id and _already_processed(f"stripe:{event_id}"):
        return {"status": "duplicate_ignored"}

    # Perform monotonic DB state transition & fulfillment here
    if event_id:
        _mark_processed(f"stripe:{event_id}")
    return {"status": "ok"}
