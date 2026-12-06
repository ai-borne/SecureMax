/**
 * S12 — storing a key for a provider that already has an active key must
 * retire the old key AND save the new value. Before the fix the upsert's
 * update branch only flipped the old row to "rotated" and dropped the new
 * value, leaving the provider with no active key.
 */

const mockFindFirst = jest.fn();
const mockUpdate = jest.fn();
const mockCreate = jest.fn();
const mockAuditCreate = jest.fn();

jest.mock('@/lib/prisma', () => ({
  prisma: {
    apiKey: {
      findFirst: (...a: unknown[]) => mockFindFirst(...a),
      update: (...a: unknown[]) => mockUpdate(...a),
      create: (...a: unknown[]) => mockCreate(...a),
    },
    apiKeyAudit: { create: (...a: unknown[]) => mockAuditCreate(...a) },
  },
}));
jest.mock('@/lib/encryption', () => ({
  encrypt: (v: string) => `enc(${v})`,
  decrypt: (v: string) => v.slice(4, -1),
}));

import { storeApiKey } from '@/lib/api-key-manager';

beforeEach(() => {
  jest.resetAllMocks();
  mockCreate.mockImplementation(async ({ data }: { data: Record<string, unknown> }) => ({
    id: 'new-id',
    ...data,
  }));
  mockAuditCreate.mockResolvedValue({});
  mockUpdate.mockResolvedValue({});
});

describe('storeApiKey', () => {
  it('creates an active key when the provider has none', async () => {
    mockFindFirst.mockResolvedValue(null);
    await storeApiKey('gemini', 'main', 'secret-1', 'admin@x.test');
    expect(mockUpdate).not.toHaveBeenCalled();
    expect(mockCreate).toHaveBeenCalledWith({
      data: expect.objectContaining({
        provider: 'gemini',
        status: 'active',
        keyEncrypted: 'enc(secret-1)',
      }),
    });
  });

  it('retires the existing active key AND saves the new value', async () => {
    mockFindFirst.mockResolvedValue({ id: 'old-id' });
    const result = await storeApiKey('gemini', 'main', 'secret-2', 'admin@x.test');

    expect(mockUpdate).toHaveBeenCalledWith({
      where: { id: 'old-id' },
      data: expect.objectContaining({ status: 'rotated' }),
    });
    // The new value must be persisted as the active key — this fails on the old upsert code.
    expect(mockCreate).toHaveBeenCalledWith({
      data: expect.objectContaining({
        provider: 'gemini',
        status: 'active',
        keyEncrypted: 'enc(secret-2)',
      }),
    });
    expect(result.id).toBe('new-id');
  });

  it('audits both the retirement and the creation', async () => {
    mockFindFirst.mockResolvedValue({ id: 'old-id' });
    await storeApiKey('gemini', 'main', 'secret-2', 'admin@x.test');
    const actions = mockAuditCreate.mock.calls.map(
      (c) => (c[0] as { data: { apiKeyId: string; action: string } }).data,
    );
    expect(actions).toEqual(
      expect.arrayContaining([
        expect.objectContaining({ apiKeyId: 'old-id', action: 'rotated' }),
        expect.objectContaining({ apiKeyId: 'new-id', action: 'created' }),
      ]),
    );
  });
});
