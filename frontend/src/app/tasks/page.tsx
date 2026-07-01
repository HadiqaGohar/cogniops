'use client';

import { useState, useEffect } from 'react';
import DashboardLayout from '@/components/DashboardLayout';
import api from '@/lib/api';

export default function TasksPage() {
  const [tasks, setTasks] = useState([]);

  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const response = await api.get('/tasks');
        setTasks(response.data);
      } catch (error) {
        console.error('Failed to fetch tasks', error);
      }
    };
    fetchTasks();
  }, []);

  const columns = ['Todo', 'In Progress', 'Done'];

  return (
    <DashboardLayout>
      <div className="p-6">
        <h1 className="text-2xl font-bold mb-6">Tasks</h1>
        <div className="grid grid-cols-3 gap-4">
          {columns.map((column) => (
            <div key={column} className="bg-gray-100 p-4 rounded">
              <h2 className="font-semibold mb-4">{column}</h2>
              {/* Task items would be filtered and mapped here */}
            </div>
          ))}
        </div>
      </div>
    </DashboardLayout>
  );
}
