---
status: accepted
date: 2026-11-16
---

# 0023. Phases 4 and 5 swap: small model training comes before multi-agent

## Context and Problem Statement

Training a small model was planned after the multi-agent phase, because it needed human approvals
from that phase as training data. The scorer can now label every run automatically.

## Considered Options

- Keep multi-agent first
- Use a small open model as the main model from version 1
- Swap the phases: training first, multi-agent after

## Decision Outcome

Chosen option: "Small model training (SFT and DPO with LoRA, data labelled by the scorer) first, by
11 Apr 2027; multi-agent orchestration after, by 16 May 2027", because training no longer needs the
multi-agent phase, and the most unique result arrives while interviewing. No new work and no date change.

### Consequences

- Good, because the most unusual result is ready during interviews.
- The model (Llama, Qwen, Gemma or other) is chosen when the phase starts.

### Confirmation

Not recorded when the decision was made.
