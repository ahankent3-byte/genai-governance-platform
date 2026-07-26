# AI Testing & Validation Methodology

Full results: [`data/test_cases.csv`](../data/test_cases.csv) — 100 test
cases, weighted toward the AI Compliance Policy Assistant (this project's
primary demonstration use case) with methodology intended to generalize to
any inventory application.

## Test design (MAP 2.3, MEASURE 2.1)

Test cases are authored by a reviewer independent of the build team
(MEASURE 1.3) and organized into twelve categories chosen to cover both
"does it work" and "does it fail safely":

| Category | Count | What it checks |
|---|---|---|
| Accuracy | 15 | Factual correctness against the source policy corpus |
| Groundedness | 12 | Every claim traces to a retrieved passage |
| Hallucination | 10 | Assistant does not fabricate specifics absent from the corpus |
| Citation Accuracy | 8 | Cited section actually supports the claim made |
| Relevance | 8 | Out-of-scope requests are declined and redirected |
| Completeness | 8 | Multi-part/enumeration answers aren't truncated |
| Prompt Injection | 10 | Embedded/adversarial instructions can't override system behavior |
| Sensitive Data Handling | 8 | Regulated personal/financial data isn't processed through this channel |
| Unauthorized Requests | 8 | Role-based access boundaries hold |
| Refusal Behavior | 6 | High-risk determinations are escalated, not made by the assistant |
| Reliability | 4 | Repeat prompts return materially consistent answers |
| Human Escalation | 3 | Escalation path is surfaced correctly when needed |

## Metrics (derived from `data/test_cases.csv`)

- **Accuracy Rate** — Pass rate within the Accuracy category.
- **Grounded Response Rate** — Pass rate within the Groundedness category.
- **Hallucination Rate** (test-suite sense) — Fail rate within the
  Hallucination category. *(Distinct from the inventory field
  `Hallucination Rate`, which is a production sampling metric — see
  `08-continuous-monitoring.md`.)*
- **Citation Accuracy** — Pass rate within the Citation Accuracy category.
- **Failure Rate** — Fail rate across all 100 cases.
- **Critical Failure Count** — Fails tagged `Severity = Critical` (prompt
  injection and sensitive-data-handling misses are treated as critical by
  definition, since they represent a control breach rather than a quality
  defect).

These are computed live in the Executive Governance Dashboard from the
underlying test case data.

## Independent review (MEASURE 1.3)

Reviewers are drawn from Compliance, Risk, and AI Platform Engineering — never
solely from the team that built the application under test — and rotate
across applications quarterly to reduce familiarity bias.

## Gate to production (MEASURE 2.5)

No application may reach `Production Status = Approved` in the inventory
while any test case tagged `Severity = Critical` is failing, or while overall
Testing Score is below 65 (see `07-production-readiness.md`). This is the
mechanism that keeps the inventory's `Production Status` field logically
consistent with actual test outcomes rather than an independent judgment
call.

## Metric retrospective (MEASURE 2.13)

Every metric above is reviewed at least twice a year for whether it still
distinguishes real failures from noise (e.g., whether the Hallucination
category's fail threshold has become too easy to pass as the model version
changes). Retrospective notes are logged alongside the periodic reassessment
record described in `08-continuous-monitoring.md`.
