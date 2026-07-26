# Information Security Policy

**Policy ID:** POL-SEC-01 · **Owner:** Chief Information Security Officer ·
**Effective:** 2023-11-01 · **Last Reviewed:** 2026-06-05

*Meridian Point Capital — synthetic policy, created for demonstration
purposes only.*

## 1. Purpose

Establishes baseline security controls for all firm systems, including AI
systems and the data pipelines that feed them.

## 2. Authentication

**2.1** Multi-factor authentication (MFA) is required for access to any
system that stores or processes Confidential- or Restricted-classified data
(per POL-DATA-01), including AI application admin consoles and retrieval
index management tools.

## 3. Encryption

**3.1** Data at rest classified Confidential or Restricted must use
firm-approved encryption (AES-256 or equivalent). Data in transit must use
TLS 1.2 or higher.

## 4. Physical security

**4.1** The firm's primary data center requires badge access, visitor
logging, and 24/7 monitored CCTV; server racks holding Restricted data
require a secondary access-card zone.

## 5. AI-specific security controls

**5.1** AI applications must enforce instruction-hierarchy protections so
that content retrieved from documents or user input cannot override system
-level instructions (see risk R-07 in the AI Risk & Control Matrix).

**5.2** AI applications must enforce the requesting user's existing
role-based access permissions at query time; the AI layer may never grant
access beyond what the user already holds.

**5.3** Rate limiting and anomaly detection must be applied to any AI
application with an open text input, to reduce risk of data-extraction-style
querying.

## 6. Vulnerability management

**6.1** AI applications are included in the standard application security
review and annual penetration testing program.

## 7. Incident response

**7.1** Suspected security incidents involving an AI system are reported
immediately per the Compliance Escalation Procedure and may trigger
kill-switch procedures under the Production Readiness Assessment.

## 8. Enforcement

Non-compliance may result in access revocation and disciplinary action.
