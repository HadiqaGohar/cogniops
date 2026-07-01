'use client';

import { ReactNode } from 'react';
import Link from 'next/link';
import { useAuth } from '@/lib/auth';
import { Bot, FileText, Workflow, CheckSquare, Bell, Settings, LogOut } from 'lucide-react';

export default function DashboardLayout({ children }: { children: ReactNode }) {
  const { logout } = useAuth();

  const navItems = [
    { icon: Bot, name: 'Chat', href: '/chat' },
    { icon: FileText, name: 'Documents', href: '/documents' },
    { icon: Workflow, name: 'Workflows', href: '/workflows' },
    { icon: CheckSquare, name: 'Tasks', href: '/tasks' },
    { icon: Bell, name: 'Notifications', href: '/notifications' },
    { icon: Settings, name: 'Settings', href: '/settings' },
  ];

  return (
    <div className="min-h-screen flex bg-gray-50 dark:bg-gray-900">
      <aside className="w-64 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 p-6 flex flex-col">
        <Link href="/dashboard" className="flex items-center gap-2 mb-10">
          <Bot className="w-8 h-8 text-primary-600" />
          <span className="text-xl font-bold text-gray-900 dark:text-white">cogniops</span>
        </Link>
        <nav className="flex-grow space-y-2">
          {navItems.map((item) => (
            <Link 
              key={item.name} 
              href={item.href} 
              className="flex items-center gap-3 px-4 py-3 text-gray-700 dark:text-gray-300 rounded-lg hover:bg-primary-50 dark:hover:bg-primary-900/30 hover:text-primary-600 dark:hover:text-primary-400 transition-colors"
            >
              <item.icon className="w-5 h-5" />
              {item.name}
            </Link>
          ))}
        </nav>
        <button 
          onClick={logout} 
          className="flex items-center gap-3 px-4 py-3 text-red-600 hover:bg-red-50 dark:hover:bg-red-900/30 rounded-lg transition-colors"
        >
          <LogOut className="w-5 h-5" />
          Logout
        </button>
      </aside>
      <main className="flex-grow p-8">
        {children}
      </main>
    </div>
  );
}
