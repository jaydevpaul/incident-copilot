---
name: adr
description: Write or update an Architecture Decision Record (ADR) in docs/decisions/. Use only after Jaydev has confirmed a decision (Step 3 of the loop in CLAUDE.md), or when he asks to record, supersede or deprecate a decision.
---

# Writing an ADR

An ADR records one decision: what we chose, what else we considered, why, and how we prove it.
Format: docs/decisions/template.md (MADR 4.0.0 minimal, plus status, date and Confirmation).

## When

- Only for a decision Jaydev has confirmed. Never write an ADR on your own initiative, and never
  for a decision that is still being discussed.
- Write it in the same branch and PR as the code it explains.

## Steps

1. Find the highest number in docs/decisions/NNNN-*.md. The new number is that plus 1, 4 digits.
2. Copy docs/decisions/template.md to docs/decisions/NNNN-short-lowercase-title-with-dashes.md.
3. Fill every section:
   - front matter: `status: accepted`, `date:` today (YYYY-MM-DD),
   - title line `# NNNN. ...` naming the problem and the choice,
   - Considered Options lists the chosen option too,
   - Decision Outcome starts with `Chosen option: "...", because ...`,
   - Confirmation says how we prove it (test, CI check, metric, chaos run). If there is no proof
     yet, say what will prove it and when. Do not invent results.
   - Link related ADRs and files with relative links.
4. Remove the HTML comment from the template.
5. Add a row to the index table in docs/decisions/README.md (number link, short title, status, date).
6. Run `uv run pytest tests/test_docs.py` and fix any failure.
7. Tell Jaydev in one line: "Wrote ADR-NNNN: <title>".

## Changing an old decision

- Never delete an ADR or rewrite the decision of an accepted one. Typos and broken links may be fixed.
- Write a new ADR for the new decision. In the old one set
  `status: superseded by ADR-NNNN` and add a note under the title linking the new one.
  Update both rows in the index.
- A decision that is simply dropped gets `status: deprecated` and a one-line reason under the title.

## Style

Plain, simple English, as in CLAUDE.md section 3. Short sentences. No slang. Explain a technical
term the first time it appears.
