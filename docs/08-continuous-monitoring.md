# Continuous Monitoring Framework

Implements MEASURE 2.4, MEASURE 3.1–3.3, MANAGE 4.1–4.3.

## What's monitored

Every field in `data/ai_application_inventory.csv` is a monitoring signal,
refreshed on the cadence below:

| Signal | Refresh | Source |
|---|---|---|
| Accuracy, Groundedness, Hallucination Rate | Weekly | Automated scoring against a static gold-answer sample (control C-12) |
| Human Override Rate | Weekly | Application logs |
| Incident Count | Real-time (as reported) | Incident queue (control C-19) |
| Open Remediation Items | Real-time | Risk & control matrix / production readiness tracker |
| Control Effectiveness | At each control test cycle | `data/risk_control_matrix.csv` |
| Model / Version | On change | Model gateway change log (control C-13) |
| Testing Status | At each release | `data/test_cases.csv` |

## Reassessment cadence (GOVERN 1.5, MAP 1.4)

Tied to Risk Tier, per `02-risk-methodology.md`:

| Risk Tier | Reassessment cadence |
|---|---|
| LOW | Annual |
| MODERATE | Semi-annual |
| HIGH | Quarterly |
| CRITICAL | Monthly monitoring review; full reassessment quarterly |

An application is flagged **"Reassessment Due"** on the Executive Dashboard
when `Last Assessment Date` exceeds its tier's cadence window.

## Threshold alerts (MEASURE 3.1)

Automated flags fire when, relative to an application's own 90-day baseline:

- Hallucination Rate increases by more than 2x, **or** exceeds 20% in
  absolute terms;
- Human Override Rate increases by more than 2x;
- Testing Score on the most recent evaluation run drops more than 10 points;
- Incident Count increases by 2 or more within a 30-day window; or
- Control Effectiveness for any applicable control drops a full status
  level (e.g., Operating Effectively → Partially Effective).

Any flag on a HIGH or CRITICAL tier application is routed to the AI
Governance Program Lead within 1 business day and logged for the next
Committee session.

## Incident / remediation management (MANAGE 4.3)

1. **Report** — via in-application "Flag for review" (control C-19) or
   direct report to the AI Governance Program Lead.
2. **Triage** — severity assigned using the same Low/Medium/High/Critical
   scale as `data/test_cases.csv`.
3. **Contain** — for Critical severity, kill-switch criteria in
   `07-production-readiness.md` apply immediately.
4. **Root cause & remediation** — logged against the relevant `RiskID` /
   `ControlID` in the risk & control matrix; produces an
   `Open Remediation Items` entry against the application.
5. **Closure** — verified by a reviewer independent of the original
   incident responder, then reflected in the next `Control Status` update.
6. **Communicate** — affected users/departments notified per severity;
   Committee informed of all High/Critical incidents at the next session.

## Feedback-to-remediation loop (GOVERN 5.2)

End-user "Flag for review" submissions and reviewer override annotations
are triaged weekly by the AI Governance Program Lead. Recurring themes
(e.g., three or more flags citing the same root cause within a quarter) are
escalated to a formal remediation item in the risk & control matrix rather
than handled as one-off fixes.

## Continuous improvement cadence (MANAGE 4.2)

The AI Governance Committee reviews the full Executive Dashboard quarterly;
Risk & Compliance reviews HIGH/CRITICAL tier applications monthly. Each
review produces a short set of measurable actions (e.g., "close C-07
remediation by end of Q3") tracked to the next session.
