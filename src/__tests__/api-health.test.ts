/**
 * Public /api/health — the target the external uptime monitor polls.
 * Intent: 200 only when BOTH the database and the AI service answer; 503
 * otherwise. Unauthenticated, so the body never says which part failed.
 */

const mockQueryRaw = jest.fn();
jest.mock('@/lib/prisma', () => ({
  prisma: { $queryRaw: (...a: unknown[]) => mockQueryRaw(...a) },
}));

const mockAiFetch = jest.fn();
jest.mock('@/lib/ai-service', () => ({
  aiServiceFetch: (...a: unknown[]) => mockAiFetch(...a),
}));

jest.mock('@/lib/logger', () => ({
  logger: { error: jest.fn(), info: jest.fn(), warn: jest.fn() },
}));

import { GET } from '@/app/api/health/route';

beforeEach(() => {
  jest.clearAllMocks();
  mockQueryRaw.mockResolvedValue([{ '?column?': 1 }]);
  mockAiFetch.mockResolvedValue({ status: 'healthy' });
});

describe('GET /api/health', () => {
  it('returns 200 ok when the database and AI service both answer', async () => {
    const res = await GET();
    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({ status: 'ok' });
    expect(res.headers.get('Cache-Control')).toBe('no-store');
  });

  it('returns 503 when the database is down', async () => {
    mockQueryRaw.mockRejectedValue(new Error('connection refused at db:5432'));
    const res = await GET();
    expect(res.status).toBe(503);
    expect(await res.json()).toEqual({ status: 'unavailable' });
  });

  it('returns 503 when the AI service is down', async () => {
    mockAiFetch.mockRejectedValue(new Error('AI service 503'));
    const res = await GET();
    expect(res.status).toBe(503);
    expect(await res.json()).toEqual({ status: 'unavailable' });
  });
});
