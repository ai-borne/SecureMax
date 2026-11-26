/**
 * @jest-environment jsdom
 *
 * Questionnaire start flow with the Turnstile bot check:
 *  - the widget survives re-renders (it must not mint token after token),
 *  - a ?track= deep link waits for the token before auto-starting,
 *  - a failed start gets a fresh widget (tokens are single-use),
 *  - safe server messages are shown; everything else stays generic.
 */

import { render, screen, fireEvent, waitFor, act } from '@testing-library/react';
import QuestionnaireClient from '@/app/(app)/questionnaire/questionnaire-client';
import { startSession } from '@/app/(app)/questionnaire/questionnaire-service';
import { CAPTCHA, CTA, LIMITS_ERR, QUESTIONNAIRE, TRACK } from '@/config/strings';

let mockSearch = '';
jest.mock('next/navigation', () => ({
  useRouter: () => ({ push: jest.fn() }),
  useSearchParams: () => new URLSearchParams(mockSearch),
}));
jest.mock('@/app/(app)/questionnaire/questionnaire-service');
jest.mock('@/components/app-header-context', () => {
  const setMeta = jest.fn();
  return { useAppHeaderMeta: () => ({ setMeta }) };
});
jest.mock('@/app/(app)/questionnaire/questionnaire-layout', () => ({
  QuestionnaireLayout: () => null,
}));
jest.mock('@/components/chart/radar-chart', () => ({ RadarChart: () => null }));

const mockStart = jest.mocked(startSession);
let verify: (token: string) => void;
const turnstileRender = jest.fn((_el: HTMLElement, opts: { callback: (t: string) => void }) => {
  verify = opts.callback;
  return 'widget-id';
});
const ORIGINAL_SITE_KEY = process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY;

beforeEach(() => {
  mockSearch = '';
  mockStart.mockReset();
  turnstileRender.mockClear();
  process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY = '0x4AAAAAAA';
  window.turnstile = { render: turnstileRender, remove: jest.fn() };
});

afterAll(() => {
  if (ORIGINAL_SITE_KEY === undefined) delete process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY;
  else process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY = ORIGINAL_SITE_KEY;
});

const residenceButton = () => screen.getByRole('button', { name: CTA.HNI });

async function failStartWith(message: string) {
  mockStart.mockRejectedValue(new Error(message));
  render(<QuestionnaireClient />);
  act(() => verify('token-1'));
  fireEvent.click(residenceButton());
  await waitFor(() => expect(mockStart).toHaveBeenCalled());
}

describe('questionnaire start with bot check', () => {
  it('keeps one widget after verification instead of re-rendering it', () => {
    render(<QuestionnaireClient />);
    act(() => verify('token-1'));
    expect(turnstileRender).toHaveBeenCalledTimes(1);
    expect(residenceButton()).toBeEnabled();
  });

  it('holds a ?track= auto-start until the token arrives, then sends it', async () => {
    mockSearch = `track=${TRACK.HNI}`;
    mockStart.mockRejectedValue(new Error('x'));
    render(<QuestionnaireClient />);
    expect(mockStart).not.toHaveBeenCalled();

    act(() => verify('token-1'));
    await waitFor(() => expect(mockStart).toHaveBeenCalledWith(TRACK.HNI, 'token-1'));
    expect(mockStart).toHaveBeenCalledTimes(1);
  });

  it('discards the used token and renders a fresh widget after a failed start', async () => {
    await failStartWith('boom');
    await waitFor(() => expect(turnstileRender).toHaveBeenCalledTimes(2));
    expect(residenceButton()).toBeDisabled();

    act(() => verify('token-2'));
    fireEvent.click(residenceButton());
    await waitFor(() => expect(mockStart).toHaveBeenLastCalledWith(TRACK.HNI, 'token-2'));
  });

  it.each([CAPTCHA.FAILED, LIMITS_ERR.SESSION_CAP_REACHED])(
    'shows the safe server message "%s"',
    async (message) => {
      await failStartWith(message);
      expect(await screen.findByText(message)).toBeInTheDocument();
    },
  );

  it('hides any other server error behind the generic message', async () => {
    await failStartWith('connect ECONNREFUSED 10.0.0.5:5432');
    expect(await screen.findByText(QUESTIONNAIRE.GENERIC_ERROR)).toBeInTheDocument();
    expect(screen.queryByText(/ECONNREFUSED/)).not.toBeInTheDocument();
  });
});
