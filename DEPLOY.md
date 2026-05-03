# 🚀 Coolify Deployment Guide

Deploy the Membership Platform to your existing Coolify infrastructure as a Vercel alternative.

## Quick Deploy

### Option 1: Docker Compose Stack (Recommended)

1. **Create new Stack in Coolify:**
   - Name: `membership-platform`
   - Source: Git Repository
   - Repository: `https://github.com/clawgeeks/membership-platform`
   - Branch: `main`

2. **Set Environment Variables in Coolify UI:**
   - Copy contents of `backend/.env.production.example`
   - Paste into Coolify → Services → membership-backend → Environment
   - **CRITICAL:** Replace placeholder values with actual keys

3. **Deploy:**
   - Coolify auto-detects docker-compose.yml
   - Builds frontend and backend containers
   - Healthchecks ensure clean deployment

### Option 2: Separate Services (More Control)

Deploy as two separate resources for independent scaling:

#### Backend (FastAPI)
- **Type:** Nixpacks or Docker
- **Build Command:** `docker build -t membership-backend ./backend`
- **Port:** 8000
- **Health Check:** `GET /api/v1/health`
- **Persistent Volume:** `/app/data`
- **Restart:** Always

#### Frontend (Next.js Static)
- **Type:** Static Site or Docker
- **Build Command:** `docker build -t membership-frontend ./frontend`
- **Port:** 80 (nginx)
- **Health Check:** `GET /`

## Production Checklist

### Before First Deploy
- [ ] Generate secure SECRET_KEY
- [ ] Set up Stripe account + products
- [ ] Configure production domain
- [ ] Enable HTTPS (Coolify auto-generates SSL)

### Environment Setup
```bash
# Generate secure key
python3 -c "import secrets; print(secrets.token_hex(32))"

# Stripe products (after unblocking Task 4)
cd scripts && python3 setup-stripe.py
```

### Domain Configuration
- Target domain: `membership.clawgeeks.com`
- Alternative: `membership.claw.jogeeks.com` (existing subdomain)

## Health Monitoring

**Backend Health:**
```bash
curl https://YOUR_DOMAIN/api/v1/health
# Expected: {"status": "healthy", "service": "ShipOS Membership Platform"}
```

**Frontend Health:**
```bash
curl -I https://YOUR_DOMAIN/
# Expected: HTTP 200
```

## Rolling Back

```bash
# Coolify CLI
coolify services:stop membership-platform
coolify services:rollback membership-platform [PREVIOUS_COMMIT]
```

## Blockers Resolved

| Issue | Vercel | Coolify |
|-------|--------|---------|
| Auth Token Required | ✅ Yes | ❌ No — uses SSH key |
| Custom Domain | Config in UI | Config in UI |
| SSL Certificate | Auto | Auto (Let's Encrypt) |
| Build Minutes | 6,000/mo included | Unlimited (self-hosted) |

**Status:** Unblocked. Ready to deploy via Coolify without Vercel auth token.

---
*Created: 2026-04-23*  
*Alternative: Docker Compose local → Coolify*
