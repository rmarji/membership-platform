import { ModuleCard } from '../components/ModuleCard'

const modules = [
  {
    title: 'The ShipOS Framework',
    slug: 'shipos-framework',
    description: 'The operating system for shipping AI projects. Learn the 5-phase system that turns ideas into deployed products.',
    tier_required: 'blueprint',
    estimated_read_time: '12 min',
    order_index: 1,
  },
  {
    title: 'Building Your First AI Agent',
    slug: 'first-ai-agent',
    description: 'From zero to working agent in 90 minutes. Build something that actually does things, not just chats.',
    tier_required: 'blueprint',
    estimated_read_time: '15 min',
    order_index: 2,
    prerequisites: ['shipos-framework'],
  },
  {
    title: 'How We Built a Production Crypto Trading System',
    slug: 'crypto-trading-system',
    description: 'From spreadsheet tracking to automated trading. How ShipOS delivered a validated crypto trading system in 30 days.',
    tier_required: 'blueprint',
    estimated_read_time: '14 min',
    order_index: 3,
    prerequisites: ['shipos-framework'],
  },
]

export default function ModulesPage() {
  return (
    <div className="min-h-screen bg-gray-950">
      <header className="border-b border-gray-800 bg-gray-900/50">
        <div className="max-w-6xl mx-auto px-6 py-8">
          <div className="flex items-center justify-between">
            <div>
              <a
                href="/"
                className="text-gray-500 hover:text-gray-300 text-sm mb-4 block"
              >
                ← Back to Home
              </a>
              <h1 className="text-3xl font-bold text-white">Blueprint Modules</h1>
              <p className="text-gray-400 mt-2">
                Your path from curiosity to capability. Start with Module 1.
              </p>
            </div>
            
            <div className="text-right">
              <div className="text-3xl font-bold text-white">{modules.length}</div>
              <div className="text-sm text-gray-500">Modules</div>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-6 py-12">
        <div className="grid md:grid-cols-2 gap-6">
          {modules.map((module) => (
            <ModuleCard key={module.slug} {...module} />
          ))}
        </div>

        {/* Coming soon */}
        <div className="mt-16 p-8 rounded-xl bg-gray-900/50 border border-gray-800">
          <h2 className="text-xl font-bold text-white mb-3">More modules coming soon</h2>
          <p className="text-gray-400">
            New modules drop weekly. Upgrade to Builder tier for access to 
            implementation guides, n8n recipes, and the full toolkit.
          </p>
          <a
            href="/#tiers"
            className="inline-block mt-4 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors"
          >
            Upgrade to Builder →
          </a>
        </div>
      </main>
    </div>
  )
}
