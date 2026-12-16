/**
 * HTTP client for FastAPI AI service.
 * All questionnaire and report calls go through here.
 */

import { env } from '@/lib/env';
import { serviceAuthHeaders, type ServiceRole } from '@/lib/service-token';

const AI_SERVICE_URL = env.AI_SERVICE_URL;
const AI_SERVICE_KEY = env.AI_SERVICE_KEY;

if (!AI_SERVICE_URL) {
  console.warn('[ai-service] AI_SERVICE_URL not set — defaulting to localhost:8000');
}
if (!AI_SERVICE_KEY && !env.SERVICE_TOKEN_PRIVATE_KEY) {
  console.error(
    '[ai-service] neither SERVICE_TOKEN_PRIVATE_KEY nor AI_SERVICE_KEY is set — all FastAPI ' +
      'requests will be rejected (401). Set one in .env.local (see .env.example).',
  );
}

const BASE_URL = AI_SERVICE_URL || 'http://localhost:8000';

const AI_SERVICE_TIMEOUT_MS = 30_000;

interface FetchOptions {
  method?: string;
  body?: unknown;
  headers?: Record<string, string>;
  userId?: string;
  /** Defaults to 'user' when userId is set, else 'system'. Admin routes pass 'admin'. */
  role?: ServiceRole;
  timeoutMs?: number;
}

export async function aiServiceFetch<T>(path: string, options: FetchOptions = {}): Promise<T> {
  const {
    method = 'POST',
    body,
    headers: extraHeaders,
    userId,
    role,
    timeoutMs = AI_SERVICE_TIMEOUT_MS,
  } = options;

  const reqHeaders: Record<string, string> = {
    'Content-Type': 'application/json',
    ...serviceAuthHeaders({ method, path, userId, role }),
    ...extraHeaders,
  };

  const controller = new AbortController();
  const timerId = setTimeout(() => controller.abort(), timeoutMs);

  let response: Response;
  try {
    response = await fetch(`${BASE_URL}${path}`, {
      method,
      headers: reqHeaders,
      body: body ? JSON.stringify(body) : undefined,
      signal: controller.signal,
    });
  } finally {
    clearTimeout(timerId);
  }

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    const detail = error.detail;
    const message =
      typeof detail === 'string'
        ? detail
        : typeof detail === 'object' && detail !== null && 'message' in detail
          ? String((detail as Record<string, unknown>).message)
          : `AI service error: ${response.status}`;
    const sessionId =
      typeof detail === 'object' && detail !== null && 'session_id' in detail
        ? String((detail as Record<string, unknown>).session_id)
        : undefined;
    throw new AIServiceError(message, response.status, sessionId);
  }

  return response.json() as Promise<T>;
}

export class AIServiceError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public sessionId?: string,
  ) {
    super(message);
    this.name = 'AIServiceError';
  }
}
