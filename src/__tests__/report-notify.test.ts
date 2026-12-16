/**
 * "Report finished" emails: sent once, to the owner, with no findings in them,
 * and only on a call signed with the callback secret.
 */

/* eslint-disable @typescript-eslint/no-explicit-any */

const mockFindUnique = jest.fn();
const mockUpdateMany = jest.fn();
const mockSend = jest.fn();

jest.mock('@/lib/db/with-user-context', () => ({
  withRlsBypass: (fn: any) =>
    fn({ reportJob: { findUnique: mockFindUnique, updateMany: mockUpdateMany } }),
}));
// The barrel also pulls in auth + Prisma; keep the real response/validation helpers.
jest.mock('@/lib/api', () => ({
  ...jest.requireActual('@/lib/api/response'),
  ...jest.requireActual('@/lib/api/validate'),
}));
jest.mock('@/lib/admin/email', () => ({ sendLeadEmail: (...a: unknown[]) => mockSend(...a) }));
jest.mock('@/lib/logger', () => ({
  logger: { error: jest.fn(), info: jest.fn(), warn: jest.fn() },
}));

import { createHmac } from 'crypto';

import { notifyReportFinished } from '@/lib/report/notify-service';
import { POST } from '@/app/api/internal/report-notify/route';

const JOB_ID = 'a8f2c812-daeb-43d1-ab05-dc75ab10a520';
const OWNER = 'owner@example.com';
const job = (overrides: Record<string, unknown> = {}) => ({
  status: 'completed',
  notifiedAt: null,
  session: { user: { email: OWNER, anonymisedAt: null } },
  ...overrides,
});

beforeEach(() => {
  jest.clearAllMocks();
  process.env.AI_SERVICE_KEY = 'service-key';
  process.env.NEXTAUTH_URL = 'https://raivanglobal.com';
  mockFindUnique.mockResolvedValue(job());
  mockUpdateMany.mockResolvedValue({ count: 1 });
  mockSend.mockResolvedValue({ success: true });
});

describe('notifyReportFinished', () => {
  it('emails the owner a sign-in-protected link when the report is ready', async () => {
    await expect(notifyReportFinished(JOB_ID)).resolves.toBe('sent');
    const mail = mockSend.mock.calls[0][0];
    expect(mail.to).toBe(OWNER);
    expect(mail.subject).toMatch(/ready/i);
    expect(mail.body).toContain(`https://raivanglobal.com/report/${JOB_ID}/summary`);
  });

  it('sends a failure email linking to the retry screen', async () => {
    mockFindUnique.mockResolvedValue(job({ status: 'failed' }));
    await notifyReportFinished(JOB_ID);
    const mail = mockSend.mock.calls[0][0];
    expect(mail.subject).toMatch(/problem/i);
    expect(mail.body).toContain(`/report/${JOB_ID}/status`);
  });

  it.each([
    ['still processing', job({ status: 'processing' })],
    ['already notified', job({ notifiedAt: new Date() })],
    ['unknown', null],
    [
      'owned by an erased user',
      job({ session: { user: { email: 'x', anonymisedAt: new Date() } } }),
    ],
  ])('sends nothing for a job that is %s', async (_label, value) => {
    mockFindUnique.mockResolvedValue(value);
    await expect(notifyReportFinished(JOB_ID)).resolves.toBe('skipped');
    expect(mockSend).not.toHaveBeenCalled();
  });

  it('sends nothing when another call claimed the job first', async () => {
    mockUpdateMany.mockResolvedValue({ count: 0 });
    await expect(notifyReportFinished(JOB_ID)).resolves.toBe('skipped');
    expect(mockSend).not.toHaveBeenCalled();
  });

  it('releases the claim when delivery fails so a retry can send', async () => {
    mockSend.mockResolvedValue({ success: false });
    await expect(notifyReportFinished(JOB_ID)).resolves.toBe('failed');
    expect(mockUpdateMany).toHaveBeenLastCalledWith({
      where: { id: JOB_ID },
      data: { notifiedAt: null },
    });
  });
});

describe('POST /api/internal/report-notify', () => {
  const SECRET = 'callback-secret-value-0123456789';
  const sig = (ts: string, raw: string, secret = SECRET) =>
    createHmac('sha256', secret).update(`${ts}.${raw}`).digest('hex');
  const nowSec = () => String(Math.floor(Date.now() / 1000));

  const call = (
    opts: { ts?: string | null; signature?: string | null; secret?: string; body?: unknown } = {},
  ) => {
    const raw = JSON.stringify(opts.body ?? { job_id: JOB_ID });
    const ts = opts.ts === undefined ? nowSec() : opts.ts;
    const signature =
      opts.signature === undefined ? sig(ts ?? '', raw, opts.secret) : opts.signature;
    const headers: Record<string, string> = {};
    if (ts !== null) headers['X-Callback-Timestamp'] = ts;
    if (signature !== null) headers['X-Callback-Signature'] = signature;
    return POST(
      new Request('http://nextjs:3000/api/internal/report-notify', {
        method: 'POST',
        headers,
        body: raw,
      }) as any,
    );
  };

  beforeEach(() => {
    process.env.INTERNAL_CALLBACK_SECRET = SECRET;
  });

  it('accepts a correctly signed call and reports delivery failure as 502', async () => {
    expect((await call()).status).toBe(200);
    mockSend.mockResolvedValue({ success: false });
    expect((await call()).status).toBe(502);
  });

  it.each([
    ['no signature', { signature: null }],
    ['no timestamp', { ts: null }],
    ['an empty signature', { signature: '' }],
    ['a wrong signature', { signature: 'ab'.repeat(32) }],
    ['a signature made with another secret', { secret: 'some-other-secret-value-xxxxxxxx' }],
    ['a stale timestamp', { ts: String(Math.floor(Date.now() / 1000) - 600) }],
    ['a future timestamp', { ts: String(Math.floor(Date.now() / 1000) + 600) }],
    ['a non-numeric timestamp', { ts: 'abc' }],
  ])('rejects %s without sending', async (_name, opts) => {
    expect((await call(opts as any)).status).toBe(401);
    expect(mockSend).not.toHaveBeenCalled();
  });

  it('rejects a body changed after signing', async () => {
    const ts = nowSec();
    const signed = sig(ts, JSON.stringify({ job_id: JOB_ID }));
    const res = await call({
      ts,
      signature: signed,
      body: { job_id: 'b8f2c812-daeb-43d1-ab05-dc75ab10a520' },
    });
    expect(res.status).toBe(401);
  });

  it('rejects everything when no callback secret is configured', async () => {
    process.env.INTERNAL_CALLBACK_SECRET = '';
    expect((await call({ secret: '' })).status).toBe(401);
  });

  it('does not accept the old shared service key any more', async () => {
    const res = await POST(
      new Request('http://nextjs:3000/api/internal/report-notify', {
        method: 'POST',
        headers: { 'X-Service-Key': 'service-key' },
        body: JSON.stringify({ job_id: JOB_ID }),
      }) as any,
    );
    expect(res.status).toBe(401);
  });

  it('rejects a malformed job id', async () => {
    expect((await call({ body: { job_id: '../x' } })).status).toBe(400);
  });
});
