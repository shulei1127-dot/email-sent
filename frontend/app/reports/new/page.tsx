import Link from 'next/link';

type SearchParams = {
  error?: string;
};

export default function NewReportPage({ searchParams }: { searchParams?: SearchParams }) {
  return (
    <section className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <h1 style={{ margin: 0 }}>新建报告（元数据）</h1>
        <Link href="/reports">返回列表</Link>
      </div>

      {searchParams?.error && <p style={{ color: '#b42318' }}>提交失败：{searchParams.error}</p>}

      <form method="post" action="/reports/create" style={{ display: 'grid', gap: 10, marginTop: 12 }}>
        <label>
          报告编号
          <input name="report_no" required placeholder="RPT-20260310-001" style={{ width: '100%' }} />
        </label>

        <label>
          标题
          <input name="title" required placeholder="A区消防巡检" style={{ width: '100%' }} />
        </label>

        <label>
          客户 ID
          <input name="customer_id" type="number" min="1" defaultValue={1} required style={{ width: '100%' }} />
        </label>

        <label>
          设备 ID
          <input name="device_id" type="number" min="1" defaultValue={1} required style={{ width: '100%' }} />
        </label>

        <label>
          巡检员 ID
          <input name="inspector_id" type="number" min="1" defaultValue={1} required style={{ width: '100%' }} />
        </label>

        <label>
          巡检日期
          <input name="inspection_date" type="date" style={{ width: '100%' }} />
        </label>

        <label>
          状态
          <input name="status" defaultValue="uploaded" style={{ width: '100%' }} />
        </label>

        <label>
          文件路径（占位）
          <input name="file_path" placeholder="/placeholder/rpt-001.pdf" style={{ width: '100%' }} />
        </label>

        <label>
          备注
          <textarea name="notes" rows={3} style={{ width: '100%' }} />
        </label>

        <button type="submit" style={{ width: 140, padding: '8px 12px' }}>
          创建报告
        </button>
      </form>
    </section>
  );
}
