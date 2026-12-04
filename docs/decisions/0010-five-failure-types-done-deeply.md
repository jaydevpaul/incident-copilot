---
status: accepted
date: 2026-11-02
---

# 0010. Version 1 keeps 5 failure types, run with variations and healthy runs

## Context and Problem Statement

More failure types look impressive, but each one costs about 4 to 8 hours to build.

## Considered Options

- 5 failure types, each run with variations, misleading clues and healthy runs
- Add more failure types before version 1

## Decision Outcome

Chosen option: "5 failure types with variations (mild or heavy, early or late), misleading clues
and healthy runs; about 5 new types and two-fault runs come in phase 3", because a few failures
done deeply beat a long shallow list, and healthy runs stop an agent that always blames something
from scoring well.

### Consequences

- Good, because the eval tests real diagnosis, not guessing.
- Bad, because version 1 covers fewer kinds of failure.

### Confirmation

Not recorded when the decision was made.
