---
status: accepted
date: 2026-11-10
---

# 0011. Target system is a stock broker at market open

> Supersedes [ADR-0004](0004-target-concert-ticket-flash-sale.md). The dates in this ADR were later
> replaced by [ADR-0022](0022-milestones-move-two-weeks.md).

## Context and Problem Statement

The concert ticket flash sale ([ADR-0004](0004-target-concert-ticket-flash-sale.md)) worked, but a
more interesting, well-known real-world problem was possible. This is the final change of target.

## Considered Options

- Stock broker at market open (Market data, Orders, Exchange gateway, with a fake exchange)
- Keep concert tickets
- Tatkal train booking
- UPI-style payment switch

## Decision Outcome

Chosen option: "Stock broker at market open", because it is more exciting to build and a well-known
real-world problem, and all 5 failures and earlier design decisions carry over.

### Consequences

- Good, because the failures and decisions made so far still apply.
- Bad, because it costs about 1 extra week, so every milestone moved one week: version 1 by
  3 Jan 2027, interview-ready by 14 Feb 2027.

### Confirmation

Not recorded when the decision was made.
