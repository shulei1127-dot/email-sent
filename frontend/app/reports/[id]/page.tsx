import Link from 'next/link';

import { getReportDetail } from '@/services/reports';
import type { ReportDetail } from '@/types/report';

type SearchParams = {
  aiReviewMessage?: string;
  aiReviewError?: string;
  emailMessage?: string;
  emailError?: string;
};

export default async function ReportDetailPage({
  params,
  searchParams,
}: {
  params: { id: string };
  searchParams?: SearchParams;
}) {
  const reportId = Number(params.id);

  if (Number.isNaN(reportId)) {
    return (
      <section className="card">
        <h1>报告详情</h1>
        <p style={{ color: '#b42318' }}>无效的报告 ID。</p>
        <Link href="/reports">返回报告列表</Link>
      </section>
    );
  }

  let report: ReportDetail | null = null;
  let error: string | null = null;

  try {
    report = await getReportDetail(reportId);
  } catch (err) {
    error = err instanceof Error ? err.message : '加载报告详情失败';
  }

  if (!report) {
    return (
      <section className="card">
        <h1>报告详情</h1>
        <p style={{ color: '#b42318' }}>{error ?? '报告不存在'}</p>
        <Link href="/reports">返回报告列表</Link>
      </section>
    );
  }

  return (
    <section className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ margin: 0 }}>报告详情</h1>
        <Link href="/reports">返回列表</Link>
      </div>
      {searchParams?.aiReviewMessage && <p style={{ color: '#027a48' }}>{searchParams.aiReviewMessage}</p>}
      {searchParams?.aiReviewError && <p style={{ color: '#b42318' }}>提交失败：{searchParams.aiReviewError}</p>}
      {searchParams?.emailMessage && <p style={{ color: '#027a48' }}>{searchParams.emailMessage}</p>}
      {searchParams?.emailError && <p style={{ color: '#b42318' }}>发送失败：{searchParams.emailError}</p>}
      <ul style={{ lineHeight: 1.8 }}>
        <li>ID：{report.id}</li>
        <li>报告编号：{report.report_no}</li>
        <li>标题：{report.title}</li>
        <li>客户 ID：{report.customer_id}</li>
        <li>设备 ID：{report.device_id}</li>
        <li>巡检员 ID：{report.inspector_id}</li>
        <li>状态：{report.status}</li>
        <li>AI 审核状态：{report.ai_review_status}</li>
        <li>AI 审核结果：{report.ai_review_result ?? '-'}</li>
        <li>邮件发送状态：{report.email_send_status}</li>
        <li>邮件发送结果：{report.email_send_result ?? '-'}</li>
        <li>巡检日期：{report.inspection_date ?? '-'}</li>
        <li>文件路径：{report.file_path ?? '-'}</li>
        <li>备注：{report.notes ?? '-'}</li>
        <li>创建时间：{report.created_at}</li>
        <li>更新时间：{report.updated_at}</li>
      </ul>
      <form method="post" action={`/reports/${report.id}/ai-review`}>
        <button type="submit" style={{ width: 160, padding: '8px 12px' }}>
          提交 AI 审核
        </button>
      </form>
      <form method="post" action={`/reports/${report.id}/send-email`} style={{ marginTop: 10 }}>
        <button type="submit" style={{ width: 160, padding: '8px 12px' }}>
          发送邮件
        </button>
      </form>
    </section>
  );
}
