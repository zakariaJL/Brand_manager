import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Brand Manager',
  description: 'AI-powered personal brand content manager',
};

const navItems = [
  { name: 'Dashboard', href: '/', icon: '⚡' },
  { name: 'Ideas', href: '/ideas', icon: '💡' },
  { name: 'Repurpose', href: '/repurpose', icon: '🔄' },
  { name: 'Scripts', href: '/scripts', icon: '📝' },
  { name: 'Calendar', href: '/calendar', icon: '📅' },
  { name: 'Settings', href: '/settings', icon: '⚙️' },
];

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="flex h-screen overflow-hidden">
        {/* Sidebar */}
        <aside className="w-64 bg-gray-900 border-r border-gray-800 flex flex-col">
          <div className="p-6 border-b border-gray-800">
            <h1 className="text-xl font-bold text-white">Brand Manager</h1>
            <p className="text-sm text-gray-400 mt-1">Your content engine</p>
          </div>
          <nav className="flex-1 p-4 space-y-1">
            {navItems.map((item) => (
              <a
                key={item.name}
                href={item.href}
                className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-gray-300 hover:bg-gray-800 hover:text-white transition-colors"
              >
                <span>{item.icon}</span>
                <span className="font-medium">{item.name}</span>
              </a>
            ))}
          </nav>
          <div className="p-4 border-t border-gray-800">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-full bg-brand-600 flex items-center justify-center text-sm font-bold">
                Z
              </div>
              <div>
                <p className="text-sm font-medium text-white">Zak</p>
                <p className="text-xs text-gray-500">Creator</p>
              </div>
            </div>
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 overflow-y-auto">
          <div className="p-8">{children}</div>
        </main>
      </body>
    </html>
  );
}
