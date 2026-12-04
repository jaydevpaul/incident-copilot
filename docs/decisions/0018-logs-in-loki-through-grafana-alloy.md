---
status: accepted
date: 2026-11-16
---

# 0018. Logs go to Loki through Grafana Alloy, with the same JSON fields in every service

> The log fields were later made exact in [ADR-0025](0025-json-log-format-v1.md). The choice of Loki
> and Alloy in this ADR still holds.

## Context and Problem Statement

The copilot reads logs to find the root cause, so every service must send its logs to one place
that it can search. Python and Java services must write logs the same way.

## Considered Options

- Loki, with Grafana Alloy as the collector
- Elasticsearch or OpenSearch
- Plain files or a Postgres table
- Loki with Promtail as the collector

## Decision Outcome

Chosen option: "Loki through Grafana Alloy; every service writes JSON logs with the same fields
(time, service, level, message, order ID)", because Loki is light, fits Prometheus and Grafana, and is
good at counting errors by label, which is what the log search tool needs. Promtail is end of life.

### Consequences

- Good, because shared fields keep Python and Java logs the same for the copilot.
- Bad, because Loki is slow if a label has many different values, so only a few fields can be labels.

### Confirmation

Not recorded when the decision was made. ADR-0025 adds a contract test for the fields.
