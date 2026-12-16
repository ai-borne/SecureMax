import { buildSecurityTxt } from '@/lib/security/security-txt';

export const dynamic = 'force-static';

export async function GET(): Promise<Response> {
  return new Response(buildSecurityTxt(), {
    status: 200,
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
