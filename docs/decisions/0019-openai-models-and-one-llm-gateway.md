---
status: accepted
date: 2026-11-16
---

# 0019. OpenAI models (Sol main, Terra fallback, Luna for development) through one LLM gateway

## Context and Problem Statement

The copilot needs a large language model. Only OpenAI credits are available. The target is under
₹10 per incident, and the copilot must keep working when one model is overloaded or rate-limited.

## Considered Options

- GPT-6.1 Sol only, with no fallback
- Sol main, with a fallback model from a different provider
- Sol main, with a local open model as fallback
- Sol main, GPT-6.1 Terra as fallback, GPT-6 Luna for development runs

## Decision Outcome

Chosen option: "GPT-6.1 Sol main, GPT-6.1 Terra fallback, GPT-6 Luna for development runs, prompt
caching on, all calls through one provider-neutral LLM gateway", because Sol fits the under ₹10
target with caching (about ₹7), and a second model from the same provider covers the common case of
one model being overloaded or rate-limited at almost no cost.

### Consequences

- Good, because the gateway hides the provider, so another provider can be added later.
- Bad, because an outage of the whole provider stops the copilot.
- A local open model as fallback may come later.

### Confirmation

The eval compares all three models.
