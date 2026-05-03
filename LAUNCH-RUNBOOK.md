# Membership Platform Launch Runbook

**Purpose:** One-command deployment sequence once STRIPE_SECRET_KEY is available.

**Prerequisites:**
- [ ] STRIPE_SECRET_KEY added to Infisical (`/integrations/membership-platform/STRIPE_SECRET_KEY`)
- [ ] GitHub repo `clawgeeks/membership-platform` created (public or PAT configured in Coolify)
- [ ] This code pushed to GitHub

---

## Phase 1: Stripe Product Setup (5 minutes)

```bash
# SSH to server
ssh root@178.156.241.169

# Navigate to project
cd /data/workspace-cto/membership-platform

# Source Infisical secrets
export $(infisical export --env=production --path=/integrations/membership-platform --format=dotenv)

# Verify Stripe key loaded
echo $STRIPE_SECRET_KEY | cut -c1-12
# Expected: sk_live_... or sk_test_...

# Run product setup
python3 scripts/setup-stripe.py
```

**Expected output:**
```
✅ Created product: Blueprint Tier (price_xxx)
✅ Created product: Builder Tier (price_yyy)
✅ Created product: Architect Tier (price_zzz)
Stripe products created successfully.
```

---

## Phase 2: Production Environment Setup (2 minutes)

```bash
# Create production .env
cp backend/.env.production backend/.env.production.backup
cat > backend/.env.production << 'EOF'
STRIPE_SECRET_KEY=${STRIPE_SECRET_KEY}
STRIPE_PUBLISHABLE_KEY=pk_live_REPLACE_WITH_YOUR_PUBLISHABLE_KEY
STRIPE_WEBHOOK_SECRET=whsec_REPLACE_AFTER_WEBHOOK_SETUP
FRONTEND_URL=https://membership.clawgeeks.com
API_URL=https://membership.clawgeeks.com/api

# Security
SECRET_KEY=$(openssl rand -hex 32)

# Optional integrations
SMTP_HOST=
SMTP_PORT=587
SMTP_USER=
SMTP_PASS=
NOTIFY_EMAIL=
EOF

# Note: Coolify will inject these from Infisical
```

---

## Phase 3: Coolify Deployment (10 minutes)

1. **Login to Coolify:** https://claw.jogeeks.com
2. **Create new project:** "membership-platform"
3. **Source:** Select GitHub → `clawgeeks/membership-platform`
4. **Build type:** Docker Compose
5. **Environment variables:** Add from Infisical `/integrations/membership-platform`
6. **Deploy**

**Verify deployment:**
```bash
curl https://membership.clawgeeks.com/api/health
# Expected: {"status":"ok","version":"1.0.0"}
```

---

## Phase 4: Stripe Webhook Setup (5 minutes)

1. Go to Stripe Dashboard → Developers → Webhooks
2. **Add endpoint:**
   - URL: `https://membership.clawgeeks.com/api/v1/webhooks/stripe`
   - Events to listen:
     - `checkout.session.completed`
     - `customer.subscription.created`
     - `customer.subscription.deleted`
     - `invoice.payment_succeeded`

3. **Copy webhook secret:** `whsec_xxx`
4. **Add to Infisical:** `/integrations/membership-platform/STRIPE_WEBHOOK_SECRET`
5. **Redeploy in Coolify**

---

## Phase 5: Smoke Tests (10 minutes)

```bash
# Test checkout flow (use Stripe test mode first!)
# 1. Visit https://membership.clawgeeks.com
# 2. Click "Join Blueprint"
# 3. Use Stripe test card: 4242 4242 4242 4242
# 4. Any future date, any CVC, any ZIP

# Verify webhook received
curl https://membership.clawgeeks.com/api/v1/admin/webhook-log
```

---

## Phase 6: Go Live Checklist

- [ ] Stripe products created
- [ ] Coolify deployment successful
- [ ] Health endpoint responding `{"status":"ok"}`
- [ ] Test checkout completes successfully
- [ ] Webhook events received and processed
- [ ] Welcome email sent after checkout (configure in Stripe settings or n8n)
- [ ] SSL certificate active (Let's Encrypt auto-enabled in Coolify)

---

## Troubleshooting

### "Failed to create product" during setup
- Check STRIPE_SECRET_KEY is valid (`sk_live_` or `sk_test_` prefix)
- Verify key has product creation permissions

### "Health check failed"
- Check Coolify logs: Project → Logs → Backend
- Verify all env vars loaded from Infisical

### "Webhook not received"
- Verify webhook URL is publicly accessible
- Check Stripe webhook dashboard for failed attempts
- Review backend logs for webhook errors

---

## Post-Launch Actions

1. **Configure email provider** (SendGrid/Mailgun) in `.env.production`
2. **Set up monitoring** (already in toolkits/architect)
3. **Create first announcement** (Blotato pipeline)
4. **Track metrics:** Stripe dashboard + custom events

**Time to complete:** ~30 minutes end-to-end
**Rollback:** Disable products in Stripe or stop Coolify deployment
