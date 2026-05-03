# Agent System Architecture Diagrams

## Diagram 1: Single-Agent Setup

```
┌─────────────────────────────────────────┐
│           User Interface               │
│    (Chat, API, Slack, Email, etc.)     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│         Agent Controller               │
│   • Parse input                        │
│   • Route to appropriate handler       │
│   • Manage conversation flow           │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│         Agent Core                     │
│   • LLM (Claude/GPT)                   │
│   • Prompt engineering                 │
│   • Output validation                  │
└──────────────┬──────────────────────────┘
               │
        ┌──────┴──────┐
        ▼             ▼
┌──────────────┐ ┌──────────────┐
│    Tools     │ │    Memory    │
│  • Search    │ │  • Buffer    │
│  • Code      │ │  • Vector    │
│  • APIs      │ │  • Database  │
└──────────────┘ └──────────────┘
```

**When to use:** Simple tasks, chatbots, single-purpose agents

---

## Diagram 2: Multi-Agent Orchestration

```
                       ┌─────────────┐
                       │   User      │
                       └──────┬──────┘
                              │
                              ▼
┌────────────────────────────────────────────────────────────┐
│                  Orchestrator Agent                       │
│         (Routes requests, manages workflow)              │
└─────────────┬──────────────┬──────────────┬───────────────┘
              │              │              │
              ▼              ▼              ▼
      ┌───────────┐  ┌───────────┐  ┌───────────┐
      │ Research  │  │ Analysis  │  │  Writer   │
      │   Agent   │  │   Agent   │  │   Agent   │
      │           │  │           │  │           │
      │• Search   │  │• Extract  │  │• Generate │
      │• Fetch    │  │• Summarize│  │• Format   │
      │• Parse    │  │• Compare  │  │• Edit     │
      └─────┬─────┘  └─────┬─────┘  └─────┬─────┘
            │              │              │
            └──────────────┼──────────────┘
                           │
                           ▼
                  ┌────────────────┐
                  │  Synthesizer    │
                  │  (Combine       │
                  │   outputs)      │
                  └────────┬───────┘
                           │
                           ▼
                    ┌────────────┐
                    │   User     │
                    └────────────┘
```

**When to use:** Complex workflows, parallel processing, specialized expertise

---

## Diagram 3: Event-Driven Agent System

```
┌────────────┐     ┌────────────┐     ┌────────────┐
│  Triggers  │     │   Queue    │     │  Workers   │
│            │────▶│            │────▶│  (Agents)  │
│• Webhooks  │     │  (Redis/   │     │            │
│• Schedules │     │  RabbitMQ) │     │• Process   │
│• API calls │     │            │     │• Transform │
│• File drop │     │            │     │• Route     │
└────────────┘     └────────────┘     └─────┬──────┘
                                            │
                              ┌─────────────┼─────────────┐
                              ▼             ▼             ▼
                       ┌──────────┐  ┌──────────┐  ┌──────────┐
                       │ Database │  │  APIs    │  │  Files   │
                       │          │  │          │  │          │
                       └──────────┘  └──────────┘  └──────────┘
```

**When to use:** High volume, async processing, reliability requirements

---

## Tier Selection Guide

| Complexity | Users/Day | Latency Required | Architecture |
|------------|-----------|------------------|--------------|
| Low        | <100      | <5 seconds       | Single-agent |
| Medium     | 100-1000  | <30 seconds      | Multi-agent  |
| High       | >1000     | Async OK          | Event-driven |
