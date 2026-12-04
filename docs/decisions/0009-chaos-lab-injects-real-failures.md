---
status: accepted
date: 2026-11-02
---

# 0009. The chaos lab injects real failures, never fake signals

## Context and Problem Statement

To score the copilot, every failure needs a known correct answer. Faking the alerts or logs would be
easier, but the fake signal would contain the answer.

## Considered Options

- Inject real failures into the running system
- Fake alerts or fake logs

## Decision Outcome

Chosen option: "Inject real failures", because fake alerts would contain the answer and make scores
meaningless, and real failures create the misleading side effects that make diagnosis hard.

Version 1 has 5 failure types, renamed for the broker on 2026-11-10: replica lag, order updates
stop, cache stampede, slow exchange, rate limit misconfigured.

### Consequences

- Good, because the copilot sees what a real on-call engineer would see.
- Bad, because each failure type must really be built into the system, which takes time.

### Confirmation

Not recorded when the decision was made. Related rule: the chaos lab never writes the answer into
logs ([ADR-0025](0025-json-log-format-v1.md)).
