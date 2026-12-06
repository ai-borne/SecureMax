/**
 * S13 — Razorpay webhook: HMAC-SHA256 over the RAW body with the webhook secret
 * (X-Razorpay-Signature). Unsigned/forged requests must never unlock a report.
 */
import crypto from 'crypto';

const mockUnlock = jest.fn();
jest.mock('@/lib/payment/payment-service', () => ({
  unlockByOrderId: (...a: unknown[]) => mockUnlock(...a),
}));
const mockOk = jest.fn();
const mockFail = jest.fn();
jest.mock('@/lib/admin/webhook-service', () => ({
  logWebhookSuccess: (...a: unknown[]) => mockOk(...a),
  logWebhookFailure: (...a: unknown[]) => mockFail(...a),
}));

import { POST } from '@/app/api/webhooks/razorpay/route';

const SECRET = 'whsec_test_123';
const sign = (body: string, secret = SECRET) =>
  crypto.createHmac('sha256', secret).update(body).digest('hex');

function req(body: string, signature?: string) {
  const headers = new Headers();
  if (signature !== undefined) headers.set('x-razorpay-signature', signature);
  return new Request('https://x.test/api/webhooks/razorpay', { method: 'POST', body, headers });
}
const captured = (orderId: string) =>
  JSON.stringify({
    event: 'payment.captured',
    payload: { payment: { entity: { id: 'pay_1', order_id: orderId, status: 'captured' } } },
  });

beforeEach(() => {
  jest.resetAllMocks();
  process.env.RAZORPAY_WEBHOOK_SECRET = SECRET;
  mockUnlock.mockResolvedValue({ unlocked: true });
});
afterAll(() => delete process.env.RAZORPAY_WEBHOOK_SECRET);

describe('POST /api/webhooks/razorpay', () => {
  it('unlocks the order on a correctly signed payment.captured', async () => {
    const body = captured('order_1');
    const res = await POST(req(body, sign(body)) as never);
    expect(res.status).toBe(200);
    expect(mockUnlock).toHaveBeenCalledWith('order_1');
  });

  it('also unlocks on a signed order.paid', async () => {
    const body = JSON.stringify({
      event: 'order.paid',
      payload: { order: { entity: { id: 'order_2' } } },
    });
    const res = await POST(req(body, sign(body)) as never);
    expect(res.status).toBe(200);
    expect(mockUnlock).toHaveBeenCalledWith('order_2');
  });

  it.each([
    ['missing signature', undefined],
    ['wrong signature', 'deadbeef'],
    ['non-hex signature', 'zzzz'],
  ])('rejects %s and unlocks nothing', async (_n, sig) => {
    const res = await POST(req(captured('order_1'), sig) as never);
    expect(res.status).toBe(400);
    expect(mockUnlock).not.toHaveBeenCalled();
  });

  it('rejects a body signed with a different secret', async () => {
    const body = captured('order_1');
    const res = await POST(req(body, sign(body, 'attacker-secret')) as never);
    expect(res.status).toBe(400);
    expect(mockUnlock).not.toHaveBeenCalled();
  });

  it('rejects when the body was altered after signing', async () => {
    const sig = sign(captured('order_1'));
    const res = await POST(req(captured('order_VICTIM'), sig) as never);
    expect(res.status).toBe(400);
    expect(mockUnlock).not.toHaveBeenCalled();
  });

  it('fails closed when the webhook secret is not configured', async () => {
    delete process.env.RAZORPAY_WEBHOOK_SECRET;
    const body = captured('order_1');
    const res = await POST(req(body, sign(body, '')) as never);
    expect(res.status).toBe(503);
    expect(mockUnlock).not.toHaveBeenCalled();
  });

  it('acknowledges but ignores unrelated signed events', async () => {
    const body = JSON.stringify({ event: 'refund.created', payload: {} });
    const res = await POST(req(body, sign(body)) as never);
    expect(res.status).toBe(200);
    expect(mockUnlock).not.toHaveBeenCalled();
  });

  it('returns 200 for an unknown order so Razorpay does not retry forever, and logs it', async () => {
    mockUnlock.mockResolvedValue({ unlocked: false });
    const body = captured('order_unknown');
    const res = await POST(req(body, sign(body)) as never);
    expect(res.status).toBe(200);
    expect(mockFail).toHaveBeenCalled();
  });
});
