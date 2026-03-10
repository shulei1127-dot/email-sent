import './globals.css';
import Header from '@/components/layout/Header';

export const metadata = {
  title: '安全设备巡检报告系统',
  description: '项目初始化骨架'
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>
        <Header />
        <main>{children}</main>
      </body>
    </html>
  );
}
