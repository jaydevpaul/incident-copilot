---
status: accepted
date: 2026-12-03
---

# 0028. Log examples: one log line per file, each invalid file breaks exactly one rule

## Context and Problem Statement

The log schema ([ADR-0025](0025-json-log-format-v1.md)) needs fixed test data: lines that must pass
and lines that must fail. If an invalid example breaks several rules, we cannot tell which rule
caught it, and a rule that stops working may go unnoticed.

## Considered Options

- One compact line per file, exactly as a service writes it; each invalid file is the minimal valid
  line with one change; the file name says which rule it breaks
- Pretty-printed examples over many lines
- Invalid files that break several rules at once
- A separate list file that maps each invalid file to its rule

## Decision Outcome

Chosen option: "One compact line per file; each invalid file is valid/minimal.json with exactly one
rule broken; the file name names the rule", because the examples then look exactly like real log
lines, the contract test can read example files and the logging library's output the same way, and
when an invalid file fails we know which rule caught it.

Files are in [contracts/logging/examples/](../../contracts/logging/examples/): 3 valid (minimal,
full, error-with-stack) and 11 invalid (for example missing-event, level-uppercase, null-value).

### Consequences

- Good, because if a schema rule is loosened by mistake, its invalid example starts passing.
- Bad, because long single lines are harder for people to read.

### Confirmation

Checked on 2026-12-03 with check-jsonschema: every valid file prints "ok -- validation done", and
every invalid file fails with exactly one error. Later, a pytest contract test runs the same check in
CI.
