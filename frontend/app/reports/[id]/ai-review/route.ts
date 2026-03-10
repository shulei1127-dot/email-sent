import { NextRequest, NextResponse } from 'next/server';

import { ApiError } from '@/services/api';
import { submitAIReview } from '@/services/reports';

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
    await submitAIReview(reportId);
    return NextResponse.redirect(
      buildRedirectUrl(request, `/reports/${reportId}?aiReviewMessage=${encodeURIComponent('AI 审核已提交（mock）')}`),
      { status: 303 }
    );
  } catch (err) {
    const message = err instanceof ApiError ? err.message : err instanceof Error ? err.message : '提交审核失败';
    return NextResponse.redirect(
      buildRedirectUrl(request, `/reports/${reportId}?aiReviewError=${encodeURIComponent(message)}`),
      { status: 303 }
    );
  }
}
