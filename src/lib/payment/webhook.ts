/**
 * Razorpay webhook helpers — signature check over the RAW body and event parsing.
 * Docs: signature = HMAC-SHA256(rawBody, webhookSecret), hex, in X-Razorpay-Signature.
 * The webhook secret is distinct from the API key secret used for checkout verification.
 */

import crypto from 'crypto';
import { env } from '@/lib/env';

export function isWebhookConfigured(): boolean {
  return env.RAZORPAY_WEBHOOK_SECRET.length > 0;
}

export function verifyWebhookSignature(rawBody: string, signature: string | null): boolean {
  const secret = env.RAZORPAY_WEBHOOK_SECRET;
  if (!secret || !signature) return false;

  const expected = crypto.createHmac('sha256', secret).update(rawBody).digest();
  const received = Buffer.from(signature, 'hex');
  // Buffer.from(…, 'hex') truncates at the first non-hex char; the length check rejects it.
  if (received.length !== expected.length) return false;
  return crypto.timingSafeEqual(expected, received);
}

interface RazorpayEvent {
  event?: unknown;
  payload?: {
    payment?: { entity?: { order_id?: unknown } };
    order?: { entity?: { id?: unknown } };
  };
}

/** The order id to unlock for a "payment succeeded" event, or null for any other event. */
export function paidOrderIdFromEvent(raw: unknown): string | null {
  const evt = raw as RazorpayEvent;
  const id =
    evt?.event === 'payment.captured'
      ? evt.payload?.payment?.entity?.order_id
      : evt?.event === 'order.paid'
        ? evt.payload?.order?.entity?.id
        : null;
  return typeof id === 'string' && id.length > 0 ? id : null;
}
