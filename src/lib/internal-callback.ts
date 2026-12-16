/**
 * Verifies the FastAPI -> web callback (report finished). The caller signs
 * HMAC-SHA256("<unix seconds>.<raw body>") with INTERNAL_CALLBACK_SECRET, a secret used for
 * nothing else, so a leak can do no more than trigger the report-ready email (sent once).
 * The timestamp window stops an old capture being replayed later.
 */

import { createHmac, timingSafeEqual } from 'crypto';

export const CALLBACK_MAX_SKEW_SECONDS = 60;

export function verifyInternalCallback(opts: {
  secret: string;
  timestamp: string | null;
  signature: string | null;
  rawBody: string;
  nowMs?: number;
}): boolean {
  const { secret, timestamp, signature, rawBody } = opts;
  // An unconfigured secret must never validate anything.
  if (!secret || !timestamp || !signature || !/^\d{1,12}$/.test(timestamp)) return false;
  const nowSec = (opts.nowMs ?? Date.now()) / 1000;
  if (Math.abs(nowSec - Number(timestamp)) > CALLBACK_MAX_SKEW_SECONDS) return false;

  const expected = createHmac('sha256', secret).update(`${timestamp}.${rawBody}`).digest();
  const given = Buffer.from(signature, 'hex');
  return given.length === expected.length && timingSafeEqual(given, expected);
}
