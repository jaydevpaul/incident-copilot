---
status: accepted
date: 2026-11-02
---

# 0008. Version 1 handles LLM failures in our own code, not with Temporal

## Context and Problem Statement

LLM calls can time out, fail, be rate-limited or return bad answers. The copilot must survive this.

## Considered Options

- Our own code: timeout, retries, circuit breaker, fallback model, steps saved in Postgres
- Temporal from the start

## Decision Outcome

Chosen option: "Our own code: timeout, up to 3 retries with growing delays, circuit breaker,
fallback model, steps saved in Postgres; Temporal comes later", because Temporal alone does not
switch models or fix bad answers, its default retries are unlimited, and it adds a server and new
concepts before version 1.

### Consequences

- Good, because the failure handling is small, visible and testable.
- Bad, because we write and test the retry logic ourselves.
- Phase numbers here are as of 2 Nov. Temporal was then phase 4; after
  [ADR-0023](0023-phases-4-and-5-swap.md) durable workflows are phase 5.

### Confirmation

Not recorded when the decision was made. Planned: tests with the fake LLM server that make calls
time out and fail.
