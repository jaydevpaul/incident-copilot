---
status: accepted
date: 2026-11-16
---

# 0016. Python (FastAPI) for most parts, Java (Spring Boot) for the Orders service

## Context and Problem Statement

We had to choose the programming languages for the broker services, the copilot and the tools around
them. In 16 job posts checked in Nov 2026, Python appeared in 15. Java was the only second language
that any post required, and AI startups asked for Python.

## Considered Options

- Python only
- Python for everything except the Orders service, which is written in Java
- Java for all 3 broker services
- Go for the broker services

## Decision Outcome

Chosen option: "Python for everything except Orders, which is written in Java (Spring Boot)",
because Java for one service shows the skill without risking the dates.

### Consequences

- Good, because the AI parts use the language most AI jobs ask for.
- Good, because the project still shows a second, widely required language.
- Bad, because there are two build systems, and shared formats (such as the log format) must be
  written as language-neutral files, not only as Python code.
- Fallback: Orders starts in Python if the first milestone is behind at the two-week review.

### Confirmation

Not recorded when the decision was made. The two-week milestone review decides whether the fallback
is used.
