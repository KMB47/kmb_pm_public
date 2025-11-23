import { Layout, Menu } from 'antd'
import { Building2, Banknote } from 'lucide-react'
import { ReactNode } from 'react'

const { Header, Content } = Layout

export default function LayoutShell({ children }: { children: ReactNode }) {
  return (
    <Layout style={{ minHeight: '100vh' }}>
      <Header style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
        <div style={{ color: 'white', fontWeight: 700 }}>Tenant PM Enterprise</div>
        <Menu theme="dark" mode="horizontal" selectable={false} items={[
          { key: 'dashboard', icon: <Building2 size={16} />, label: 'Dashboard' },
          { key: 'lenders', icon: <Banknote size={16} />, label: 'Lenders' },
        ]} />
      </Header>
      <Content style={{ padding: 24 }}>{children}</Content>
    </Layout>
  )
}
