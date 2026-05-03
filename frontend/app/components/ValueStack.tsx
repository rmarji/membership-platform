const values = [
  {
    title: 'Ship, Don\'t Consume',
    description: 'Every module is designed to get you shipping, not just learning. Theory is worthless without output.',
    icon: '🚀'
  },
  {
    title: 'Accountability Built In',
    description: 'Progress tracked by shipped projects, not hours watched. The dashboard enforces the habit.',
    icon: '📊'
  },
  {
    title: 'Real Projects, Real Results',
    description: 'We build actual agents that trade crypto, analyze sports, and automate workflows. Not toy examples.',
    icon: '💰'
  },
  {
    title: 'Community of Builders',
    description: 'Surround yourself with people shipping weekly, not people debating AI on Twitter.',
    icon: '🤝'
  },
  {
    title: 'Templates That Work',
    description: 'Get the same frameworks we use to ship 10+ agents per month. Tested, battle-hardened.',
    icon: '📋'
  },
  {
    title: 'Scale Your Fleet',
    description: 'Start with one agent. Learn to orchestrate ten. Build the AI-native business you actually want.',
    icon: '🏗️'
  }
]

export function ValueStack() {
  return (
    <section className="py-24 px-4 bg-gray-900" id="value">
      <div className="max-w-6xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
            Built for Output
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            ShipOS isn't just education. It's an accountability system designed to turn 
            AI tools into shipped projects.
          </p>
        </div>
        
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {values.map((value, i) => (
            <div key={i} className="p-6 rounded-xl bg-gray-800/50 border border-gray-700">
              <div className="text-3xl mb-4">{value.icon}</div>
              <h3 className="text-xl font-semibold text-white mb-2">{value.title}</h3>
              <p className="text-gray-400">{value.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}