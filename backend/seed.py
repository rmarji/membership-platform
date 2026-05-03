#!/usr/bin/env python3
"""
Seed script to populate initial content modules.
Run: python seed.py
"""

from app.core.database import SessionLocal, init_db
from app.models.content import ContentModule, TierLevel

SEED_CONTENT = [
    {
        "title": "Welcome to ShipOS",
        "slug": "welcome",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# Welcome to ShipOS

Your systematic approach to shipping AI-powered projects.

## What is ShipOS?

A battle-tested framework for building, deploying, and scaling AI agents. No more tutorials that don't ship — this is execution-focused methodology.

## The Three Pillars

1. **Vision** — Clear outcome before action
2. **Process** — Repeatable systems over heroics  
3. **Verification** — Prove it works before calling it done

## Your Membership Tiers

- **Blueprint** — Core education, templates, community
- **Builder** — Implementation tools, n8n workflows, Docker templates
- **Architect** — 1:1 calls, architecture reviews, priority support

Let's build something.
""",
    },
    {
        "title": "ShipOS Framework Overview",
        "slug": "shipos-framework",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# ShipOS Framework

The complete system for shipping AI projects consistently.

## The 5-Phase Cycle

### 1. Discovery
- Stakeholder alignment
- Problem definition
- Success metrics

### 2. Foundation
- Architecture decisions
- Tool selection
- Environment setup

### 3. Pilot
- MVP scoped to 2-week sprint
- Core functionality first
- Daily verification

### 4. Learn
- Usage analytics
- User feedback
- Performance metrics

### 5. Scale
- Production hardening
- Monitoring & alerting
- Documentation

## Key Principle

Ship a working thing today. Perfect it tomorrow.
""",
    },
    {
        "title": "Building Your First AI Agent",
        "slug": "first-ai-agent",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# Building Your First AI Agent

From zero to functioning agent in 30 minutes.

## Prerequisites

- Python 3.10+
- OpenAI API key
- A problem that needs solving

## The Minimal Agent Pattern

```python
from openai import OpenAI

client = OpenAI()

def agent_loop(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Test it
result = agent_loop("Summarize this email thread")
print(result)
```

## Next Steps

1. Add memory (see Agent Memory Systems module)
2. Add tools (see Tool Use patterns)
3. Deploy to production (see Deployment module)

## Exercise

Build an agent that takes a URL and returns a 3-bullet summary.
""",
    },
    {
        "title": "Crypto Trading System Case Study",
        "slug": "crypto-trading-system",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# Crypto Trading System

Real-world implementation using ShipOS.

## The Problem

Manual position tracking across exchanges. Missed exits. Emotional decisions.

## The Solution

Automated monitoring with human-in-the-loop execution.

## Architecture

```
Price Feeds → Analysis Engine → Alert System → Dashboard
                  ↓
            Position Tracker
```

## Key Metrics (90 days)

- 47 trades executed
- +23% portfolio growth
- 0 missed exit alerts
- Average 3.2 positions active

## Lessons Learned

1. Automate monitoring, not decision-making
2. Telegram alerts beat email
3. Position sizing matters more than entry timing
""",
    },
    {
        "title": "n8n Automation Recipes",
        "slug": "n8n-automation-recipes",
        "tier_required": TierLevel.BUILDER,
        "content_markdown": """# n8n Automation Recipes

Copy-paste workflows that work.

## Recipe 1: Email to Notion CRM

Trigger: Gmail webhook
Action: Parse email → Create Notion page

## Recipe 2: RSS to Social Queue

Trigger: RSS feed poll
Action: Summarize with AI → Draft post → Add to queue

## Recipe 3: Daily Standup Bot

Trigger: Cron (09:00 weekdays)
Action: Fetch GitHub commits → Generate summary → Post to Slack

## Recipe 4: Lead Scoring

Trigger: Typeform submission
Action: Evaluate answers → Score lead → Route to sales or nurture

## Recipe 5: Expense Receipt OCR

Trigger: Email with attachment
Action: OCR → Extract data → Update ledger
""",
    },
    {
        "title": "Deploying Agents to Production",
        "slug": "deploying-agents-production",
        "tier_required": TierLevel.BUILDER,
        "content_markdown": """# Deploying to Production

From local script to running 24/7.

## Docker Pattern

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "agent.py"]
```

## Coolify Deployment

1. Connect GitHub repo
2. Set environment variables
3. Deploy

## Health Checks

```python
@app.get("/health")
def health():
    return {"status": "ok"}
```

## Monitoring Checklist

- [ ] Container restarts on crash
- [ ] Log aggregation
- [ ] Error alerting
- [ ] Resource limits
- [ ] Secret management
""",
    },
    {
        "title": "Agent Memory Systems",
        "slug": "agent-memory-systems",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# Agent Memory Systems

Three patterns for persistent context.

## Pattern 1: Buffer Memory

In-memory conversation history. Simple, fast, session-scoped.

```python
class BufferMemory:
    def __init__(self, max_messages=10):
        self.messages = []
        self.max_messages = max_messages
    
    def add(self, message):
        self.messages.append(message)
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
```

## Pattern 2: Semantic Memory

Vector store for long-term recall. Query by similarity.

Tools: ChromaDB, Pinecone, Weaviate

## Pattern 3: Structured Memory

Database-backed facts with schemas. Precise queries.

```python
# SQLite with typed fields
CREATE TABLE memories (
    id INTEGER PRIMARY KEY,
    key TEXT UNIQUE,
    value TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## When to Use Which

- Buffer: Conversational agents
- Semantic: Knowledge bases
- Structured: Action tracking
""",
    },
    {
        "title": "Prompt Engineering for Results",
        "slug": "prompt-engineering-results",
        "tier_required": TierLevel.BLUEPRINT,
        "content_markdown": """# Prompt Engineering

Seven practical patterns that work.

## Pattern 1: Chain of Thought

"Think step by step before answering."

## Pattern 2: Few-Shot Examples

```
Q: "Schedule a meeting"
A: {"action": "calendar.create", "params": {...}}

Q: "Send an email"
A: {"action": "email.send", "params": {...}}

Q: [new query]
A:
```

## Pattern 3: Structured Output

"Respond in JSON with fields: summary, action_items, due_dates"

## Pattern 4: System Prompts

Define persona, constraints, and format in the system message.

## Anti-Patterns to Avoid

- Vague instructions
- No output format spec
- Assuming context
- Too many constraints

## Template

```
You are a [persona].

Task: [clear description]

Output format: [spec]

Example: [concrete example]
```
""",
    },
    {
        "title": "Agent Readiness Assessment Guide",
        "slug": "agent-readiness-assessment",
        "tier_required": TierLevel.ARCHITECT,
        "content_markdown": """# Agent Readiness Assessment

A 5-dimension framework for qualifying clients.

## The Five Dimensions

### 1. Data Availability
- Volume: >1000 relevant records?
- Quality: Structured or cleanable?
- Access: API or export available?

### 2. Process Clarity
- Documented workflows exist?
- Decision points are clear?
- Stakeholders aligned?

### 3. Technical Readiness
- Existing infrastructure?
- Dev team bandwidth?
- Security/compliance needs?

### 4. Change Capacity
- Leadership buy-in?
- Training resources?
- Timeline flexibility?

### 5. Use Case Clarity
- Specific problem defined?
- Success metrics agreed?
- ROI calculable?

## Scoring

5-7 = Proceed cautiously\n8-12 = Strong candidate\n13-15 = Ideal project
""",
    },
    {
        "title": "Implementation Roadmap Template",
        "slug": "implementation-roadmap",
        "tier_required": TierLevel.ARCHITECT,
        "content_markdown": """# 12-Week Implementation Roadmap

Phased deployment with gates.

## Phase 1: Discovery (Weeks 1-2)
- Stakeholder interviews
- Current state documentation
- Success criteria definition
- **Gate:** Approved project charter

## Phase 2: Foundation (Weeks 3-4)
- Architecture decisions
- Tool provisioning
- Security review
- **Gate:** Architecture sign-off

## Phase 3: Pilot (Weeks 5-8)
- Core workflow implementation
- Integration testing
- User acceptance testing
- **Gate:** Working prototype demo

## Phase 4: Learn (Weeks 9-10)
- Usage analytics review
- Feedback synthesis
- Performance tuning
- **Gate:** Launch readiness review

## Phase 5: Scale (Weeks 11-12)
- Production deployment
- Documentation completion
- Training delivery
- **Gate:** Go-live approval
""",
    },
]


def seed_content():
    init_db()
    db = SessionLocal()

    try:
        existing = db.query(ContentModule).count()
        if existing > 0:
            print(f"Database already has {existing} content modules. Skipping seed.")
            return

        for module_data in SEED_CONTENT:
            module = ContentModule(**module_data)
            db.add(module)

        db.commit()
        print(f"Successfully seeded {len(SEED_CONTENT)} content modules!")

    finally:
        db.close()


if __name__ == "__main__":
    seed_content()
