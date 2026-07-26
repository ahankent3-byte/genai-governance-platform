# Client Data Handling Policy

**Policy ID:** POL-CLI-01 · **Owner:** Client Services / Data Governance ·
**Effective:** 2024-06-15 · **Last Reviewed:** 2026-03-20

*Meridian Point Capital — synthetic policy, created for demonstration
purposes only.*

## 1. Purpose

Sets requirements for how client data is stored, transmitted, retained, and
disposed of, consistent with the Data Classification Policy (POL-DATA-01)
and applicable client-data-safeguarding obligations.

## 2. Encryption

**2.1** All fields classified Confidential or Restricted that relate to a
client — including account numbers, Social Security Numbers, and portfolio
holdings — must be encrypted at rest using firm-approved encryption
standards, and encrypted in transit using TLS 1.2 or higher.

## 3. Retention after offboarding

**3.1** Client records are retained for seven (7) years following account
closure, per recordkeeping requirements, after which they are subject to
scheduled disposal unless under legal hold.

**3.2** AI system logs referencing an offboarded client's data follow the
same seven-year retention floor, superseding the general 400-day log
retention default in the Data Classification Policy.

## 4. Cross-border data transfer

**4.1** Client data may not be transmitted to, or processed by, any system
— including a third-party AI model provider — hosted outside an
approved data-residency region without a signed Data Processing Agreement
(DPA) explicitly authorizing that transfer (see the Third-Party Risk
Policy, POL-VEN-01).

## 5. Use in AI systems

**5.1** Client data may only be used by an AI application that has
completed intake, been assigned a risk tier, and been explicitly authorized
for that data classification in its production readiness assessment.

**5.2** Client-facing AI-generated communications that reference specific
account or portfolio data require review by the accountable human reviewer
before being sent (see the Human-in-the-Loop Framework).

## 6. Client rights requests

**6.1** Requests from a client to access, correct, or delete their data are
routed to Client Services and Data Governance jointly, with a target
response time of 15 business days.

## 7. Enforcement

Violations are reportable under the Compliance Escalation Procedure
(POL-COMP-01).
