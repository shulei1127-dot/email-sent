import { apiGet, apiPost } from '@/services/api';
import type { ReportCreateInput, ReportDetail, ReportSummary } from '@/types/report';

export function listReports(): Promise<ReportSummary[]> {
  return apiGet<ReportSummary[]>('/api/v1/reports');
}

export function getReportDetail(reportId: number): Promise<ReportDetail> {
  return apiGet<ReportDetail>(`/api/v1/reports/${reportId}`);
}

export function createReport(payload: ReportCreateInput): Promise<ReportDetail> {
  return apiPost<ReportDetail>('/api/v1/reports', payload);
}

export function submitAIReview(reportId: number): Promise<ReportDetail> {
  return apiPost<ReportDetail>(`/api/v1/ai-review/reports/${reportId}/submit`, {});
}

export function sendReportEmail(reportId: number, recipient?: string): Promise<ReportDetail> {
  return apiPost<ReportDetail>(`/api/v1/email/reports/${reportId}/send`, {
    recipient: recipient ?? null,
  });
}
