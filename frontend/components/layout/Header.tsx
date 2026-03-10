import Link from 'next/link';

export default function Header() {
  return (
    <header style={{ borderBottom: '1px solid #d0d7e2', background: '#ffffff' }}>
      <div style={{ maxWidth: 1080, margin: '0 auto', padding: '14px 24px', display: 'flex', gap: 16 }}>
        <strong>巡检报告系统</strong>
        <Link href="/">首页</Link>
        <Link href="/reports">报告列表</Link>
        <Link href="/login">登录</Link>
        <Link href="/logout">登出</Link>
      </div>
    </header>
  );
}
