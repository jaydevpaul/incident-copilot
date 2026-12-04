---
status: accepted
date: 2026-11-10
---

# 0012. The broker gets an AI support assistant in phase 3

## Context and Problem Statement

Real companies now run AI features next to classic services, and those AI features fail in their own
ways. The copilot should be able to diagnose both kinds.

## Considered Options

- Add an AI support assistant in phase 3, with AI failures the copilot must diagnose
- Replace the whole target with an agentic AI system
- Classic services only

## Decision Outcome

Chosen option: "An AI support assistant in phase 3; version 1 is unchanged", because it shows both
classic and AI-system failures and keeps the backend half of the story and exact scoring.

### Consequences

- Good, because the project covers AI failures without changing version 1.
- Bad, because phase 3 has more work.

### Confirmation

Not recorded when the decision was made.
