---
status: accepted
date: 2026-11-02
---

# 0001. Incident Copilot is the main portfolio project

## Context and Problem Statement

We needed one main project that shows AI, backend and system design skills in interviews, with
results that can be measured.

## Considered Options

- Incident Copilot: an AI on-call engineer for a system that we break on purpose
- A coding agent platform
- A standalone LLM gateway
- An eval platform
- A research agent

## Decision Outcome

Chosen option: "Incident Copilot", because it joins AI, backend and system design in one story,
known injected failures give exact evals, and it is less common than coding agents or RAG chatbots.

### Consequences

- Good, because every agent run can be scored against a known correct answer.
- Bad, because we must also build the target system that the copilot investigates.

### Confirmation

Not recorded when the decision was made.
