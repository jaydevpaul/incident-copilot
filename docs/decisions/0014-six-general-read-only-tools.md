---
status: accepted
date: 2026-11-10
---

# 0014. Version 1 agent uses 6 general read-only tools with capped output

## Context and Problem Statement

The agent needs tools to look at the system. Tools that are too specific give away the answer; raw
access costs many tokens and is risky.

## Considered Options

- 6 general read-only tools with capped output
- Raw queries written by the agent
- One tool per failure type

## Decision Outcome

Chosen option: "6 general read-only tools (service health, metrics, log search, database status,
queue status, recent changes) with capped output, a budget per investigation, and short notes
instead of raw data", because general tools give signals, not answers, so the eval measures real
diagnosis and still works for new failure types, and capped output keeps cost and context small.

### Consequences

- Good, because the eval stays honest and the cost per incident stays low.
- Bad, because the agent must combine several signals itself.

### Confirmation

Not recorded when the decision was made.
