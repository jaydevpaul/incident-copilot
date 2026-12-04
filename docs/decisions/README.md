# Decisions (ADRs)

Every important decision is an ADR (Architecture Decision Record): one short file that says what we
chose, what else we considered, why, and how we prove it works. Files are numbered in the order the
decisions were made and are never deleted. When a decision changes, we write a new ADR and mark the
old one `superseded by ADR-NNNN`.

To write a new one, copy [template.md](template.md) to the next free number. The format is based on
[MADR 4.0.0](https://github.com/adr/madr). See [ADR-0027](0027-decisions-recorded-as-adr-files.md)
for why we use ADRs.

## Index

| ADR | Title | Status | Date |
| --- | --- | --- | --- |
| [0001](0001-incident-copilot-as-main-portfolio-project.md) | Incident Copilot is the main portfolio project | accepted | 2026-11-02 |
| [0002](0002-small-first-version-before-features.md) | Build the small first version before adding features | accepted | 2026-11-02 |
| [0003](0003-version-1-suggests-fixes-never-runs-them.md) | Version 1 only suggests a fix; it never runs one | accepted | 2026-11-02 |
| [0004](0004-target-concert-ticket-flash-sale.md) | Target system is a concert ticket flash sale | superseded by ADR-0011 | 2026-11-02 |
| [0005](0005-fixed-timeline.md) | Fixed timeline: version 1 by 27 Dec 2026 | superseded by ADR-0022 | 2026-11-02 |
| [0006](0006-version-1-requirements.md) | Version 1 requirements: 70% correct, under 2 minutes, under ₹10 | accepted | 2026-11-02 |
| [0007](0007-ci-from-week-1.md) | CI on GitHub Actions from week 1 | accepted | 2026-11-02 |
| [0008](0008-llm-failures-handled-in-code.md) | LLM failures handled in our own code, not Temporal | accepted | 2026-11-02 |
| [0009](0009-chaos-lab-injects-real-failures.md) | The chaos lab injects real failures, never fake signals | accepted | 2026-11-02 |
| [0010](0010-five-failure-types-done-deeply.md) | 5 failure types with variations and healthy runs | accepted | 2026-11-02 |
| [0011](0011-target-stock-broker-at-market-open.md) | Target system is a stock broker at market open | accepted | 2026-11-10 |
| [0012](0012-ai-support-assistant-in-phase-3.md) | The broker gets an AI support assistant in phase 3 | accepted | 2026-11-10 |
| [0013](0013-funds-blocked-with-one-conditional-update.md) | Funds blocked with one conditional update on the primary | accepted | 2026-11-10 |
| [0014](0014-six-general-read-only-tools.md) | 6 general read-only tools with capped output | accepted | 2026-11-10 |
| [0015](0015-eval-scored-by-plain-code.md) | Eval scored by plain code against the ground truth | accepted | 2026-11-10 |
| [0016](0016-python-for-most-services-java-for-orders.md) | Python (FastAPI) for most parts, Java (Spring Boot) for Orders | accepted | 2026-11-16 |
| [0017](0017-kafka-4-single-broker-kraft.md) | Apache Kafka 4.x, single broker, KRaft mode | accepted | 2026-11-16 |
| [0018](0018-logs-in-loki-through-grafana-alloy.md) | Logs go to Loki through Grafana Alloy | accepted | 2026-11-16 |
| [0019](0019-openai-models-and-one-llm-gateway.md) | OpenAI models through one LLM gateway | accepted | 2026-11-16 |
| [0020](0020-own-agent-loop-with-openai-sdk.md) | Our own agent loop with the OpenAI SDK | accepted | 2026-11-16 |
| [0021](0021-mcp-tool-server-in-locked-down-docker.md) | MCP tool server in a locked-down Docker container | accepted | 2026-11-16 |
| [0022](0022-milestones-move-two-weeks.md) | Every milestone moves two weeks (last date move) | accepted | 2026-11-16 |
| [0023](0023-phases-4-and-5-swap.md) | Phases 4 and 5 swap: training before multi-agent | accepted | 2026-11-16 |
| [0024](0024-one-monorepo-with-uv-workspace.md) | One monorepo with one uv workspace | accepted | 2026-11-17 |
| [0025](0025-json-log-format-v1.md) | JSON log format v1, written as a schema file | accepted | 2026-11-21 |
| [0026](0026-ci-on-github-actions.md) | CI on GitHub Actions, PRs with green checks only | accepted | 2026-11-21 |
| [0027](0027-decisions-recorded-as-adr-files.md) | Decisions recorded as ADR files | accepted | 2026-12-03 |
| [0028](0028-log-examples-one-line-one-broken-rule.md) | Log examples: one line per file, one broken rule each | accepted | 2026-12-03 |
| [0029](0029-log-schema-v1-frozen-after-merge.md) | Log schema v1 does not change after merge; changes go to v2 | accepted | 2026-12-03 |
