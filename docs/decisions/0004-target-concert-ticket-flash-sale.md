---
status: superseded by ADR-0011
date: 2026-11-02
---

# 0004. Target system is a concert ticket flash sale

> Superseded on 2026-11-10 by [ADR-0011](0011-target-stock-broker-at-market-open.md): the target
> is now a stock broker at market open.

## Context and Problem Statement

The copilot needs a target system with real, fast failures and misleading symptoms, cheap enough to
build that most time goes to the copilot.

## Considered Options

- Concert ticket flash sale (Seats, Booking, Payment)
- Generic demo shop
- Food delivery dispatch
- UPI-style payment switch

## Decision Outcome

Chosen option: "Concert ticket flash sale", because it uses all our concepts naturally, has many
fast failures with misleading symptoms, has the lowest build cost, and is a well-known interview
question.

### Consequences

- Good, because more time goes to the copilot.
- Bad, because it was replaced 8 days later (see ADR-0011).

### Confirmation

Not recorded when the decision was made.
