# AI Agent Design Cheatsheet

## Agent Architecture Patterns

### 1. Chatbot Agent
**Use when:** Conversational interface, Q&A, assistance
**Core loop:** Receive → Understand → Respond
**Memory:** Conversation buffer (last N messages)
**Tools:** Usually none or simple lookups

### 2. Task Agent
**Use when:** Specific repeatable task (summarize, extract, format)
**Core loop:** Receive input → Process → Return output
**Memory:** None or input-cache only
**Tools:** API calls, database queries

### 3. Workflow Agent
**Use when:** Multi-step processes with decisions
**Core loop:** Start → Step → Decision → Branch → End
**Memory:** Full context through workflow
**Tools:** Multiple integrations

### 4. Autonomous Agent
**Use when:** Open-ended exploration, research
**Core loop:** Goal → Plan → Execute → Observe → Adapt
**Memory:** Long-term vector memory + working memory
**Tools:** Search, code execution, file system

---

## Tool Selection Guide

| Tool Type | Use For | Examples |
|-----------|---------|----------|
| **Search** | Knowledge retrieval | Brave, Tavily, SerpAPI |
| **Code** | Calculations, execution | Python REPL, E2B |
| **DB** | Structured data queries | SQL, MongoDB |
| **API** | External integrations | REST, GraphQL |
| **Files** | Document processing | PDF, image, CSV |

---

## Memory Patterns

### Short-term (Buffer)
- Current conversation only
- Fast, no persistence
- Use: Chat contexts

### Medium-term (Sessions)
- Current user session
- Survives multiple conversations
- Use: Shopping carts, multi-turn tasks

### Long-term (Semantic)
- User preferences, history
- Vector search retrieval
- Use: Personalization, learning

### Structured
- Specific fields, known schema
- Database storage
- Use: Profiles, configurations

---

## Prompt Engineering Quick Wins

| Goal | Technique |
|------|-----------|
| Structured output | "Respond in JSON with keys: x, y, z" |
| Reasoning | "Think step by step" |
| Few-shot | Provide 2-3 examples before task |
| Constraints | "In under 100 words" or "No jargon" |
| Role | "You are an expert in X" |

---

## Red Flags (When Agents Fail)

- ❌ Vague goals → No clear metric of success
- ❌ Memory overload → Context exceeds token limit
- ❌ Too many tools → Confusion on which to use
- ❌ No error handling → One failure kills everything
- ❌ Missing verify step → Ships broken code

---

## Quick Test Checklist

Before shipping any agent:
- [ ] Handles edge case inputs gracefully
- [ ] Has retry logic for tool failures
- [ ] Logs key events for debugging
- [ ] Timeout on long operations
- [ ] Validation on agent outputs
