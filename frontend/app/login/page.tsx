import Link from 'next/link';

type SearchParams = {
  error?: string;
  next?: string;
};

export default function LoginPage({ searchParams }: { searchParams?: SearchParams }) {
  const nextPath = searchParams?.next && searchParams.next.startsWith('/') ? searchParams.next : '/reports';

  return (
    <section className="card" style={{ maxWidth: 480 }}>
      <h1>登录</h1>
      <p style={{ marginTop: 0 }}>使用最小登录能力访问报告页面。</p>

      {searchParams?.error && <p style={{ color: '#b42318' }}>登录失败：{searchParams.error}</p>}

      <form method="post" action="/login/submit" style={{ display: 'grid', gap: 10 }}>
        <input type="hidden" name="next" value={nextPath} />

        <label>
          用户名
          <input name="username" required placeholder="admin" style={{ width: '100%' }} />
        </label>

        <label>
          密码
          <input name="password" type="password" required placeholder="admin123456" style={{ width: '100%' }} />
        </label>

        <button type="submit" style={{ width: 140, padding: '8px 12px' }}>
          登录
        </button>
      </form>

      <p style={{ marginBottom: 0, marginTop: 12, fontSize: 13, color: '#475467' }}>
        测试用户可通过 `backend/scripts/seed_test_user.py` 初始化。
      </p>

      <p style={{ marginBottom: 0, marginTop: 8 }}>
        <Link href="/">返回首页</Link>
      </p>
    </section>
  );
}
