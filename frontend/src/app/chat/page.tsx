'use client';

import { useState, useEffect } from 'react';
import DashboardLayout from '@/components/DashboardLayout';
import api from '@/lib/api';

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMessage: Message = { role: 'user', content: input };
    setMessages(prev => [...prev, userMessage]);
    setInput('');

    try {
      const response = await api.post('/chat', { message: input, model: 'gemini-pro' });
      const assistantMessage: Message = { role: 'assistant', content: response.data.response };
      setMessages(prev => [...prev, assistantMessage]);
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <DashboardLayout>
      <div className="h-[calc(100vh-100px)] flex flex-col">
        <h1 className="text-2xl font-bold mb-4">Chat</h1>
        <div className="flex-grow overflow-y-auto mb-4 space-y-4">
          {messages.map((msg, i) => (
            <div key={i} className={`p-4 rounded-lg ${msg.role === 'user' ? 'bg-primary-100 dark:bg-primary-900/30 self-end' : 'bg-gray-100 dark:bg-gray-800'}`}>
              {msg.content}
            </div>
          ))}
        </div>
        <div className="flex gap-2">
          <input 
            type="text" 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            className="flex-grow p-3 rounded-lg border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900"
            placeholder="Type your message..."
          />
          <button onClick={sendMessage} className="px-6 py-3 bg-primary-600 text-white rounded-lg font-semibold hover:bg-primary-700">Send</button>
        </div>
      </div>
    </DashboardLayout>
  );
}
