---
status: accepted
date: 2026-11-02
---

# 0007. CI on GitHub Actions from week 1

> The exact setup is in [ADR-0026](0026-ci-on-github-actions.md).

## Context and Problem Statement

Breakage found late costs more to fix. We had to decide when to add CI and how much.

## Considered Options

- CI from week 1: lint, type checks, unit tests; more checks as the code grows
- Add CI later
- Full CI/CD with cloud deployment now

## Decision Outcome

Chosen option: "CI on GitHub Actions from week 1: lint, type checks, unit tests; integration tests
once the target system works; an eval subset on pull requests in phase 3. No CD until hosting is
decided", because it catches breakage early for about an hour of setup, and standard runners are
free for public repos.

### Consequences

- Good, because every change is checked from the start.
- Bad, because there is no automatic deployment yet.

### Confirmation

See [ADR-0026](0026-ci-on-github-actions.md): a practice PR with a cheating copilot import went red and
could not be merged.
