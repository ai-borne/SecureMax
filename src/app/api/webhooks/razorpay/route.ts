/**
 * POST /api/webhooks/razorpay — server-to-server payment confirmation.
 *
 * Unlocks the paid report even if the buyer closed the tab before the browser-side
 * `verify` call. Unauthenticated by design: trust comes only from the HMAC signature
 * over the raw body (see lib/payment/webhook.ts). Always answers 2xx for a validly
 * signed event so Razorpay does not retry it forever.
 */

import { NextRequest, NextResponse } from 'next/server';
import {
  isWebhookConfigured,
  verifyWebhookSignature,
  paidOrderIdFromEvent,
} from '@/lib/payment/webhook';
import { unlockByOrderId } from '@/lib/payment/payment-service';
import { logWebhookSuccess, logWebhookFailure } from '@/lib/admin/webhook-service';

export async function POST(request: NextRequest) {
  if (!isWebhookConfigured()) {
    return NextResponse.json({ error: 'Webhook not configured' }, { status: 503 });
  }

  // Signature is over the exact bytes received — read as text, never re-serialised JSON.
  const rawBody = await request.text();
  if (!verifyWebhookSignature(rawBody, request.headers.get('x-razorpay-signature'))) {
    return NextResponse.json({ error: 'Invalid signature' }, { status: 400 });
  }

  let event: unknown;
  try {
    event = JSON.parse(rawBody);
  } catch {
    return NextResponse.json({ error: 'Invalid body' }, { status: 400 });
  }

  const orderId = paidOrderIdFromEvent(event);
  if (!orderId) return NextResponse.json({ received: true, ignored: true });

  const { unlocked } = await unlockByOrderId(orderId);
  if (unlocked) {
    await logWebhookSuccess('razorpay', 'webhook.payment');
  } else {
    await logWebhookFailure('razorpay', 'webhook.payment', 'No session found for paid order');
  }
  return NextResponse.json({ received: true });
}
