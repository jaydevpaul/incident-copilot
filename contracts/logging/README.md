# Log format v1

Every service (Python and Java) writes its logs in this format. Read this page before you write
logging code. The rules are enforced by the schema file
[log-event.v1.schema.json](log-event.v1.schema.json) and the contract tests, not by this page.

Why the format looks like this: [ADR-0025](../../docs/decisions/0025-json-log-format-v1.md).
Why the examples look like this: [ADR-0028](../../docs/decisions/0028-log-examples-one-line-one-broken-rule.md).

## One line = one JSON object

Each log line is one JSON object on one line, written to stdout. Example:

```json
{"time":"2026-11-21T03:45:00.123Z","level":"info","service":"market-data","event":"price.published","message":"Published price for INFY"}
```

## Fields

| Field | Required | Rule | Example |
| --- | --- | --- | --- |
| time | yes | UTC time with exactly 3 digits of milliseconds and a Z at the end | `2026-11-21T03:45:12.345Z` |
| level | yes | One of: `debug`, `info`, `warn`, `error` (Python WARNING becomes `warn`, CRITICAL becomes `error`) | `warn` |
| service | yes | Lowercase letters, digits and dashes; starts with a letter; max 40 characters | `market-data` |
| event | yes | A fixed name `thing.what_happened`, with at least one dot; lowercase, digits and `_`; max 100 characters | `order.rejected` |
| message | yes | Text for humans; 1 to 2000 characters | `Order rejected: not enough free funds` |
| order_id | no | 1 to 64 characters | `ord_8f3a91` |
| trace_id | no | Exactly 32 lowercase hex characters (W3C trace ID). Not used in version 1 | `4bf92f3577b34da6a3ce929d0e0e4736` |
| error | no | An object. `kind` is required: our own fixed reason; lowercase letters, digits and `_`; starts with a letter; max 64. Optional: `type` (exception class, max 200), `message` (max 2000), `stack` (max 8000). No other keys | `{"kind":"insufficient_funds"}` |
| ctx | no | Extra details as a flat object: max 20 keys; each key lowercase, digits and `_`, max 40; each value is a string (max 500), a number or true/false. No nested objects, no lists | `{"symbol":"INFY","qty":50}` |

## Rules

- No other top-level fields. A line with an unknown field is invalid.
- If a field has no value, leave it out. Never write `null`.
- Only `service` and `level` become Loki labels. Do not make `order_id` a label: it has too many
  different values and makes Loki slow.
- The chaos lab never writes the injected failure into a log line (no `scenario` field, no
  `injected_fault` field). If it did, the copilot could read the answer and the eval score would be
  fake.
- Never log secrets: passwords, keys, tokens.
- A stack trace stays inside one line: its line breaks are written as `\n` inside the JSON string.

## Examples

[examples/valid/](examples/valid/) holds lines that must pass. [examples/invalid/](examples/invalid/)
holds lines that must fail. Each invalid file is `valid/minimal.json` with exactly one rule broken,
and the file name says which rule (for example `level-uppercase.json`, `null-value.json`).

To check them, run in Command Prompt from the repo root:

```bat
for %f in (contracts\logging\examples\valid\*.json) do uvx check-jsonschema --schemafile contracts\logging\log-event.v1.schema.json %f
for %f in (contracts\logging\examples\invalid\*.json) do uvx check-jsonschema --schemafile contracts\logging\log-event.v1.schema.json %f
```

Every valid file prints `ok -- validation done`. Every invalid file fails with one error.

## Changing the format

`log-event.v1.schema.json` does not change after it is merged. Any change, even one new optional
field, goes into a new file `log-event.v2.schema.json`, with a new ADR. This way a line that is
valid in v1 today stays valid in v1 forever.
