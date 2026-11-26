'use client';

import { useEffect, useState, useRef } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { APP, REPORT_STRINGS } from '@/config/strings';

type ReportStatus = 'pending' | 'generating' | 'completed' | 'failed';

interface StatusPayload {
  status: ReportStatus;
  progress?: number;
  error?: string;
  session_id?: string;
}

const POLL_INTERVAL_MS = 3000;
// Long questionnaires take well over 6 minutes to generate.
const MAX_POLLS = (20 * 60_000) / POLL_INTERVAL_MS;

export default function ReportStatusPage() {
  const params = useParams();
  const router = useRouter();
  const sessionId = Array.isArray(params.sessionId)
    ? params.sessionId[0]
    : (params.sessionId ?? '');
  const [status, setStatus] = useState<StatusPayload>({ status: 'pending' });
  const pollCount = useRef(0);
  // Polling gave up waiting; the job itself may well still be running.
  const [stalled, setStalled] = useState(false);
  // Bumped after a retry to start polling again.
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    if (!sessionId || stalled) return;

    const interval = setInterval(async () => {
      pollCount.current += 1;
      if (pollCount.current > MAX_POLLS) {
        clearInterval(interval);
        setStalled(true);
        return;
      }

      try {
        const res = await fetch(
          `/api/report?action=status&report_id=${encodeURIComponent(sessionId)}`,
        );
        const data = await res.json();

        if (!res.ok) {
          setStatus({ status: 'failed', error: data.error || REPORT_STRINGS.STATUS_CHECK_FAILED });
          clearInterval(interval);
          return;
        }

        setStatus(data);

        if (data.status === 'completed') {
          clearInterval(interval);
          router.push(`/report/${sessionId}/summary`);
        } else if (data.status === 'failed') {
          clearInterval(interval);
        }
      } catch {
        // Network error — keep polling
      }
    }, POLL_INTERVAL_MS);

    return () => clearInterval(interval);
  }, [sessionId, router, stalled, attempt]);

  const checkAgain = () => {
    pollCount.current = 0;
    setStalled(false);
  };

  const retry = async () => {
    // Without a session id the status check itself failed: just check again.
    if (!status.session_id) return window.location.reload();
    try {
      const res = await fetch('/api/report?action=generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id: status.session_id }),
      });
      if (!res.ok) return;
    } catch {
      return; // stay on the failed view so the user can try again
    }
    pollCount.current = 0;
    setStatus({ status: 'pending' });
    setAttempt((n) => n + 1);
  };

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-900 flex items-center justify-center p-4">
      <div className="max-w-md w-full text-center space-y-6">
        <h1 className="text-xl font-bold text-slate-900 dark:text-slate-100">{APP.NAME}</h1>

        {status.status === 'failed' ? (
          <div className="space-y-4">
            <div className="w-16 h-16 mx-auto rounded-full bg-red-50 flex items-center justify-center">
              <svg
                className="w-8 h-8 text-red-500"
                fill="none"
                viewBox="0 0 24 24"
                strokeWidth={1.5}
                stroke="currentColor"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M12 9v3.75m9-.75a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 3.75h.008v.008H12v-.008Z"
                />
              </svg>
            </div>
            <p className="text-sm text-red-600 dark:text-red-400">
              {status.error || REPORT_STRINGS.GENERATION_FAILED}
            </p>
            <button onClick={retry} className="text-sm text-emerald-700 underline">
              {REPORT_STRINGS.RETRY}
            </button>
          </div>
        ) : (
          <div className="space-y-4">
            <div className="w-16 h-16 mx-auto rounded-full bg-emerald-50 dark:bg-emerald-900/30 flex items-center justify-center animate-pulse">
              <svg
                className="w-8 h-8 text-emerald-600"
                fill="none"
                viewBox="0 0 24 24"
                strokeWidth={1.5}
                stroke="currentColor"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"
                />
              </svg>
            </div>
            <p className="text-sm text-slate-600 dark:text-slate-300">
              {stalled ? REPORT_STRINGS.STILL_WORKING : REPORT_STRINGS.GENERATING}
            </p>
            {stalled ? (
              <button onClick={checkAgain} className="text-sm text-emerald-700 underline">
                {REPORT_STRINGS.CHECK_AGAIN}
              </button>
            ) : (
              <p className="text-xs text-slate-400 dark:text-slate-500">
                {REPORT_STRINGS.GENERATING_HINT}
              </p>
            )}
          </div>
        )}

        <Link
          href="/dashboard"
          className="block text-sm text-slate-600 dark:text-slate-300 underline"
        >
          {REPORT_STRINGS.GO_TO_DASHBOARD}
        </Link>
      </div>
    </div>
  );
}
