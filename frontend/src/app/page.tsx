'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/lib/auth';
import Link from 'next/link';
import { Bot, FileText, Workflow, CheckSquare, Bell, Zap, ArrowRight, Sparkles, Shield, Users } from 'lucide-react';

export default function Home() {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading && user) {
      router.push('/dashboard');
    }
  }, [user, loading, router]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  if (user) return null;

  const features = [
    { icon: Bot, title: 'AI Chat Interface', desc: 'Real-time streaming chat with multiple AI models', color: 'text-primary-600' },
    { icon: FileText, title: 'Document Q&A', desc: 'Upload PDFs, DOCX, TXT and ask questions with RAG', color: 'text-green-600' },
    { icon: Workflow, title: 'Workflow Automation', desc: 'Visual workflow builder to automate repetitive tasks', color: 'text-purple-600' },
    { icon: CheckSquare, title: 'Task Tracking', desc: 'Kanban-style task board with priorities and due dates', color: 'text-orange-600' },
    { icon: Bell, title: 'Smart Notifications', desc: 'Real-time notifications for all your activities', color: 'text-red-600' },
    { icon: Zap, title: 'AI Suggestions', desc: 'Proactive AI suggestions for tasks, workflows, and content', color: 'text-indigo-600' },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-50 to-white dark:from-gray-900 dark:to-gray-800">
      <header className="fixed top-0 left-0 right-0 z-50 bg-white/80 dark:bg-gray-900/80 backdrop-blur-sm border-b border-gray-200 dark:border-gray-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <Bot className="w-8 h-8 text-primary-600" />
              <span className="text-xl font-bold text-gray-900 dark:text-white">cogniops</span>
            </div>
            <nav className="hidden md:flex items-center gap-8">
              <Link href="#features" className="text-gray-600 dark:text-gray-300 hover:text-primary-600 dark:hover:text-primary-400 transition-colors">Features</Link>
              <Link href="#pricing" className="text-gray-600 dark:text-gray-300 hover:text-primary-600 dark:hover:text-primary-400 transition-colors">Pricing</Link>
              <Link href="/login" className="text-gray-600 dark:text-gray-300 hover:text-primary-600 dark:hover:text-primary-400 transition-colors">Login</Link>
              <Link href="/register" className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors">Get Started</Link>
            </nav>
          </div>
        </div>
      </header>

      <main className="pt-32">
        <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="text-center max-w-3xl mx-auto">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-primary-50 dark:bg-primary-900/30 text-primary-700 dark:text-primary-300 text-sm font-medium mb-6">
              <Sparkles className="w-4 h-4" />
              <span>AI-Powered Automation Portal</span>
            </div>
            <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold text-gray-900 dark:text-white mb-6 leading-tight">
              Your AI Assistant for <span className="text-primary-600 dark:text-primary-400">Work</span> & <span className="text-primary-600 dark:text-primary-400">Automation</span>
            </h1>
            <p className="text-xl sm:text-2xl text-gray-600 dark:text-gray-300 mb-10 max-w-2xl mx-auto">
              Chat, analyze documents, automate workflows, track tasks, and get AI suggestions—all in one intelligent platform.
            </p>
            <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
              <Link href="/register" className="w-full sm:w-auto px-8 py-4 bg-primary-600 text-white rounded-xl font-semibold text-lg hover:bg-primary-700 transition-all shadow-lg hover:shadow-xl">
                Start Free
                <ArrowRight className="w-5 h-5 ml-2 inline-block" />
              </Link>
              <Link href="#features" className="w-full sm:w-auto px-8 py-4 border-2 border-gray-300 dark:border-gray-600 text-gray-700 dark:text-gray-200 rounded-xl font-semibold text-lg hover:border-primary-600 hover:text-primary-600 dark:hover:text-primary-400 transition-all">
                View Features
              </Link>
            </div>
          </div>
        </section>

        <section id="features" className="py-20 bg-white dark:bg-gray-900">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="text-center mb-16">
              <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">Everything You Need to Work Smarter</h2>
              <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
                Six powerful modules seamlessly integrated to boost your productivity.
              </p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
              {features.map((feature, index) => (
                <div key={index} className="group p-8 rounded-2xl bg-gray-50 dark:bg-gray-800 border border-gray-200 dark:border-gray-700 hover:border-primary-500 dark:hover:border-primary-500 transition-all hover:shadow-xl">
                  <div className={`w-14 h-14 rounded-xl bg-primary-100 dark:bg-primary-900/30 flex items-center justify-center mb-6 ${feature.color}`}>
                    <feature.icon className="w-7 h-7" />
                  </div>
                  <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-3">{feature.title}</h3>
                  <p className="text-gray-600 dark:text-gray-300">{feature.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="pricing" className="py-20 bg-gray-50 dark:bg-gray-800">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="text-center mb-16">
              <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">Simple, Transparent Pricing</h2>
              <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
                Start free, upgrade when you need more. No hidden fees.
              </p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
              <div className="p-8 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-700">
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">Free</h3>
                <div className="text-4xl font-bold text-gray-900 dark:text-white mb-2">$0<span className="text-lg font-normal text-gray-500">/month</span></div>
                <p className="text-gray-600 dark:text-gray-300 mb-6">Perfect for getting started</p>
                <ul className="space-y-3 mb-8">
                  {['Chat Interface', 'Document Q&A (5 docs)', '3 Workflows', 'Task Tracking', 'Basic Notifications'].map((item, i) => (
                    <li key={i} className="flex items-center gap-3 text-gray-600 dark:text-gray-300">
                      <CheckSquare className="w-5 h-5 text-green-500 flex-shrink-0" />
                      {item}
                    </li>
                  ))}
                </ul>
                <button className="w-full py-3 border-2 border-gray-300 dark:border-gray-600 rounded-xl font-semibold text-gray-700 dark:text-gray-200 hover:border-primary-600 hover:text-primary-600 transition-colors">Get Started</button>
              </div>
              <div className="p-8 rounded-2xl bg-primary-600 text-white relative overflow-hidden">
                <div className="absolute top-0 right-0 w-24 h-24 bg-primary-500/30 rounded-full -translate-x-1/2 translate-y-1/2"></div>
                <div className="absolute top-0 left-1/2 -translate-x-1/2 px-3 py-1 bg-white/20 text-xs font-medium rounded-full">Most Popular</div>
                <h3 className="text-xl font-semibold mb-2 relative z-10">Pro</h3>
                <div className="text-4xl font-bold mb-2 relative z-10">$29<span className="text-lg font-normal opacity-75">/month</span></div>
                <p className="text-primary-100 mb-6 relative z-10">For power users & teams</p>
                <ul className="space-y-3 mb-8 relative z-10">
                  {['Everything in Free', 'Unlimited Documents', 'Unlimited Workflows', 'Advanced AI Suggestions', 'Priority Support', 'API Access'].map((item, i) => (
                    <li key={i} className="flex items-center gap-3">
                      <CheckSquare className="w-5 h-5 text-green-300 flex-shrink-0" />
                      {item}
                    </li>
                  ))}
                </ul>
                <button className="w-full py-3 bg-white text-primary-600 rounded-xl font-semibold hover:bg-primary-50 transition-colors relative z-10">Upgrade to Pro</button>
              </div>
              <div className="p-8 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-700">
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">Enterprise</h3>
                <div className="text-4xl font-bold text-gray-900 dark:text-white mb-2">Custom</div>
                <p className="text-gray-600 dark:text-gray-300 mb-6">For large organizations</p>
                <ul className="space-y-3 mb-8">
                  {['Everything in Pro', 'Custom Deployments', 'SSO & Audit Logs', 'Dedicated Support', 'SLA Guarantee', 'On-premise Option'].map((item, i) => (
                    <li key={i} className="flex items-center gap-3 text-gray-600 dark:text-gray-300">
                      <CheckSquare className="w-5 h-5 text-green-500 flex-shrink-0" />
                      {item}
                    </li>
                  ))}
                </ul>
                <button className="w-full py-3 border-2 border-gray-300 dark:border-gray-600 rounded-xl font-semibold text-gray-700 dark:text-gray-200 hover:border-primary-600 hover:text-primary-600 transition-colors">Contact Sales</button>
              </div>
            </div>
          </div>
        </section>
      </main>

      <footer className="bg-gray-900 text-gray-400 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <Bot className="w-8 h-8 text-primary-400" />
              <span className="text-xl font-bold text-white">cogniops</span>
            </div>
            <p className="text-sm">© 2024 cogniops. Built with AI.</p>
            <div className="flex items-center gap-6">
              <a href="#" className="hover:text-white transition-colors">Privacy</a>
              <a href="#" className="hover:text-white transition-colors">Terms</a>
              <a href="#" className="hover:text-white transition-colors">Contact</a>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}