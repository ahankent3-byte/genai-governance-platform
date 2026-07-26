# Human-in-the-Loop Framework

Implements MAP 3.4, MAP 3.5, and GOVERN 3.2. Oversight level is assigned by
matching an application's **Decision-Making Impact** to a required
**Autonomy Level**, independent of how technically capable the model is.

## Oversight tiers

| Decision-Making Impact | Example | Required Autonomy Level | Human Review |
|---|---|---|---|
| Informational | Meeting Summary Assistant, Internal Knowledge Assistant | Fully autonomous / Human-on-the-loop | Optional — spot-check only |
| Informational (client-adjacent) | Investment Research Summarizer | Human-on-the-loop | Recommended before external reuse |
| Advisory | Compliance Policy Assistant, Risk Analysis Assistant | Human-in-the-loop | **Required** before the output is used to inform a decision |
| Autonomous-with-review | Invoice Processing Assistant, Expense Report Anomaly Assistant | Exception-only review | AI acts within pre-approved bounds; exceptions routed to a human |
| Autonomous (financial/transactional) | *(none currently in inventory — would require Committee-approved exception)* | N/A | AI cannot independently approve; out of tolerance per `02-risk-methodology.md` |

General principle, consistent across every use case in the inventory:
**greater potential impact requires greater human oversight**, never the
reverse.

## Reviewer qualification (MAP 3.4)

- **Advisory-tier reviewers** must complete the "AI Testing & Evaluation
  Methods" certification (see `01-governance-framework.md` § Training) and
  hold subject-matter authority to override the system in their domain
  (e.g., a licensed Compliance officer for the Compliance Policy Assistant).
- **Exception-only review** reviewers must be trained on the specific
  exception criteria that route a case to them (e.g., an invoice amount or
  vendor mismatch threshold).

## Escalation & override (GOVERN 5.1, MEASURE 3.3)

Every application with `Human Oversight Level` other than "None (logged
only)" exposes a **Flag for review** action that routes to the AI
Governance Program Lead queue with a 1-business-day SLA (control C-19).
`Human Override Rate` in the inventory is tracked as an *engagement signal*,
not a penalty metric for reviewers — a near-zero override rate on an
Advisory-tier application is itself a signal worth investigating for
automation bias (risk R-18), not evidence the system is flawless.

## Accountability (MEASURE 2.8)

Every application above Informational impact has a named `Business Owner`
in the inventory who remains accountable for outcomes regardless of AI
involvement (control C-20). AI-generated content is never itself the
accountable party.
