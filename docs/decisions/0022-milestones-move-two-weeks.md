---
status: accepted
date: 2026-11-16
---

# 0022. Every milestone moves two weeks; this is the last date move

> Supersedes the timeline in [ADR-0005](0005-fixed-timeline.md) (already moved one week by
> [ADR-0011](0011-target-stock-broker-at-market-open.md)).

## Context and Problem Statement

Onboarding took two weeks before any code was written. The first milestone needed about 60 hours,
but only 42 were left.

## Considered Options

- Keep the dates and start Orders in Python
- Keep the dates and the full scope
- Move every milestone two weeks

## Decision Outcome

Chosen option: "Move every milestone two weeks: target system by 20 Dec 2026, version 1 by
17 Jan 2027, interview-ready by 28 Feb 2027, multi-agent version by 11 Apr 2027, learning loop by
16 May 2027", because it keeps Java in the project, and the design and Q&A docs are already
interview preparation.

### Consequences

- Good, because the Java Orders service stays (see [ADR-0016](0016-python-for-most-services-java-for-orders.md)).
- Bad, because there is no room left: later slips are handled by cutting scope, not by moving dates.

### Confirmation

Not recorded when the decision was made.
