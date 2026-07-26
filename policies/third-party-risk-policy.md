# Third-Party Risk Policy

**Policy ID:** POL-VEN-01 · **Owner:** Third-Party Risk Management ·
**Effective:** 2024-02-01 · **Last Reviewed:** 2026-01-30

*Meridian Point Capital — synthetic policy, created for demonstration
purposes only.*

## 1. Purpose

Governs onboarding, ongoing monitoring, and offboarding of third-party
vendors, including AI model and platform providers, who process firm or
client data.

## 2. Vendor onboarding

**2.1** Before any firm data is shared with a prospective vendor, the vendor
must complete: (a) a security questionnaire, (b) a SOC 2 Type II report
review (or equivalent), (c) a subprocessor disclosure list review, and
(d) a signed Data Processing Agreement (DPA) covering the specific data
classifications to be shared.

**2.2** No Confidential- or Restricted-classified data (per POL-DATA-01) may
be shared with a vendor absent a signed DPA covering that classification.

## 3. AI model providers specifically

**3.1** AI model/API providers are additionally required to: (a) attest to
data-residency region(s) for processing, (b) provide a contractual
commitment that firm data is not used to train the provider's models absent
explicit opt-in, and (c) support model version pinning so the firm can
control when an underlying model changes.

## 4. Ongoing monitoring

**4.1** Vendor SOC 2 reports and subprocessor lists are re-reviewed
annually, or immediately upon a reported vendor security incident.

## 5. Incident notification

**5.1** Vendors are contractually required to notify the firm of any
security incident affecting firm data within 48 hours of the vendor's own
discovery.

**5.2** Upon notification, Third-Party Risk Management opens an incident
record and follows the Incident / Remediation Management process (see the
Continuous Monitoring Framework).

## 6. Concentration risk

**6.1** For HIGH and CRITICAL risk-tier AI applications, a documented
secondary-provider failover option must be identified and tested at least
annually.

## 7. Deprecation / end-of-life

**7.1** Vendor contracts for AI model providers must include a minimum
90-day notice period before deprecating a model version in production use.

## 8. Offboarding

**8.1** Upon vendor offboarding, all firm data held by the vendor must be
returned or certified destroyed within 30 days.
