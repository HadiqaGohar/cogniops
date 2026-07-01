'use client';

import { useState } from 'react';
import DashboardLayout from '@/components/DashboardLayout';

export default function SettingsPage() {
  const [email, setEmail] = useState('');
  const [fullName, setFullName] = useState('');

  const handleUpdateProfile = () => {
    // API call to update profile would go here
    console.log('Update profile:', { email, fullName });
  };

  return (
    <DashboardLayout>
      <div className="p-6">
        <h1 className="text-2xl font-bold mb-6">Settings</h1>
        
        <div className="mb-8 p-4 border rounded">
          <h2 className="text-xl font-semibold mb-4">Profile</h2>
          <div className="grid gap-4">
            <input 
              type="email" 
              placeholder="Email" 
              value={email} 
              onChange={(e) => setEmail(e.target.value)}
              className="p-2 border rounded"
            />
            <input 
              type="text" 
              placeholder="Full Name" 
              value={fullName} 
              onChange={(e) => setFullName(e.target.value)}
              className="p-2 border rounded"
            />
            <button onClick={handleUpdateProfile} className="bg-blue-600 text-white px-4 py-2 rounded">Update Profile</button>
          </div>
        </div>

        <div className="p-4 border rounded">
          <h2 className="text-xl font-semibold mb-4">API Keys</h2>
          <p className="text-gray-600">API Key management (Placeholder)</p>
        </div>
      </div>
    </DashboardLayout>
  );
}
