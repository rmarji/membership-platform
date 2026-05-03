export default function SuccessPage({
  searchParams,
}: {
  searchParams: { session_id?: string }
}) {
  return (
    <div className="min-h-screen bg-gray-950 flex items-center justify-center p-4">
      <div className="max-w-md w-full text-center">
        <div className="mb-6">
          <div className="w-16 h-16 bg-green-500/20 text-green-400 rounded-full flex items-center justify-center mx-auto mb-4">
            <svg className="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
            </svg>
          </div>
          <h1 className="text-3xl font-bold text-white mb-2">Welcome aboard! 🎉</h1>
          <p className="text-gray-400">
            Your subscription is active. Check your email for next steps.
          </p>
        </div>

        <div className="bg-gray-900 border border-gray-800 rounded-xl p-6 mb-6">
          <h3 className="text-lg font-semibold text-white mb-4">What's next?</h3>
          <ul className="text-left text-gray-400 space-y-2">
            <li className="flex items-center gap-2">
              <span className="text-blue-400">1.</span>
              Check your email for account setup link
            </li>
            <li className="flex items-center gap-2">
              <span className="text-blue-400">2.</span>
              Join the community Discord
            </li>
            <li className="flex items-center gap-2">
              <span className="text-blue-400">3.</span>
              Access your first blueprint module
            </li>
          </ul>
        </div>

        <a
          href="/"
          className="inline-block px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors"
        >
          Go to Dashboard →
        </a>
      </div>
    </div>
  )
}
