export function Hero() {
  return (
    <section className="py-20 px-4 text-center">
      <div className="max-w-4xl mx-auto">
        <div className="inline-block mb-6 px-4 py-2 bg-blue-500/20 rounded-full">
          <span className="text-blue-300 font-medium">🚀 New: Membership now open</span>
        </div>
        
        <h1 className="text-5xl md:text-6xl font-bold text-white mb-6 leading-tight">
          ShipOS
          <span className="block text-blue-400">The Operating System for AI Output</span>
        </h1>
        
        <p className="text-xl md:text-2xl text-gray-400 mb-8 max-w-2xl mx-auto">
          Stop consuming AI content. Start shipping AI projects. 
          The membership platform that turns curiosity into capability.
        </p>
        
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <a
            href="#tiers"
            className="px-8 py-4 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors"
          >
            Join the Waitlist
          </a>
          <a
            href="#value"
            className="px-8 py-4 border border-gray-600 hover:border-gray-500 text-gray-300 font-semibold rounded-lg transition-colors"
          >
            See What's Inside
          </a>
        </div>
        
        <div className="mt-12 flex items-center justify-center gap-8 text-gray-500">
          <div className="flex items-center gap-2">
            <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
            </svg>
            <span>Cancel anytime</span>
          </div>
          <div className="flex items-center gap-2">
            <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
              <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
            </svg>
            <span>14-day guarantee</span>
          </div>
        </div>
      </div>
    </section>
  )
}