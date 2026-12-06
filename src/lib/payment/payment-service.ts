/**
 * Payment business logic — separated from the route handler.
 * Handles DB persistence for payment unlock and webhook idempotency.
 *
 * Idempotency: We check for an existing successful webhook log matching the
 * order ID (stored in the errorLog field as structured JSON, since the
 * WebhookLog schema has no dedicated externalId column).
 */

import { prisma } from '@/lib/prisma';
import { withUserContext, withRlsBypass } from '@/lib/db/with-user-context';

export interface PaymentUnlockResult {
  unlocked: boolean;
}

/** Scoped to the paying user: an order id can only unlock that user's own session. */
export async function persistPaymentUnlock(
  razorpayOrderId: string,
  userId: string,
): Promise<PaymentUnlockResult> {
  const result = await withUserContext(userId, (tx) =>
    tx.auditSession.updateMany({
      where: { razorpayOrderId },
      data: { paid: true },
    }),
  );

  return { unlocked: result.count > 0 };
}

/**
 * Webhook path: no user session exists, so this runs on the admin (RLS-bypass) connection.
 * Only ever call it after the webhook signature has been verified. Idempotent.
 */
export async function unlockByOrderId(razorpayOrderId: string): Promise<PaymentUnlockResult> {
  const result = await withRlsBypass((tx) =>
    tx.auditSession.updateMany({ where: { razorpayOrderId }, data: { paid: true } }),
  );
  return { unlocked: result.count > 0 };
}

export async function isWebhookProcessed(razorpayOrderId: string): Promise<boolean> {
  const existing = await prisma.webhookLog.findFirst({
    where: {
      provider: 'razorpay',
      eventType: 'payment.verified',
      status: 'success',
      errorLog: { contains: `"order_id":"${razorpayOrderId}"` },
    },
  });

  return existing !== null;
}

export async function logPaymentVerification(
  razorpayOrderId: string,
  razorpayPaymentId: string,
  status: 'success' | 'failed' | 'partial_failure',
  errorMessage?: string,
): Promise<void> {
  const meta = JSON.stringify({
    order_id: razorpayOrderId,
    payment_id: razorpayPaymentId,
    ...(errorMessage ? { error: errorMessage } : {}),
  });

  await prisma.webhookLog.create({
    data: {
      provider: 'razorpay',
      eventType: 'payment.verified',
      status,
      errorLog: meta,
    },
  });
}
