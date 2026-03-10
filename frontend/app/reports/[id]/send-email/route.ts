import { NextRequest, NextResponse } from 'next/server';

import { ApiError } from '@/services/api';
import { sendReportEmail } from '@/services/reports';

function buildRedirectUrl(request: NextRequest, path: string): URL {
  const host = request.headers.get('host') || 'localhost:3000';
  const proto = request.headers.get('x-forwarded-proto') || request.nextUrl.protocol.replace(':', '');
  return new URL(`${proto}://${host}${path}`);
}

export async function POST(request: NextRequest, context: { params: { id: string } }) {
  const reportId = Number(context.params.id);

  if (!Number.isInteger(reportId) || reportId <= 0) {
    return NextResponse.redirect(buildRedirectUrl(request, '/reports?error=invalid_report_id'), { status: 303 });
  }

  try {
    await sendReportEmail(reportId);
    return NextResponse.redirect(
      buildRedirectUrl(request, `/reports/${reportId}?emailMessage=${encodeURIComponent('邮件发送已触发（mock）')}`),
      { status: 303 }
    );
  } catch (err) {
    const message = err instanceof ApiError ? err.message : err instanceof Error ? err.message : '发送邮件失败';
    return NextResponse.redirect(
      buildRedirectUrl(request, `/reports/${reportId}?emailError=${encodeURIComponent(message)}`),
      { status: 303 }
    );
  }
}
