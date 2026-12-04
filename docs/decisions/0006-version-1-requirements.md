---
status: accepted
date: 2026-11-02
---

# 0006. Version 1 requirements: 70% correct root cause, under 2 minutes, under ₹10 per incident

## Context and Problem Statement

Version 1 needs clear targets that say when it is done and that an interviewer can check.

## Considered Options

- Measurable targets with a JSON report plus terminal output
- Slack or web page output in version 1

## Decision Outcome

Chosen option: "At least 70% correct root cause on 20 runs, under 2 minutes and under ₹10 per
incident, read-only copilot, JSON report plus terminal output", because the targets are clear and
measurable, and small enough for version 1.

### Consequences

- Good, because "done" is a number, not an opinion.
- Bad, because there is no chat or web output until a later phase.

### Confirmation

The eval script scores 20 runs ([ADR-0015](0015-eval-scored-by-plain-code.md)) and reports the
correct-root-cause rate, time and cost per incident. Not measured yet.
