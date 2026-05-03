interface ModuleViewerProps {
  title: string
  content: string
  estimated_read_time: string
  description: string
}

export function ModuleViewer({
  title,
  content,
  estimated_read_time,
  description,
}: ModuleViewerProps) {
  // Simple escape for display
  const escapedContent = content
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')

  return (
    <div className="min-h-screen bg-gray-950">
      {/* Header */}
      <header className="border-b border-gray-800 bg-gray-900/50">
        <div className="max-w-4xl mx-auto px-6 py-8">
          <div className="flex items-center gap-4 mb-4">
            <a
              href="/modules"
              className="text-gray-500 hover:text-gray-300 text-sm"
            >
              ← Back to Modules
            </a>
            <span className="text-gray-600">| Module Viewer</span>
          </div>
          
          <h1 className="text-4xl font-bold text-white mb-3">{title}</h1>
          
          <p className="text-xl text-gray-400 mb-4">{description}</p>
          
          <div className="flex items-center gap-4 text-sm text-gray-500">
            <span>⏱️ {estimated_read_time}</span>
            <span>•</span>
            <span>📖 Blueprint Tier</span>
          </div>
        </div>
      </header>

      {/* Content */}
      <article className="max-w-3xl mx-auto px-6 py-12">
        <pre className="whitespace-pre-wrap text-gray-300 font-mono text-sm leading-relaxed">
          {escapedContent}
        </pre>

        {/* Module actions */}
        <div className="mt-16 pt-8 border-t border-gray-800">
          <h3 className="text-lg font-semibold text-white mb-4">
            Complete this module?
          </h3>
          <div className="flex gap-4">
            <button className="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors">
              Mark as Complete
            </button>
            <a
              href="/modules"
              className="px-6 py-3 border border-gray-700 hover:border-gray-600 text-gray-300 font-semibold rounded-lg transition-colors"
            >
              Next Module →
            </a>
          </div>
        </div>
      </article>
    </div>
  )
}
