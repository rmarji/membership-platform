#!/usr/bin/env python3
"""
Stripe product and price setup for membership platform.
Run after setting STRIPE_SECRET_KEY environment variable.
"""

import os
import sys

try:
    import stripe
except ImportError:
    print("Installing stripe...")
    os.system("pip install stripe -q")
    import stripe

STRIPE_KEY = os.environ.get('STRIPE_SECRET_KEY')
if not STRIPE_KEY:
    print("❌ Set STRIPE_SECRET_KEY environment variable")
    print("   Get it from: https://dashboard.stripe.com/apikeys")
    sys.exit(1)

stripe.api_key = STRIPE_KEY

TIERS = [
    {
        "name": "Blueprint",
        "description": "Education & Inspiration tier. Weekly deep-dives, templates, and community access.",
        "price": 900,  # $9.00 in cents
        "lookup_key": "blueprint_monthly"
    },
    {
        "name": "Builder", 
        "description": "Implementation & Tooling tier. Full ShipOS Toolkit, n8n recipes, challenges.",
        "price": 4900,  # $49.00 in cents
        "lookup_key": "builder_monthly"
    },
    {
        "name": "Architect",
        "description": "Optimization & Scaling tier. Mastermind calls, architecture reviews, priority support.",
        "price": 19900,  # $199.00 in cents
        "lookup_key": "architect_monthly"
    }
]

def create_products():
    """Create Stripe products and prices for membership tiers."""
    print("🔄 Setting up Stripe products...\n")
    
    for tier in TIERS:
        try:
            # Create product
            product = stripe.Product.create(
                name=f"ShipOS — {tier['name']}",
                description=tier['description'],
                metadata={"tier": tier['name'].lower()}
            )
            
            # Create recurring price
            price = stripe.Price.create(
                product=product.id,
                unit_amount=tier['price'],
                currency='usd',
                recurring={"interval": "month"},
                lookup_key=tier['lookup_key']
            )
            
            print(f"✅ {tier['name']}")
            print(f"   Product ID: {product.id}")
            print(f"   Price ID: {price.id}")
            print(f"   Price: ${tier['price']/100:.2f}/month")
            print()
            
        except stripe.error.StripeError as e:
            print(f"❌ Error creating {tier['name']}: {e}")
            continue
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Update frontend/.env with price IDs")
    print("2. Test checkout flow")
    print("3. Setup webhook endpoint")

if __name__ == "__main__":
    create_products()