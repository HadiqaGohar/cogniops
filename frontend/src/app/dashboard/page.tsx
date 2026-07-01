'use client';

import DashboardLayout from '@/components/DashboardLayout';
import { useAuth } from '@/lib/auth';

export default function DashboardPage() {
  const { user } = useAuth();

  return (
    <DashboardLayout>
      <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-6">Welcome, {user?.full_name || 'User'}!</h1>
      <p className="text-gray-600 dark:text-gray-300">Select a tool from the sidebar to get started.</p>
    </DashboardLayout>
  );
}
