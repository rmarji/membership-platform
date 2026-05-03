# n8n Workflow Collection

Ready-to-import workflows for the Builder tier.

## How to Import

1. Copy the JSON from any workflow file
2. In n8n: Settings → Import from JSON
3. Update credentials (Google, Notion, etc.)
4. Activate and schedule

## Workflows Included

| Workflow | Purpose | Schedule |
|----------|---------|----------|
| `daily_briefing.json` | Morning summary: calendar + weather + tasks | Daily 8am |
| `rss_to_notion.json` | Blog/news → Notion database | Every 2 hours |
| `form_to_crm.json` | Google Forms → Pipedrive | On form submit |

---

## Credential Notes

- **Google:** Requires OAuth2 app, calendar + sheets scopes
- **Notion:** Integration token + database ID
- **Pipedrive:** API token from settings

All workflows assume you'll customize the specific IDs to match your accounts.
