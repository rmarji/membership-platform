import { ModuleViewer } from '../../components/ModuleViewer'
import { getAllModules, getModuleBySlug } from '@/lib/content'

interface PageProps {
  params: { slug: string }
}

export default async function ModulePage({ params }: PageProps) {
  const { slug } = params
  const mod = getModuleBySlug(slug)
  
  if (!mod) {
    return (
      <div className="min-h-screen bg-gray-950 flex items-center justify-center">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-white mb-4">Module Not Found</h1>
          <p className="text-gray-400 mb-6">This module doesn&apos;t exist or isn&apos;t available yet.</p>
          <a href="/modules" className="text-blue-400 hover:text-blue-300">
            ← Back to Modules
          </a>
        </div>
      </div>
    )
  }

  return (
    <ModuleViewer
      title={mod.metadata.title}
      description={mod.metadata.description}
      content={mod.content}
      estimated_read_time={mod.metadata.estimated_read_time}
    />
  )
}

export function generateStaticParams() {
  return getAllModules().map((m) => ({ slug: m.metadata.slug }))
}

export const dynamicParams = false
