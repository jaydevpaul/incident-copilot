---
status: accepted
date: 2026-11-16
---

# 0021. The MCP tool server runs in a locked-down Docker container with least privilege

## Context and Problem Statement

The agent investigates through tools on an MCP server. We had to decide how strongly to isolate that
server from the rest of the system.

## Considered Options

- A locked-down Docker container
- gVisor
- Firecracker microVMs

## Decision Outcome

Chosen option: "A locked-down Docker container with least privilege (read-only access to Prometheus,
Loki, the replica and Kafka lag only)", because the agent only calls fixed tools and never runs its
own code, so the risk is too much access, not escaping the container.

### Consequences

- Good, because it is simple to run with docker compose.
- Bad, because Docker is weaker isolation than gVisor or a microVM.
- Stronger isolation is added when an agent runs its own commands.

### Confirmation

Not recorded when the decision was made.
