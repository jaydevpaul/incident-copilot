---
status: accepted
date: 2026-12-03
---

# 0027. Decisions are recorded as ADR files in docs/decisions/, in the same PR as the code

## Context and Problem Statement

Until now the decisions lived as rows of one table in the private design doc. Details were hard to
find (for example, which fields a log line has), and nobody reading the repo could see why things
are built the way they are.

## Considered Options

- Keep the decision log only in the private design doc
- One public table in the repo (docs/decision-log.md)
- One file per decision (ADR, Architecture Decision Record) using the MADR template
- A community Claude Code skill for writing ADRs
- Our own small skill for writing ADRs
- Put the interview Q&A in the public repo

## Decision Outcome

Chosen option: "One ADR file per decision in docs/decisions/, based on the MADR 4.0.0 minimal
template plus status, date and Confirmation, written with our own skill (.claude/skills/adr/), in the
same branch and PR as the code it explains. The interview Q&A stays private in a gitignored file",
because each decision then has a fixed number, a fixed set of sections and its own page that search
finds, and it is reviewed in the same PR as the code, so they cannot drift apart.

### Consequences

- Good, because a decision is found by number, title or text search.
- Good, because a changed decision gets a new ADR and the old one is marked superseded, so history stays.
- Bad, because there are many small files instead of one table; the index in
  [README.md](README.md) fixes that.
- Community skills were rejected because some write ADRs on their own, which skips the rule that
  Jaydev decides first.

### Confirmation

tests/test_docs.py checks that every ADR has a status and date, that numbers have no gaps or
repeats, and that the index lists every ADR.
