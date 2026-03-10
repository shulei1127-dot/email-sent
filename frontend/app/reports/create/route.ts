import { NextRequest, NextResponse } from 'next/server';

import { ApiError } from '@/services/api';
import { createReport } from '@/services/reports';
import type { ReportCreateInput } from '@/types/report';

function toOptionalString(value: FormDataEntryValue | null): string | undefined {
  if (typeof value !== 'string') {
    return undefined;
  }
  const trimmed = value.trim();
  return trimmed.length > 0 ? trimmed : undefined;
}

function toRequiredNumber(value: FormDataEntryValue | null, label: string): number {
  const parsed = Number(value);
  if (!Number.isInteger(parsed) || parsed <= 0) {
    throw new Error(`${label} must be a positive integer`);
  }
  return parsed;
}

function toOptionalNumber(value: FormDataEntryValue | null): number | undefined {
  if (value === null || value === '') {
    return undefined;
  }
  const parsed = Number(value);
  if (!Number.isInteger(parsed) || parsed <= 0) {
    return undefined;
  }
  return parsed;
}

function buildRedirectUrl(request: NextRequest, path: string): URL {
  const host = request.headers.get('host') || 'localhost:3000';
  const proto = request.headers.get('x-forwarded-proto') || request.nextUrl.protocol.replace(':', '');
  return new URL(`${proto}://${host}${path}`);
}

export async function POST(request: NextRequest) {
  const formData = await request.formData();

  try {
    const payload: ReportCreateInput = {
      report_no: String(formData.get('report_no') || '').trim(),
      title: String(formData.get('title') || '').trim(),
      customer_id: toRequiredNumber(formData.get('customer_id'), 'customer_id'),
      device_id: toRequiredNumber(formData.get('device_id'), 'device_id'),
      inspector_id: toRequiredNumber(formData.get('inspector_id'), 'inspector_id'),
      inspection_date: toOptionalString(formData.get('inspection_date')),
      status: toOptionalString(formData.get('status')) || 'uploaded',
      file_path: toOptionalString(formData.get('file_path')),
      notes: toOptionalString(formData.get('notes')),
      created_by_user_id: toOptionalNumber(formData.get('created_by_user_id')),
    };

    if (!payload.report_no || !payload.title) {
      throw new Error('report_no and title are required');
    }

    const created = await createReport(payload);
    return NextResponse.redirect(buildRedirectUrl(request, `/reports/${created.id}`), { status: 303 });
  } catch (err) {
    const message = err instanceof ApiError ? err.message : err instanceof Error ? err.message : '提交失败';
    return NextResponse.redirect(buildRedirectUrl(request, `/reports/new?error=${encodeURIComponent(message)}`), {
      status: 303,
    });
  }
}
