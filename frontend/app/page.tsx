import { PricingTier } from './components/PricingTier'
import { Hero } from './components/Hero'
import { ValueStack } from './components/ValueStack'

const tiers = [
  {
    name: 'Blueprint',
    price: 9,
    description: 'Education & Inspiration',
    features: [
      'Weekly deep-dives into shipped projects',
      'Basic SOUL.md & USER.md templates',
      'Read-only Success Gallery access',
      'Community Discord (read-only)',
      'ShipOS framework introduction'
    ],
    cta: 'Start Building',
    popular: false,
    color: 'emerald' as const
  },
  {
    name: 'Builder',
    price: 49,
    description: 'Implementation & Tooling',
    features: [
      'Everything in Blueprint',
      'Full ShipOS Toolkit access',
      'n8n recipes & API wrapper library',
      'Community Discord (full access)',
      'Monthly Build-a-Bot challenges',
      'Template library downloads',
      'Peer project reviews'
    ],
    cta: 'Become a Builder',
    popular: true,
    color: 'blue' as const
  },
  {
    name: 'Architect',
    price: 199,
    description: 'Optimization & Scaling',
    features: [
      'Everything in Builder',
      'Monthly mastermind calls',
      'Custom architecture reviews',
      'Multi-agent orchestration templates',
      'Priority support (48h response)',
      'Private Circle community',
      'Early access to new frameworks'
    ],
    cta: 'Join the Architects',
    popular: false,
    color: 'purple' as const
  }
]

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gray-950">
      <Hero />
      
      <section className="py-24 px-4" id="tiers">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-white mb-4">
              Choose Your Path
            </h2>
            <p className="text-xl text-gray-400 max-w-2xl mx-auto">
              Move from curiosity to capability. Each tier is designed to get you 
              shipping at the level you are ready for.
            </p>
          </div>
          
          <div className="grid md:grid-cols-3 gap-8">
            {tiers.map((tier) => (
              <PricingTier key={tier.name} {...tier} />
            ))}
          </div>
        </div>
      </section>
      
      <ValueStack />
      
      <section className="py-24 px-4 bg-gray-900">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-3xl font-bold text-white mb-6">
            Stop Reading. Start Shipping.
          </h2>
          <p className="text-xl text-gray-400 mb-8">
            The difference between people who "want to use AI" and people who 
            "ship AI projects" isn't talent. It's a system. ShipOS is that system.
          </p>
          <a
            href="#tiers"
            className="inline-block px-8 py-4 bg-blue-600 hover:bg-blue-700 
                       text-white font-semibold rounded-lg transition-colors"
          >
            Get Started →
          </a>
        </div>
      </section>
    </div>
  )
}