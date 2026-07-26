# Data Classification Policy

**Policy ID:** POL-DATA-01 · **Owner:** Data Governance · **Effective:**
2024-03-01 · **Last Reviewed:** 2026-05-12

*Meridian Point Capital — synthetic policy, created for demonstration
purposes only.*

## 1. Purpose

Defines the firm's data classification tiers and the handling requirements
attached to each, so that every system — including AI systems — can apply
consistent access and protection controls.

## 2. Classification tiers

Listed from lowest to highest sensitivity:

**2.1 Public** — Information the firm has approved for unrestricted external
release (e.g., published marketing material, public website content).

**2.2 Internal** — Information intended for firm employees generally; no
material harm if seen by other employees, but not for external release
(e.g., internal process documentation, non-sensitive meeting notes).

**2.3 Confidential** — Information that would cause competitive, financial,
or reputational harm if disclosed (e.g., investment research prior to
publication, vendor contract terms, non-public financial data).

**2.4 Restricted** — The highest classification tier. Includes client PII,
Social Security Numbers, account numbers, MNPI, and employee personal data.
Restricted data requires named-individual access approval — role-based
access alone is not sufficient — and may not be used to train or fine-tune
any AI model.

## 3. Labeling requirement

**3.1** All documents and datasets must be labeled with their classification
tier at creation or ingestion. Systems (including AI retrieval indices)
that ingest a data source must preserve and enforce that label.

## 4. AI-specific handling

**4.1** No AI application may include Restricted-classified data in a
retrieval index available to a customer-facing application.

**4.2** AI system prompt and response logs are themselves classified at the
level of the most sensitive data they contain, and are retained for a
maximum of 400 days, after which they are automatically purged unless under
legal hold.

## 5. Access review

**5.1** Access to Confidential and Restricted data sources is reviewed at
least semi-annually by the data owner.

## 6. Enforcement

Mishandling of classified data is reportable under the Compliance
Escalation Procedure (POL-COMP-01) and may result in disciplinary action.
