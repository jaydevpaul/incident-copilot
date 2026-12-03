---
status: accepted
date: 2026-11-10
---

# 0015. Version 1 eval is scored by plain code against the ground truth

## Context and Problem Statement

Every copilot run must get a score. An LLM judge is easy to set up, but it costs money and can give a
different score for the same run.

## Considered Options

- Plain code, with the cause picked from a wide fixed list
- An LLM judge for everything
- A cause list that only contains the injected failures

## Decision Outcome

Chosen option: "Plain code scores answer, evidence, process, time and cost against the ground
truth; the report picks a cause from a wide fixed list (about 15 causes plus 'other' and 'no
fault'); an LLM judge comes in phase 3 only for fix quality", because it is free, exact and gives
the same score every time, the evidence check catches invented proof, and a wide list avoids giving
away the answer.

### Consequences

- Good, because scores can be compared between runs and models.
- Bad, because fix quality is not scored until phase 3.

### Confirmation

Not recorded when the decision was made.
