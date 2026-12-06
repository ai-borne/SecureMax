/**
 * S15 — verify must check the signature BEFORE any idempotency lookup, and an
 * "already processed" answer must only confirm an unlock for the caller's own session.
 */
const mockVerifySignature = jest.fn();
const mockIsProcessed = jest.fn();
const mockPersist = jest.fn();

jest.mock('@/lib/api', () => {
  const json = (body: unknown, status = 200) => ({ status, body });
  return {
    requireAuth: async () => ({ user: { id: 'user-1' } }),
    unauthorizedResponse: () => json({}, 401),
    apiSuccess: (d: unknown, s = 200) => json(d, s),
    apiError: (m: string, s = 400) => json({ error: m }, s),
    apiValidationError: () => json({}, 422),
    parseBody: async (r: Request) => ({ success: true, data: await r.json() }),
  };
});
jest.mock('@/lib/payment/razorpay', () => ({
  createOrder: jest.fn(),
  getKeyId: jest.fn(),
  verifySignature: (...a: unknown[]) => mockVerifySignature(...a),
}));
jest.mock('@/lib/payment/payment-service', () => ({
  isWebhookProcessed: (...a: unknown[]) => mockIsProcessed(...a),
  persistPaymentUnlock: (...a: unknown[]) => mockPersist(...a),
  logPaymentVerification: jest.fn(),
}));
jest.mock('@/lib/admin/webhook-service', () => ({
  logWebhookSuccess: jest.fn(),
  logWebhookFailure: jest.fn(),
}));
jest.mock('@/lib/admin/alert-service', () => ({ sendNewLeadAlert: jest.fn() }));
jest.mock('@/lib/security/turnstile', () => ({ verifyTurnstile: jest.fn() }));
jest.mock('@/lib/prisma', () => ({ prisma: {} }));
jest.mock('@/lib/db/with-user-context', () => ({ withUserContext: jest.fn() }));

import { POST } from '@/app/api/payment/route';

function verifyReq() {
  return {
    nextUrl: { searchParams: new URLSearchParams('action=verify') },
    json: async () => ({
      razorpay_order_id: 'order_1',
      razorpay_payment_id: 'pay_1',
      razorpay_signature: 'sig',
    }),
  } as never;
}
const run = () =>
  POST(verifyReq()) as unknown as Promise<{ status: number; body: Record<string, unknown> }>;

beforeEach(() => {
  jest.resetAllMocks();
});

describe('payment verify', () => {
  it('rejects a bad signature without touching the idempotency lookup', async () => {
    mockVerifySignature.mockReturnValue(false);
    const res = await run();
    expect(res.status).toBe(400);
    expect(mockIsProcessed).not.toHaveBeenCalled();
    expect(mockPersist).not.toHaveBeenCalled();
  });

  it('does not confirm an unlock for a caller who does not own the order', async () => {
    mockVerifySignature.mockReturnValue(true);
    mockIsProcessed.mockResolvedValue(true);
    mockPersist.mockResolvedValue({ unlocked: false });
    const res = await run();
    expect(res.body.report_unlocked).toBe(false);
  });

  it('is idempotent for the owner on a repeat call', async () => {
    mockVerifySignature.mockReturnValue(true);
    mockIsProcessed.mockResolvedValue(true);
    mockPersist.mockResolvedValue({ unlocked: true });
    const res = await run();
    expect(res.body).toEqual({ verified: true, report_unlocked: true, idempotent: true });
  });
});
