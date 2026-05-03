import fs from 'fs'
import path from 'path'
import matter from 'gray-matter'

const contentDirectory = path.join(process.cwd(), '..', 'content', 'modules')

export interface ModuleMetadata {
  title: string
  slug: string
  tier_required: 'blueprint' | 'builder' | 'architect'
  published_at: string
  order_index: number
  description: string
  estimated_read_time: string
  prerequisites?: string[]
}

export interface Module {
  metadata: ModuleMetadata
  content: string
}

export function getAllModules(): Module[] {
  const fileNames = fs.readdirSync(contentDirectory)
  
  return fileNames
    .filter((fn) => fn.endsWith('.mdx'))
    .map((fileName) => {
      const slug = fileName.replace(/\.mdx$/, '')
      const fullPath = path.join(contentDirectory, fileName)
      const fileContents = fs.readFileSync(fullPath, 'utf8')
      const { data, content } = matter(fileContents)
      
      return {
        metadata: { ...data, slug } as ModuleMetadata,
        content,
      }
    })
    .sort((a, b) => a.metadata.order_index - b.metadata.order_index)
}

export function getModuleBySlug(slug: string): Module | null {
  try {
    const fullPath = path.join(contentDirectory, `${slug}.mdx`)
    const fileContents = fs.readFileSync(fullPath, 'utf8')
    const { data, content } = matter(fileContents)
    
    return {
      metadata: { ...data, slug } as ModuleMetadata,
      content,
    }
  } catch {
    return null
  }
}

export function getModulesByTier(tier: string): Module[] {
  const all = getAllModules()
  const tierOrder = { blueprint: 1, builder: 2, architect: 3 }
  const userLevel = tierOrder[tier as keyof typeof tierOrder] || 1
  
  return all.filter((m) => {
    const moduleLevel = tierOrder[m.metadata.tier_required] || 1
    return moduleLevel <= userLevel
  })
}
