const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export interface CheckoutSessionRequest {
  price_id: string
  email: string
  password?: string
}

export interface CheckoutSessionResponse {
  session_url: string
}

export interface StripeConfig {
  publishable_key: string
  prices: {
    blueprint: string
    builder: string
    architect: string
  }
}

export async function createCheckoutSession(
  data: CheckoutSessionRequest
): Promise<CheckoutSessionResponse> {
  const response = await fetch(`${API_URL}/api/v1/checkout/create-session`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })

  if (!response.ok) {
    const error = await response.json()
    throw new Error(error.detail || 'Failed to create checkout session')
  }

  return response.json()
}

export async function getStripeConfig(): Promise<StripeConfig> {
  const response = await fetch(`${API_URL}/api/v1/checkout/config`)
  
  if (!response.ok) {
    throw new Error('Failed to load Stripe config')
  }

  return response.json()
}

// Price IDs for local testing (replace with API call in production)
export const PRICE_IDS = {
  blueprint: process.env.NEXT_PUBLIC_STRIPE_BLUEPRINT_PRICE || '',
  builder: process.env.NEXT_PUBLIC_STRIPE_BUILDER_PRICE || '',
  architect: process.env.NEXT_PUBLIC_STRIPE_ARCHITECT_PRICE || '',
}
