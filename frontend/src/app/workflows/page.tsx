'use client';

import { useState, useEffect } from 'react';
import DashboardLayout from '@/components/DashboardLayout';
import api from '@/lib/api';

export default function WorkflowsPage() {
  const [workflows, setWorkflows] = useState([]);

  useEffect(() => {
    const fetchWorkflows = async () => {
      try {
        const response = await api.get('/workflows');
        setWorkflows(response.data);
      } catch (error) {
        console.error('Failed to fetch workflows', error);
      }
    };
    fetchWorkflows();
  }, []);

  return (
    <DashboardLayout>
      <div className="p-6">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-2xl font-bold">Workflows</h1>
          <button className="bg-blue-600 text-white px-4 py-2 rounded">Create New Workflow</button>
        </div>
        <div className="grid gap-4">
          {workflows.map((workflow: any) => (
            <div key={workflow.id} className="p-4 border rounded shadow-sm">
              <h2 className="font-semibold">{workflow.name}</h2>
            </div>
          ))}
        </div>
      </div>
    </DashboardLayout>
  );
}
