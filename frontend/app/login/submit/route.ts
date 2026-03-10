import { NextRequest, NextResponse } from 'next/server';

import { AUTH_COOKIE_NAME } from '@/lib/auth';
import { config } from '@/lib/config';

type LoginResponse = {
  access_token: string;
  token_type: string;
  expires_in: number;
};

function buildRedirectUrl(request: NextRequest, path: string): URL {
  const host = request.headers.get('host') || 'localhost:3000';
  const proto = request.headers.get('x-forwarded-proto') || request.nextUrl.protocol.replace(':', '');
  return new URL(`${proto}://${host}${path}`);
}

function normalizeNext(raw: FormDataEntryValue | null): string {
  if (typeof raw !== 'string' || raw.length === 0) {
    return '/reports';
  }
  if (!raw.startsWith('/') || raw.startsWith('//')) {
    return '/reports';
  }
  return raw;
}

export async function POST(request: NextRequest) {
  const formData = await request.formData();
  const username = String(formData.get('username') || '').trim();
  const password = String(formData.get('password') || '');
  const nextPath = normalizeNext(formData.get('next'));

  if (!username || !password) {
    return NextResponse.redirect(buildRedirectUrl(request, '/login?error=用户名和密码必填'), { status: 303 });
  }

  const response = await fetch(`${config.apiBaseUrl}/api/v1/auth/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ username, password }),
    cache: 'no-store',
  });

  if (!response.ok) {
    let message = '用户名或密码错误';
    try {
      const payload = (await response.json()) as { detail?: string };
      if (payload?.detail) {
        message = payload.detail;
      }
    } catch {
      // keep default message
    }

    const loginUrl = buildRedirectUrl(request, '/login');
    loginUrl.searchParams.set('error', message);
    loginUrl.searchParams.set('next', nextPath);
    return NextResponse.redirect(loginUrl, { status: 303 });
  }

  const payload = (await response.json()) as LoginResponse;
  const redirectResponse = NextResponse.redirect(buildRedirectUrl(request, nextPath), { status: 303 });

  redirectResponse.cookies.set(AUTH_COOKIE_NAME, payload.access_token, {
    httpOnly: true,
    sameSite: 'lax',
    secure: request.nextUrl.protocol === 'https:',
    maxAge: payload.expires_in,
    path: '/',
  });

  return redirectResponse;
}
