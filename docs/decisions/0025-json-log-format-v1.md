---
status: accepted
date: 2026-11-21
---

# 0025. JSON log format v1, written as a schema file

> Field list and rules: [contracts/logging/README.md](../../contracts/logging/README.md).
> Schema file: [contracts/logging/log-event.v1.schema.json](../../contracts/logging/log-event.v1.schema.json).

## Context and Problem Statement

[ADR-0018](0018-logs-in-loki-through-grafana-alloy.md) said every service writes JSON logs with the
same 5 fields, but did not say exactly how. The copilot needs logs it can count and search reliably,
Python and Java must write the same thing, and Loki size and token cost must stay small.

## Considered Options

- Only the 5 fields from 16 Nov
- A full standard now (OpenTelemetry or Elastic Common Schema)
- Our own small format, written as a JSON Schema file
- A version field in every line
- Level names WARNING and CRITICAL

## Decision Outcome

Chosen option: "Our own small format as a schema file", because the copilot can count by the fixed
event name and error.kind instead of guessing from message text; stack traces stay inside one line;
the message limit keeps Loki size and token cost small.

The format:
- Required in every line: time (UTC, ISO 8601 with milliseconds), level (debug, info, warn, error),
  service, event (fixed dotted name such as order.rejected), message (max 2,000 characters).
- Optional: order_id, trace_id (32 hex characters, filled when tracing comes later), error (kind,
  type, message, stack), ctx (flat object of extra values).
- One JSON object per line to stdout. No unknown top-level fields and no nulls.
- Only service and level become Loki labels (order_id as a label would make Loki slow).
- The chaos lab never writes the answer into logs. No secrets.
- The version is in the file name, not in each line.

### Consequences

- Good, because one schema file is used by both Python and Java.
- Bad, because we must keep our own format in sync with any standard we adopt later.

### Confirmation

A contract test checks every line the logging library writes against the schema file. The Java
service checks the same file later.
