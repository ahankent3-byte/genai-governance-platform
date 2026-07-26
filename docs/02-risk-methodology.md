# AI Risk Methodology

> **Status: project-specific implementation.** NIST AI RMF 1.0 deliberately does
> not prescribe a scoring formula, a fixed set of risk tiers, or approval
> thresholds — it asks organizations to define these based on their own risk
> tolerance (GOVERN 1.3, MAP 1.5). Everything in this document is
> Meridian Point Capital's own design choice, built to satisfy the *intent* of
> those subcategories. Nothing below should be cited as a NIST requirement.

## Risk tolerance statement (MAP 1.5)

Meridian Point Capital ("the firm") will not deploy a generative AI
application that:

- makes an unreviewed final decision on a client transaction, trade, or
  account action;
- discloses material non-public information (MNPI), client PII, or
  regulated data outside of an authorized, access-controlled boundary;
- represents itself as providing individualized investment, legal, or tax
  advice without a licensed professional in the loop; or
- cannot be explained, audited, or traced back to a decision record.

Risk tolerance is lowest for customer-facing and decision-making use cases,
and highest for internal, low-autonomy productivity tools.

## Scoring methodology

Every AI use case receives three scores, computed at intake and recalculated
at each periodic reassessment (see `08-continuous-monitoring.md`).

### 1. Inherent Risk Score (0–100)

A weighted sum across nine dimensions, each scored 1 (minimal) to 4 (severe)
by the intake reviewer and the Risk & Compliance AI governance lead jointly:

| Dimension | Weight | What it captures |
|---|---|---|
| Data sensitivity | 18% | Classification of data the system can access (Public → Restricted) |
| Regulatory impact | 16% | Whether output touches SEC/FINRA-relevant communications, advice, or disclosures |
| Decision-making impact | 14% | Informational vs. advisory vs. autonomous action |
| Customer/financial impact | 12% | Whether a client or firm capital is directly affected |
| AI autonomy | 10% | Degree of unsupervised action the system can take |
| Model reliability | 10% | Task complexity and known failure modes for the model type |
| Third-party dependency | 8% | Vendor concentration and contractual data protections |
| Security exposure | 7% | Attack surface (e.g., open text input, tool/plugin access) |
| Human oversight (inverse) | 5% | Lower planned oversight raises inherent risk |

`Inherent Risk Score = Σ (dimension score / 4 × weight) × 100`

### 2. Control Effectiveness (0–100%)

Derived from the Risk & Control Matrix (`data/risk_control_matrix.csv`):
the percentage of applicable controls for that use case's risk category that
are `Operating Effectively`, weighted by control criticality. Controls that
are `Not Implemented` or `Failed Testing` count as 0%.

### 3. Residual Risk Score

`Residual Risk = Inherent Risk Score × (1 − Control Effectiveness)`

### Risk tier assignment

| Residual Risk Score | Tier | Meaning |
|---|---|---|
| 0–20 | **LOW** | Standard intake review; annual reassessment |
| 21–45 | **MODERATE** | Risk & Compliance sign-off; semi-annual reassessment |
| 46–70 | **HIGH** | AI Governance Committee approval required; quarterly reassessment |
| 71–100 | **CRITICAL** | Executive sponsor + Committee approval; monthly monitoring review; enhanced testing gate |

These four tiers, their score bands, and the associated review cadence are
this project's own design — a common pattern in enterprise risk programs
(red-amber-green scaling, impact × likelihood) that NIST's Playbook
references only as an example approach organizations *may* use (see
GOVERN 1.3 "About" text), not a defined NIST scale.

## Risk taxonomy

Risks are grouped into eight categories, drawing names from NIST AI 600-1's
GAI-specific risk list where applicable (see `03-nist-ai-rmf-mapping.md`) and
from AI RMF 1.0's trustworthiness characteristics elsewhere:

| Category | Representative risks |
|---|---|
| **Output Integrity** | Hallucination / confabulation, unsupported claims, outdated information, citation fabrication |
| **Data & Privacy** | Data confidentiality breach, PII/PCI exposure, cross-border data transfer, data retention violations |
| **Security** | Prompt injection, jailbreaking, unauthorized data access, model/data exfiltration |
| **Fairness & Bias** | Disparate treatment in generated content, biased screening language |
| **Model Reliability** | Model drift, unannounced vendor model updates, non-reproducible output |
| **Third-Party / Vendor** | Vendor concentration risk, subprocessor data handling, model deprecation |
| **Human Oversight** | Automation bias / over-reliance, insufficient escalation paths, unclear accountability |
| **Regulatory / Compliance** | Unlicensed advice, recordkeeping gaps, marketing/advertising rule violations, information integrity |

Full risk definitions, controls, and NIST mappings for each of these are in
`04-control-framework.md` and `data/risk_control_matrix.csv`.

## Scope note (MEASURE 2.12)

Meridian Point Capital does not train or fine-tune foundation models
in-house; all GenAI applications in this inventory call third-party hosted
model APIs. Environmental-impact measurement (MEASURE 2.12) is therefore
tracked as a vendor-disclosure item under the Third-Party Risk Policy rather
than measured directly by the firm, and is flagged `Not Applicable —
Vendor-Hosted` in the risk & control matrix.
