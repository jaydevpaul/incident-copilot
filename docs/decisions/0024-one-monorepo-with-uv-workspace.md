---
status: accepted
date: 2026-11-17
---

# 0024. One public monorepo with one uv workspace for all Python parts

## Context and Problem Statement

We had to decide how to lay out the code: Python services, the copilot, the chaos lab, the eval, and
one Java service. The copilot must never see the correct answers that the chaos lab and eval keep.

## Considered Options

- One repo per service
- One Python package for everything
- One monorepo, one uv workspace, one package per Python part
- Poetry instead of uv
- ty (still before 1.0) or Pyrefly instead of mypy

## Decision Outcome

Chosen option: "One public monorepo. All Python parts are members of one uv workspace, each its own
package and Docker image; the Java Orders service sits beside it with its own build. Folders:
services, copilot, chaos, eval, infra, contracts, libs, docs. Tools: Python 3.13, Ruff, mypy in
strict mode, pytest", because it is one clone and one command for an interviewer and one lock file,
and separate packages keep images small and make the copilot-to-correct-answer boundary checkable in code.

### Consequences

- Good, because the boundary between copilot and ground truth is enforced by a test.
- Good, because mypy is stable and well known; speed does not matter at this size.
- Good, because shared formats such as the JSON log schema live in contracts/, so Java can use them too.
- Bad, because workspace members are listed by hand in the root pyproject.toml.

### Confirmation

[tests/test_import_boundaries.py](../../tests/test_import_boundaries.py) fails CI if copilot code
imports chaos or eval code. It was proven to fail with a planted file.
