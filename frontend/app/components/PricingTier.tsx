'use client'

import { useState } from 'react'
import { createCheckoutSession, PRICE_IDS } from '@/lib/api'

interface PricingTierProps {
  name: string
  price: number
  description: string
  features: string[]
  cta: string
  popular: boolean
  color: 'emerald' | 'blue' | 'purple'
}

const colorMap = {
  emerald: {
    border: 'border-emerald-500/30',
    badge: 'bg-emerald-500/20 text-emerald-300',
    button: 'bg-emerald-600 hover:bg-emerald-700',
    feature: 'text-emerald-400'
  },
  blue: {
    border: 'border-blue-500',
    badge: 'bg-blue-500/20 text-blue-300',
    button: 'bg-blue-600 hover:bg-blue-700',
    feature: 'text-blue-400'
  },
  purple: {
    border: 'border-purple-500/30',
    badge: 'bg-purple-500/20 text-purple-300',
    button: 'bg-purple-600 hover:bg-purple-700',
    feature: 'text-purple-400'
  }
}

const tierToPriceKey: Record<string, keyof typeof PRICE_IDS> = {
  'Blueprint': 'blueprint',
  'Builder': 'builder',
  'Architect': 'architect'
}

function CheckoutModal({ tier, onClose }: { tier: string; onClose: () => void }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [isNewUser, setIsNewUser] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError('')

    const priceKey = tierToPriceKey[tier]
    const priceId = PRICE_IDS[priceKey]

    if (!priceId) {
      setError('Price not configured. Please contact support.')
      setLoading(false)
      return
    }

    try {
      const { session_url } = await createCheckoutSession({
        price_id: priceId,
        email,
        password: isNewUser ? password : undefined,
      })
      window.location.href = session_url
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="fixed inset-0 bg-black/70 flex items-center justify-center z-50 p-4">
      <div className="bg-gray-900 rounded-2xl p-8 max-w-md w-full border border-gray-700">
        <h3 className="text-2xl font-bold text-white mb-2">Subscribe to {tier}</h3>
        <p className="text-gray-400 mb-6">Enter your details to continue</p>
        
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1">Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-2 bg-gray-800 border border-gray-700 rounded-lg text-white focus:outline-none focus:border-blue-500"
              required
            />
          </div>

          <div className="flex items-center gap-2">
            <input
              type="checkbox"
              id="new-user"
              checked={isNewUser}
              onChange={(e) => setIsNewUser(e.target.checked)}
              className="rounded border-gray-600"
            />
            <label htmlFor="new-user" className="text-sm text-gray-300">
              I'm a new user
            </label>
          </div>

          {isNewUser && (
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1">Password</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full px-4 py-2 bg-gray-800 border border-gray-700 rounded-lg text-white focus:outline-none focus:border-blue-500"
                required={isNewUser}
                minLength={8}
              />
            </div>
          )}

          {error && (
            <div className="text-red-400 text-sm">{error}</div>
          )}

          <div className="flex gap-3 pt-2">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 py-2 px-4 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex-1 py-2 px-4 bg-blue-600 hover:bg-blue-700 disabled:bg-blue-800 text-white rounded-lg transition-colors"
            >
              {loading ? 'Loading...' : 'Continue'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export function PricingTier({
  name,
  price,
  description,
  features,
  cta,
  popular,
  color
}: PricingTierProps) {
  const [showModal, setShowModal] = useState(false)
  const colors = colorMap[color]
  
  return (
    <>
      <div className={`
        relative rounded-2xl border-2 p-8 
        ${popular ? colors.border : 'border-gray-800'}
        ${popular ? 'bg-gray-900/80 scale-105' : 'bg-gray-900/50'}
      `}>
        {popular && (
          <div className={`
            absolute -top-4 left-1/2 -translate-x-1/2 
            px-4 py-1 rounded-full text-sm font-medium
            ${colors.badge}
          `}>
            Most Popular
          </div>
        )}
        
        <div className="mb-6">
          <h3 className="text-2xl font-bold text-white mb-2">{name}</h3>
          <p className="text-gray-400 text-sm">{description}</p>
        </div>
        
        <div className="mb-6">
          <span className="text-4xl font-bold text-white">${price}</span>
          <span className="text-gray-400">/month</span>
        </div>
        
        <ul className="space-y-3 mb-8">
          {features.map((feature, i) => (
            <li key={i} className="flex items-start gap-3">
              <svg className={`w-5 h-5 mt-0.5 ${colors.feature}`} fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
              <span className="text-gray-300 text-sm">{feature}</span>
            </li>
          ))}
        </ul>
        
        <button 
          onClick={() => setShowModal(true)}
          className={`
            w-full py-3 px-4 rounded-lg font-semibold text-white
            transition-colors ${colors.button}
          `}
        >
          {cta}
        </button>
      </div>

      {showModal && (
        <CheckoutModal tier={name} onClose={() => setShowModal(false)} />
      )}
    </>
  )
}