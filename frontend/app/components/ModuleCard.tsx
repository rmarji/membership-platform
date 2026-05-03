import Link from 'next/link'

interface ModuleCardProps {
  title: string
  slug: string
  description: string
  tier_required: string
  estimated_read_time: string
  order_index: number
  prerequisites?: string[]
}

export function ModuleCard({
  title,
  slug,
  description,
  tier_required,
  estimated_read_time,
  order_index,
  prerequisites,
}: ModuleCardProps) {
  const tierColors = {
    blueprint: 'border-emerald-500/30 bg-emerald-500/5',
    builder: 'border-blue-500/30 bg-blue-500/5',
    architect: 'border-purple-500/30 bg-purple-500/5',
  }

  const tierLabels = {
    blueprint: 'Blueprint',
    builder: 'Builder',
    architect: 'Architect',
  }

  return (
    <Link
      href={`/modules/${slug}`}
      className={`block p-6 rounded-xl border-2 ${tierColors[tier_required as keyof typeof tierColors] || tierColors.blueprint} hover:scale-[1.02] transition-transform`}
    >
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-medium text-gray-500 uppercase tracking-wide">
          Module {order_index}
        </span>
        <span className="text-xs px-2 py-1 rounded-full bg-gray-800 text-gray-400">
          {estimated_read_time}
        </span>
      </div>

      <h3 className="text-xl font-bold text-white mb-2">{title}</h3>
      <p className="text-gray-400 text-sm mb-4">{description}</p>

      <div className="flex items-center justify-between">
        <span className="text-xs text-gray-500">
          {tierLabels[tier_required as keyof typeof tierLabels] || 'Blueprint'}
        </span>
        <span className="text-blue-400 text-sm font-medium group-hover:text-blue-300">
          Start learning →
        </span>
      </div>

      {prerequisites && prerequisites.length > 0 && (
        <div className="mt-4 pt-4 border-t border-gray-800">
          <p className="text-xs text-gray-500">
            Requires: {prerequisites.join(', ')}
          </p>
        </div>
      )}
    </Link>
  )
}
