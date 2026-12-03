---
status: accepted
date: 2026-11-02
---

# 0003. Version 1 only suggests a fix; it never runs one

## Context and Problem Statement

A copilot that changes a live system can make an incident worse. Running fixes safely needs risk
levels and human approval.

## Considered Options

- Only suggest a fix in version 1
- Run low-risk fixes automatically in version 1

## Decision Outcome

Chosen option: "Only suggest a fix in version 1", because it keeps version 1 small and safe; running
fixes needs risk levels and human approval, which come in a later phase.

### Consequences

- Good, because the copilot cannot damage the system in version 1.
- Bad, because a human still has to apply every fix.
- Phase numbers here are as of 2 Nov. Human approval was then phase 4; after
  [ADR-0023](0023-phases-4-and-5-swap.md) it is phase 5.

### Confirmation

Not recorded when the decision was made.
