# AI Governance Standard

**Policy ID:** POL-AI-08 · **Owner:** AI Governance Committee ·
**Effective:** 2025-01-15 · **Last Reviewed:** 2026-06-30

*Meridian Point Capital — synthetic policy, created for demonstration
purposes only. Informed by, but not a restatement of, the voluntary NIST AI
Risk Management Framework (AI RMF 1.0) and NIST AI 600-1.*

## 1. Purpose

Establishes the firm's governance lifecycle for generative AI applications,
from intake through decommissioning, and defines roles, risk tiers, and
approval requirements. Full methodology detail lives in
`docs/02-risk-methodology.md` through `docs/08-continuous-monitoring.md` of
the AI Governance Program documentation; this Standard is the policy-level
summary.

## 2. Scope

Applies to every generative AI application used for firm business,
regardless of whether it is internally built or a licensed third-party
product, with the exception of general-purpose productivity features
embedded in already-approved enterprise software (e.g., spell-check) that
do not generate substantive business content.

## 3. Governance lifecycle

Use Case Intake → Risk Assessment → Risk Classification → Control Design →
Testing & Validation → Human Oversight Assessment → Production Readiness
Review → Deployment → Continuous Monitoring → Incident / Remediation
Management → Periodic Reassessment.

## 4. Risk tiers

Four tiers — LOW, MODERATE, HIGH, CRITICAL — assigned from a Residual Risk
Score computed per `docs/02-risk-methodology.md`. This scoring methodology
is a firm-specific implementation, not a NIST-defined scale.

## 5. Approval authority

| Risk Tier | Required Approval |
|---|---|
| LOW | Business Owner + Technical Owner |
| MODERATE | + Risk & Compliance AI Governance Lead |
| HIGH | + AI Governance Committee |
| CRITICAL | + AI Governance Committee + Executive Sponsor |

## 6. Reportable incidents

An incident is reportable under this Standard when it involves: a confirmed
Critical-severity test or control failure, a confirmed data exposure event,
a confirmed control breach (e.g., a successful prompt injection that altered
system behavior), or a regulator inquiry naming the application.

## 7. AI actor roles

- **Business Owner** — accountable for the use case's business outcome.
- **Technical Owner** — accountable for the system's technical operation.
- **AI Governance Program Lead** — administers intake, testing coordination,
  monitoring, and escalation triage.
- **AI Governance Committee** — approval authority for HIGH/CRITICAL tier
  applications; see `docs/01-governance-framework.md` for full charter and
  membership.
- **Reviewers** — perform human-in-the-loop review per the Human-in-the-Loop
  Framework.

## 8. Decommissioning

Decommissioning requires a documented plan covering user notice,
downstream-dependency migration, and retention of records, per
`docs/07-production-readiness.md` § Decommissioning.

## 9. Review of this Standard

Reviewed at least annually by the AI Governance Committee, or immediately
upon a material change in applicable regulation or a Critical-severity AI
incident.
