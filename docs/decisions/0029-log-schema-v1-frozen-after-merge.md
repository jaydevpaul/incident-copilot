---
status: accepted
date: 2026-12-03
---

# 0029. The log schema v1 does not change after merge; any change makes a new v2 file

## Context and Problem Statement

Python and Java services both check their log lines against
[log-event.v1.schema.json](../../contracts/logging/log-event.v1.schema.json)
([ADR-0025](0025-json-log-format-v1.md)). Later we may need a new field or a stricter rule. We had to
decide how the schema file may change.

## Considered Options

- Freeze v1 after merge: any change goes into a new file log-event.v2.schema.json
- Allow adding optional fields to v1; only removing, renaming or tightening needs v2

## Decision Outcome

Chosen option: "Freeze v1 after merge", because a line that is valid in v1 today stays valid
forever, and the rule is simple: there is no case-by-case judgement about which change is safe.

### Consequences

- Good, because the rule is easy to explain and easy to check in review.
- Bad, because even one new optional field needs a new schema file and a new ADR.
- We would change this decision if we need many small changes in the first weeks, before anything
  depends on v1.

### Confirmation

Code review: a PR that edits log-event.v1.schema.json after merge is rejected. No automatic check
yet.
