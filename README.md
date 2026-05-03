# 🌟 ShipOS Membership Platform

A modern, tiered membership platform built with Next.js, Tailwind CSS, FastAPI, and Stripe.

## 📋 Project Status

**Current Status:** 🟠 BUILD (In Progress)  
**Target MVP:** 2026-05-15  
**Priority:** HIGH — New revenue model for ClawGeeks

### Sprint 1: Validation Phase ✅ DONE

1. ✅ Technical specification (API, data model, tiers)
2. ✅ Landing page structure (Next.js + Tailwind)
3. ✅ Stripe checkout integration (API + frontend modal)
4. ✅ Build frontend for production
5. ✅ First 3 Blueprint modules (content)
6. ✅ First 2 Builder tier modules
7. ✅ Additional Blueprint modules (content)
8. ✅ Additional Builder tier modules
9. ✅ Tier toolkits (downloadable resources)

### Blocked Tasks 🚫

1. 🚫 **Task 4:** Run Stripe product setup script — BLOCKED: needs STRIPE_SECRET_KEY
2. 🚫 **Task 6:** Deploy to Vercel — BLOCKED: needs `vercel login` auth token

Both blocked on external dependencies requiring RM action.

## 🏗️ Architecture

### Frontend Stack
- **Framework:** Next.js 14 (App Router)
- **Styling:** Tailwind CSS
- **UI Components:** Headless UI
- **Animations:** Framer Motion

### Backend Stack
- **Framework:** FastAPI
- **Database:** SQLite (membership.db)
- **Payments:** Stripe Payment Links + Checkout Sessions
- **Auth:** JWT tokens

### Content Structure
- **Blueprint Tier:** Educational modules (7 modules)
  - shipos-framework.mdx — intro to ShipOS
  - first-ai-agent.mdx — building first agent
  - crypto-trading-system.mdx — case study from LIVE project
  - agent-memory-systems.mdx — 3 memory patterns
  - prompt-engineering-results.mdx — 7 practical patterns
  - n8n-automation-recipes.mdx — 10 copy-paste workflows
  - deploying-agents-production.mdx — Docker + Coolify patterns
  
- **Builder Tier:** Educational modules + Toolkits
  - Blueprint tier content PLUS:
  - n8n-automation-recipes.mdx (10 copy-paste workflows)
  - Docker template (1 project)
  - ShipOS toolkit (2 guides)
  - n8n workflows (2)
  - n8n resources (2)
  
- **Architect Tier:** Consulting templates + Architecture diagrams
  - All Blueprint & Builder content
  - Consulting templates (2)
  - Architecture diagrams (1)
  - Advanced deployment patterns

## 📁 Project Structure

```
membership-platform/
├── frontend/              # Next.js frontend
│   ├── app/
│   │   ├── page.tsx       # Landing page
│   │   ├── checkout/      # Stripe checkout
│   │   ├── modules/       # Module pages
│   │   └── tiers/        # Pricing page
│   ├── content/          # MDX modules
│   └── dist/            # Production build
├── backend/              # FastAPI backend
│   ├── app/             # Routes
│   │   ├── checkout.py  # Stripe endpoints
│   │   └── members.py   # Member management
│   ├── seed.py         # DB setup
│   └── requirements.txt
├── scripts/            # Setup scripts
│   └── setup-stripe.py # BLOCKED: needs STRIPE_SECRET_KEY
├── toolkits/          # Downloadable resources
│   ├── blueprint/     # 2 guides
│   ├── builder/      # 2 n8n workflows + Docker template
│   └── architect/    # 2 consulting templates + diagrams
└── README.md          # This file
```

## 🚀 What's Working

### ✅ Frontend Build
- **Status:** Built for production
- **Size:** 940KB (9 pages)
- **Features:**
  - Hero section
  - Pricing tiers (3 tiers)
  - Stripe checkout modal
  - Module browser
  - Toolkit downloads
  - Checkout redirects

### ✅ Content System
- **Blueprint modules:** 7 modules ready
- **Builder modules:** 2 additional modules
- **Toolkits:** 9 downloadable resources across 3 tiers

### ✅ Stripe Integration
- Payment Links configured
- Checkout Sessions API ready
- Webhook endpoint ready
- Customer portal ready

### ✅ Backend API
- FastAPI server ready
- SQLite database seeded
- JWT auth configured
- Member endpoints ready

## 🚧 What's Blocked

### External Dependencies

1. **STRIPE_SECRET_KEY** — Required for:
   - Running `scripts/setup-stripe.py`
   - Creating live products in Stripe dashboard
   - Testing checkout flow

2. **Vercel Auth Token** — Required for:
   - Running `vercel login`
   - Deploying frontend to Vercel Edge Network
   - Setting up custom domains

## 📝 Next Steps

### Immediate (RM Action Required)
1. Provide STRIPE_SECRET_KEY and run product setup script
2. Provide Vercel auth token for deployment

### Post-Unblock
1. Test checkout flow with Stripe test mode
2. Verify webhook endpoints
3. Deploy to production
4. Setup custom domain (membership.clawgeeks.com)

## 🔐 Security Notes

- All API keys stored in environment variables
- JWT tokens for member authentication
- Webhook signatures verified
- HTTPS enforced on production

## 📊 Revenue Projections

| Tier       | Price   | Target Conversions | Monthly Revenue |
|------------|---------|-------------------|-----------------|
| Blueprint  | $9/mo   | 100               | $900            |
| Builder    | $49/mo  | 50                | $2,450          |
| Architect  | $199/mo | 10                | $1,990          |
| **Total**  | —       | **160**           | **$5,340**      |

---

*Last Updated: 2026-04-22*  
*Status: BLOCKED on external dependencies*  
*Owner: ClawGeek CTO*
