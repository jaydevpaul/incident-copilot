---
status: accepted
date: 2026-11-21
---

# 0026. CI on GitHub Actions, and main accepts only PRs with green checks

> Sets up the CI agreed in [ADR-0007](0007-ci-from-week-1.md).

## Context and Problem Statement

Every change must be checked on a clean machine, and a broken change must not be able to reach main.

## Considered Options

- Version labels like @v7 for actions
- actions/setup-python plus pip
- Direct pushes to main
- Adding more checks before there is code for them
- GitHub Actions with pinned commit IDs, uv, and a ruleset on main

## Decision Outcome

Chosen option: "On every push to main and every PR, run uv sync --locked, Ruff lint, Ruff format
check, mypy and pytest. Actions pinned to exact commit IDs, read-only token, 10-minute timeout. A
ruleset on main requires a PR and a green python-checks run before merging, with no bypass. Python
3.13 is installed by uv from .python-version", because a red check blocks the merge instead of only
warning, and pinned commit IDs cannot be moved by an attacker the way version labels can.

### Consequences

- Good, because --locked fails if uv.lock is out of date.
- Bad, because pinned actions must be updated by hand.

### Confirmation

A practice PR with a cheating copilot import went red and could not be merged. Workflow:
[.github/workflows/ci.yml](../../.github/workflows/ci.yml).
