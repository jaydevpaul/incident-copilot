---
status: accepted
date: 2026-11-10
---

# 0013. Funds are blocked with one conditional update on the Postgres primary

## Context and Problem Statement

When two orders from the same account arrive at the same instant, both may see enough money and both
may pass. This is a "lost update": the same money is spent twice.

## Considered Options

- One conditional update on the Postgres primary
- Balances in Redis first, then Postgres
- One Kafka queue per trader

## Decision Outcome

Chosen option: "One conditional update on the Postgres primary: subtract the order value from free
funds only if free funds are enough", because the check and the change happen in one step, so two
orders cannot spend the same money, and money logic must be correct before it is fast.

### Consequences

- Good, because correctness comes from the database, not from timing.
- Bad, because every order writes to the primary. One Kafka queue per trader is kept as the answer
  for very large scale.

### Confirmation

Planned test: 500 orders at once from an account with money for one. Exactly 1 passes and free
funds never go below zero. Not run yet.
