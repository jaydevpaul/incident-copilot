---
status: accepted
date: 2026-11-16
---

# 0020. Version 1 agent loop is our own code with the OpenAI SDK

## Context and Problem Statement

The copilot needs an agent loop: the code that calls the model, runs the tools it asks for, and
decides when to stop.

## Considered Options

- Our own loop with the OpenAI SDK
- LangGraph in version 1
- OpenAI Agents SDK

## Decision Outcome

Chosen option: "Our own loop with the OpenAI SDK", because it is small and gives full control, and
the parts interviewers ask about (when to stop, how not to loop forever) are in our own code.

### Consequences

- Good, because the hard parts are reusable if we move to a framework later.
- Bad, because we write and test retries and limits ourselves.
- The OpenAI Agents SDK was rejected because it ties the agent to one provider.
- LangGraph and Temporal are compared in a later phase (the original row said phase 4; see
  [ADR-0023](0023-phases-4-and-5-swap.md) for the phase change).

### Confirmation

Not recorded when the decision was made.
