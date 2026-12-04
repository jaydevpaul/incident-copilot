---
status: accepted
date: 2026-11-16
---

# 0017. Apache Kafka 4.x (single broker, KRaft mode) for prices and fills

## Context and Problem Statement

The broker system needs a message system to send prices and fills (finished trades) between services.

## Considered Options

- Apache Kafka 4.x
- Redpanda

## Decision Outcome

Chosen option: "Apache Kafka 4.x, one broker, KRaft mode", because it is the best known to
interviewers and job posts, and it is simpler to run since ZooKeeper was removed in Kafka 4.0.

### Consequences

- Good, because interviewers know it and can ask detailed questions about it.
- Bad, because it uses more laptop memory than Redpanda.
- Fallback: Redpanda can replace it without code changes if laptop memory runs out.

### Confirmation

Not recorded when the decision was made.
