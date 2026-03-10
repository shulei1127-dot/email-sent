import Link from 'next/link';

import { listReports } from '@/services/reports';
import type { ReportSummary } from '@/types/report';

export default async function ReportsPage() {
  let reports: ReportSummary[] = [];
  let error: string | null = null;

  try {
    reports = await listReports();
  } catch (err) {
    error = err instanceof Error ? err.message : '加载报告列表失败';
  }

  return (
    <section className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ margin: 0 }}>报告列表</h1>
        <Link href="/reports/new">新建报告</Link>
      </div>

      {error && <p style={{ color: '#b42318' }}>加载失败：{error}</p>}
      {!error && reports.length === 0 && <p>暂无报告数据。</p>}

      {!error && reports.length > 0 && (
        <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: 12 }}>
          <thead>
            <tr>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #d0d7e2', padding: '8px 4px' }}>ID</th>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #d0d7e2', padding: '8px 4px' }}>编号</th>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #d0d7e2', padding: '8px 4px' }}>标题</th>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #d0d7e2', padding: '8px 4px' }}>状态</th>
              <th style={{ textAlign: 'left', borderBottom: '1px solid #d0d7e2', padding: '8px 4px' }}>巡检日期</th>
            </tr>
          </thead>
          <tbody>
            {reports.map((report) => (
              <tr key={report.id}>
                <td style={{ padding: '8px 4px' }}>{report.id}</td>
                <td style={{ padding: '8px 4px' }}>
                  <Link href={`/reports/${report.id}`}>{report.report_no}</Link>
                </td>
                <td style={{ padding: '8px 4px' }}>{report.title}</td>
                <td style={{ padding: '8px 4px' }}>{report.status}</td>
                <td style={{ padding: '8px 4px' }}>{report.inspection_date ?? '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
