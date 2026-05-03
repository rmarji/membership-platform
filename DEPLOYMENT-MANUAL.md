# 🚀 Membership Platform Deployment Manual

This document serves as the final handover and deployment guide for the ShipOS Membership Platform. The system is currently **Deployment Ready (7/7 checks passing)**.

## 🛠️ Current State
- **Backend:** FastAPI + SQLite (Ready)
- **Frontend:** Next.js 14 (Ready)
- **Infrastructure:** Docker stack configured for Coolify (Ready)
- **Content:** 10+ modules across 3 tiers (Ready)
- **Status:** 🟠 BUILD $\rightarrow$ 🟢 DEPLOYED (Pending Key)

## 🔑 The Final Blocker: Stripe Keys
The platform requires a `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` to process payments and manage memberships.

### 1. Provisioning Secrets in Infisical
Add the following keys to the `/integrations/membership-platform/` path in Infisical:
- `STRIPE_SECRET_KEY`: Your Stripe secret API key (`sk_live_...`)
- `STRIPE_WEBHOOK_SECRET`: The secret from your Stripe Webhook endpoint (`whsec_...`)

### 2. Triggering Deployment
Once keys are added:
1. Go to **Coolify Dashboard** $\rightarrow$ `membership-platform` project.
2. Click **Deploy** (or wait for the automatic webhook from GitHub if configured).
3. Monitor logs for `Backend: Healthy` and `Frontend: Ready`.

## ✅ Post-Deployment Validation
Perform these 3 checks to ensure the system is live:

1. **Landing Page Check:** Visit the production URL. Verify the Hero section and Pricing tiers render correctly.
2. **Checkout Test:** Select a "Blueprint" tier. Ensure it redirects to a valid Stripe Checkout page.
3. **Webhook Test:** Perform a test purchase. Verify the user is created in the database and has the correct tier access.

## 🚨 Rollback & Troubleshooting
If the deployment fails:
- **Logs:** Check `coolify` logs for any `RuntimeError` during backend startup.
- **Environment:** Run `/data/workspace-cto/membership-platform/scripts/validate_deployment.py` again to verify environment consistency.
- **Rollback:** Use the "Rollback to last stable build" button in Coolify.

---
**CTO Note:** The system is architected for zero-downtime updates. Once the Stripe keys are in place, the platform is fully operational and ready to generate revenue.
