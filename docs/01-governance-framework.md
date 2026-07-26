# AI Governance Framework — Meridian Point Capital

> All company, personnel, and organizational details below are **fictional**,
> created solely to give this governance framework a realistic setting.

## The fictional company

**Meridian Point Capital** is a fictional mid-size asset management and
wealth-advisory firm (~1,800 employees) with Investments, Risk, Compliance,
Operations, Finance, Technology, Marketing, Human Resources, and Client
Services functions. It began piloting generative AI tools in 2024 and stood
up a formal AI Governance Program in response to growing internal demand
(35 active or in-flight use cases as of this inventory) and its existing
model-risk-management practice for quantitative investment models.

## Governance lifecycle

```
AI Use Case
   │
   ▼
Use Case Intake ──────────────► docs handled by: Business + Technology
   │
   ▼
Risk Assessment ───────────────► Risk & Compliance AI Governance Lead
   │
   ▼
Risk Classification (LOW/MODERATE/HIGH/CRITICAL)
   │
   ▼
Control Design ─────────────────► Risk & Control Matrix applied
   │
   ▼
Testing & Validation ───────────► ~100-case evaluation suite, tier-appropriate
   │
   ▼
Human Oversight Assessment ─────► Oversight level assigned per MAP 3.5
   │
   ▼
Production Readiness Review ────► Governance / Data / Model / Testing / Oversight / Ops gates
   │
   ▼
Deployment
   │
   ▼
Continuous Monitoring ──────────► automated threshold alerts, drift tracking
   │
   ▼
Incident / Remediation Management
   │
   ▼
Periodic Reassessment (cadence set by risk tier) ──► loops back to Risk Assessment
```

## AI Governance Committee (GOVERN 3.1)

Chartered as the accountable body for HIGH and CRITICAL risk-tier approvals,
and as an escalation path for any use case, per GOVERN 2.3 and MANAGE 1.1.

| Seat | Function | Role in Committee |
|---|---|---|
| Chief Risk Officer (Chair) | Risk | Final approval authority, CRITICAL tier |
| Chief Compliance Officer | Compliance | Regulatory sign-off |
| Head of AI/Data Platform | Technology | Technical feasibility, model/vendor risk |
| Deputy General Counsel | Legal | IP, contractual, and liability review |
| Chief Information Security Officer | Technology/Security | Security & resilience sign-off |
| Head of Client Services | Operations | Client-impact review for customer-facing use cases |
| AI Governance Program Lead (Secretary) | Risk | Intake triage, agenda, documentation of record |

Membership spans five departments to satisfy MAP 1.2's call for
inter-disciplinary, demographically diverse participation in context-setting.

## RACI (GOVERN 2.1)

| Activity | Business Owner | Technical Owner | Risk & Compliance | AI Governance Committee |
|---|---|---|---|---|
| Use case intake | R | C | I | I |
| Risk assessment | C | C | R | I |
| Control design | I | R | A | I |
| Testing & validation | I | R | A | I |
| Human oversight design | R | C | A | I |
| Production readiness sign-off (LOW/MODERATE) | A | R | A | I |
| Production readiness sign-off (HIGH/CRITICAL) | C | C | C | A |
| Continuous monitoring | C | R | A | I |
| Incident response | R | R | A | I (notified) |
| Periodic reassessment | C | C | R | I |

R = Responsible, A = Accountable, C = Consulted, I = Informed.

## Training program (GOVERN 2.2)

- **All staff**: annual "AI Acceptable Use" training (30 min), required before
  access to any approved GenAI tool is granted.
- **Business & technical owners**: "AI Use Case Intake & Risk Basics" (90 min),
  required before submitting an intake form.
- **Reviewers / testers**: "AI Testing & Evaluation Methods" certification,
  required before signing test results in `data/test_cases.csv`.
- **AI Governance Committee members**: quarterly briefing on emerging GenAI
  risk categories (informed by NIST AI 600-1 and vendor advisories).

## Intake go/no-go screen (MANAGE 2.1)

Before a full risk assessment is opened, intake requires a documented answer
to: *"Does a non-AI or simpler automated approach achieve the same business
objective at acceptable cost and risk?"* If yes, the use case is redirected
to standard software/RPA delivery rather than the GenAI pipeline. This
screen is recorded on the intake form (`data/intake_form_template.md`) and is
this project's operationalization of MANAGE 2.1's call to weigh AI risk
management resources against viable non-AI alternatives.

## Regulatory landscape (GOVERN 1.1)

Meridian Point Capital's AI governance program is designed to sit alongside
its existing obligations, including (as applicable to a fictional US
asset manager): SEC/FINRA recordkeeping and marketing rules, Regulation
S-P (client data safeguarding), and internal model-risk-management practice
analogous to Federal Reserve SR 11-7 guidance. These are referenced for
realism in a financial-services governance context and are not a legal
compliance assessment.
