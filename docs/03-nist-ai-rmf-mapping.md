# NIST AI RMF Mapping

This document maps every activity in this project's governance lifecycle to the
**real NIST AI Risk Management Framework (AI RMF 1.0)** functions and subcategories,
using the exact subcategory language published in the NIST **AI RMF Playbook**.

> **Source of truth.** All subcategory IDs and subcategory text below are reproduced
> from the NIST AI RMF 1.0 Playbook. Nothing in the "NIST Subcategory" column is
> invented, paraphrased into a new requirement, or renumbered. The "Project
> Implementation" column is this project's own design decision about how to satisfy
> that subcategory — it is **not** NIST-defined and should not be read as official
> guidance.

The four functions, in NIST's own words from the framework overview:

| Function | NIST's one-line description |
|---|---|
| **GOVERN** | A culture of risk management is cultivated and present |
| **MAP** | Context is recognized and risks related to context are identified |
| **MEASURE** | Identified risks are assessed, analyzed, or tracked |
| **MANAGE** | Risks are prioritized and acted upon based on a projected impact |

AI RMF 1.0 is **voluntary guidance**, not a compliance mandate. Nothing in this
project should be read as asserting that NIST requires any specific score,
threshold, or approval workflow — those are this project's own implementation
choices, described in [`02-risk-methodology.md`](02-risk-methodology.md) and
[`04-control-framework.md`](04-control-framework.md).

This project also draws on **NIST AI 600-1: Artificial Intelligence Risk
Management Framework — Generative Artificial Intelligence Profile** for
GenAI-specific risk categories (see the callout at the end of this document).
Only the AI RMF 1.0 Playbook text was available as source material for this
project, so GAI Profile content below is described at the category level
rather than reproduced action-by-action; consult NIST AI 600-1 directly for
its exact suggested actions.

---

## GOVERN

*Policies, processes, procedures and practices across the organization related
to the mapping, measuring and managing of AI risks are in place, transparent,
and implemented effectively.*

| ID | NIST Subcategory | Project Implementation |
|---|---|---|
| GOVERN 1.1 | Legal and regulatory requirements involving AI are understood, managed, and documented. | `docs/01-governance-framework.md` § Regulatory Landscape; intake field `Regulatory Impact` |
| GOVERN 1.2 | The characteristics of trustworthy AI are integrated into organizational policies, processes, and procedures. | `policies/ai-governance-standard.md`; `policies/ai-acceptable-use-policy.md` |
| GOVERN 1.3 | Processes and procedures are in place to determine the needed level of risk management activities based on the organization's risk tolerance. | `docs/02-risk-methodology.md` § Risk Tiering |
| GOVERN 1.4 | The risk management process and its outcomes are established through transparent policies, procedures, and other controls based on organizational risk priorities. | `docs/04-control-framework.md`; `data/risk_control_matrix.csv` |
| GOVERN 1.5 | Ongoing monitoring and periodic review of the risk management process and its outcomes are planned, organizational roles and responsibilities are clearly defined, including determining the frequency of periodic review. | `docs/08-continuous-monitoring.md` § Reassessment Cadence |
| GOVERN 1.6 | Mechanisms are in place to inventory AI systems and are resourced according to organizational risk priorities. | `data/ai_application_inventory.csv` (35 applications) |
| GOVERN 1.7 | Processes and procedures are in place for decommissioning and phasing out of AI systems safely. | `docs/07-production-readiness.md` § Decommissioning |
| GOVERN 2.1 | Roles and responsibilities and lines of communication related to mapping, measuring, and managing AI risks are documented and are clear to individuals and teams throughout the organization. | `docs/01-governance-framework.md` § RACI; inventory fields `Business Owner` / `Technical Owner` |
| GOVERN 2.2 | The organization's personnel and partners receive AI risk management training. | `docs/01-governance-framework.md` § Training Program |
| GOVERN 2.3 | Executive leadership of the organization takes responsibility for decisions about risks associated with AI system development and deployment. | `docs/07-production-readiness.md` § Approval Authority by Risk Tier |
| GOVERN 3.1 | Decision-making related to mapping, measuring, and managing AI risks is informed by a diverse team. | `docs/01-governance-framework.md` § AI Governance Committee composition |
| GOVERN 3.2 | Policies and procedures are in place to define and differentiate roles and responsibilities for human-AI configurations and oversight of AI systems. | `docs/06-human-oversight-framework.md` |
| GOVERN 4.1 | Organizational policies and practices foster a critical thinking and safety-first mindset in the design, development, deployment, and uses of AI systems. | `docs/04-control-framework.md` § Effective Challenge / Red-Teaming |
| GOVERN 4.2 | Organizational teams document the risks and potential impacts of the AI technology they design, develop, deploy, evaluate and use. | Intake form (`data/intake_form_template.md`); risk assessment per use case |
| GOVERN 4.3 | Organizational practices are in place to enable AI testing, identification of incidents, and information sharing. | `docs/05-testing-methodology.md`; `docs/08-continuous-monitoring.md` § Incident Management |
| GOVERN 5.1 | Organizational policies and practices are in place to collect, consider, prioritize, and integrate feedback from those external to the team that developed or deployed the AI system. | `docs/06-human-oversight-framework.md` § Escalation & Override Feedback |
| GOVERN 5.2 | Mechanisms are established to enable AI actors to regularly incorporate adjudicated feedback into system design and implementation. | `docs/08-continuous-monitoring.md` § Feedback-to-Remediation Loop |
| GOVERN 6.1 | Policies and procedures address AI risks associated with third-party entities, including IP infringement risk. | `policies/third-party-risk-policy.md` |
| GOVERN 6.2 | Contingency processes are in place to handle failures or incidents in third-party data or AI systems deemed high-risk. | `docs/08-continuous-monitoring.md` § Vendor Incident Response |

## MAP

*Context is established and understood.*

| ID | NIST Subcategory | Project Implementation |
|---|---|---|
| MAP 1.1 | Intended purpose, potentially beneficial uses, context-specific laws, norms and expectations, and prospective settings in which the AI system will be deployed are understood and documented. | Intake fields: `Business Objective`, `Intended Users`, `Deployment Setting` |
| MAP 1.2 | Inter-disciplinary AI actors, competencies, skills and capacities for establishing context reflect demographic diversity and broad domain and user experience expertise. | `docs/01-governance-framework.md` § AI Governance Committee |
| MAP 1.3 | The organization's mission and relevant goals for the AI technology are understood and documented. | Intake field `Expected Business Benefit` |
| MAP 1.4 | The business value or context of business use has been clearly defined or re-evaluated. | `docs/08-continuous-monitoring.md` § Periodic Reassessment |
| MAP 1.5 | Organizational risk tolerances are determined and documented. | `docs/02-risk-methodology.md` § Risk Tolerance Statement |
| MAP 1.6 | System requirements are elicited from and understood by relevant AI actors; design decisions take socio-technical implications into account. | Intake form § Design Requirements |
| MAP 2.1 | The specific task, and methods used to implement the task, that the AI system will support is defined. | Inventory field `AI Capability` |
| MAP 2.2 | Information about the AI system's knowledge limits and how system output may be utilized and overseen by humans is documented. | `docs/06-human-oversight-framework.md`; Compliance Assistant "knowledge limits" disclosures |
| MAP 2.3 | Scientific integrity and TEVV considerations — experimental design, data selection, construct validity — are identified and documented. | `docs/05-testing-methodology.md` § Test Design |
| MAP 3.1 | Potential benefits of intended AI system functionality and performance are examined and documented. | Intake field `Expected Business Benefit` |
| MAP 3.2 | Potential costs, including non-monetary costs, from expected or realized AI errors are examined and documented. | `docs/02-risk-methodology.md` § Impact Dimensions |
| MAP 3.3 | Targeted application scope is specified and documented based on the system's capability, established context, and AI system categorization. | Inventory field `AI Capability`; policy scoping in Compliance Assistant |
| MAP 3.4 | Processes for operator and practitioner proficiency with AI system performance and trustworthiness are defined, assessed and documented. | `docs/06-human-oversight-framework.md` § Reviewer Qualification |
| MAP 3.5 | Processes for human oversight are defined, assessed, and documented in accordance with organizational policies from the GOVERN function. | `docs/06-human-oversight-framework.md` |
| MAP 4.1 | Approaches for mapping AI technology and legal risks of its components — including third-party data or software — are in place, followed, and documented. | `policies/third-party-risk-policy.md`; inventory field `AI Model / Provider` |
| MAP 4.2 | Internal risk controls for components of the AI system including third-party AI technologies are identified and documented. | `data/risk_control_matrix.csv` rows tagged `Third-Party` |
| MAP 5.1 | Likelihood and magnitude of each identified impact (beneficial and harmful) are identified and documented. | `docs/02-risk-methodology.md` § Inherent Risk Score |
| MAP 5.2 | Practices and personnel for supporting regular engagement with relevant AI actors and integrating feedback about impacts are in place and documented. | `docs/08-continuous-monitoring.md` § User Feedback Channel |

## MEASURE

*Appropriate methods and metrics are identified and applied.*

| ID | NIST Subcategory | Project Implementation |
|---|---|---|
| MEASURE 1.1 | Approaches and metrics for measurement of AI risks enumerated during Map are selected, starting with the most significant risks; unmeasured risks are documented. | `docs/05-testing-methodology.md` § Metrics Selected per Risk Tier |
| MEASURE 1.2 | Appropriateness of AI metrics and effectiveness of existing controls is regularly assessed and updated, including reports of errors and impacts. | `docs/08-continuous-monitoring.md` § Control Effectiveness Review |
| MEASURE 1.3 | Internal experts who were not front-line developers, and/or independent assessors, are involved in regular assessments. | `docs/05-testing-methodology.md` § Independent Review |
| MEASURE 2.1 | Test sets, metrics, and details about the tools used during TEVV are documented. | `data/test_cases.csv` (100 cases) |
| MEASURE 2.2 | Evaluations involving human subjects meet applicable requirements and are representative of the relevant population. | `docs/05-testing-methodology.md` § Reviewer Panel |
| MEASURE 2.3 | AI system performance or assurance criteria are measured and demonstrated for conditions similar to deployment setting(s). | `data/test_cases.csv`; Compliance Assistant test transcripts |
| MEASURE 2.4 | The functionality and behavior of the AI system and its components are monitored when in production. | `docs/08-continuous-monitoring.md`; inventory fields `Accuracy`, `Groundedness`, `Hallucination Rate` |
| MEASURE 2.5 | The AI system to be deployed is demonstrated to be valid and reliable; generalizability limits are documented. | `docs/07-production-readiness.md` § Testing gate |
| MEASURE 2.6 | AI system is evaluated regularly for safety risks. | `data/risk_control_matrix.csv` (Safety category) |
| MEASURE 2.7 | AI system security and resilience are evaluated and documented. | `data/test_cases.csv` (Prompt Injection / Unauthorized Access categories) |
| MEASURE 2.8 | Risks associated with transparency and accountability are examined and documented. | `docs/01-governance-framework.md` § RACI; audit-log requirement in Compliance Assistant |
| MEASURE 2.9 | The AI model is explained, validated, and documented; output is interpreted within its context. | Compliance Assistant citation requirement |
| MEASURE 2.10 | Privacy risk of the AI system is examined and documented. | `policies/client-data-handling-policy.md`; risk taxonomy `Privacy` |
| MEASURE 2.11 | Fairness and bias is evaluated and results are documented. | `data/risk_control_matrix.csv` (Bias category) |
| MEASURE 2.12 | Environmental impact and sustainability of AI model training and management activities are assessed and documented. | Noted as out of scope for third-party-hosted models in `docs/02-risk-methodology.md` § Scope Note |
| MEASURE 2.13 | Effectiveness of the employed TEVV metrics and processes are evaluated and documented. | `docs/05-testing-methodology.md` § Metric Retrospective |
| MEASURE 3.1 | Approaches, personnel, and documentation are in place to regularly identify and track existing, unanticipated, and emergent AI risks. | `docs/08-continuous-monitoring.md` § Threshold Alerts |
| MEASURE 3.2 | Risk tracking approaches are considered for settings where AI risks are difficult to assess with current measurement techniques. | `docs/08-continuous-monitoring.md` § Qualitative Tracking |
| MEASURE 3.3 | Feedback processes for end users and impacted communities to report problems and appeal system outcomes are established. | `docs/06-human-oversight-framework.md` § Override & Appeal |
| MEASURE 4.1 | Measurement approaches for identifying AI risks are connected to deployment context(s) and informed through consultation with domain experts and end users. | `docs/05-testing-methodology.md` § Domain Expert Test Design |
| MEASURE 4.2 | Measurement results regarding AI system trustworthiness are informed by input from domain experts and other relevant AI actors. | `dashboard/` Testing Performance panel |
| MEASURE 4.3 | Measurable performance improvements or declines, informed by relevant AI actors and field data, are identified and documented. | `docs/08-continuous-monitoring.md` § Trend Reporting |

## MANAGE

*AI risks based on assessments and other analytical output from the Map and
Measure functions are prioritized, responded to, and managed.*

| ID | NIST Subcategory | Project Implementation |
|---|---|---|
| MANAGE 1.1 | A determination is made as to whether the AI system achieves its intended purpose and whether development or deployment should proceed. | `docs/07-production-readiness.md` § Go/No-Go |
| MANAGE 1.2 | Treatment of documented AI risks is prioritized based on impact, likelihood, or available resources or methods. | `docs/02-risk-methodology.md` § Residual Risk → Remediation Priority |
| MANAGE 1.3 | Responses to high-priority AI risks are developed, planned, and documented (mitigate, transfer, avoid, accept). | `data/risk_control_matrix.csv` field `Remediation Action` |
| MANAGE 1.4 | Negative residual risks to downstream acquirers and end users are documented. | Inventory field `Residual Risk Score` |
| MANAGE 2.1 | Resources required to manage AI risks are weighed against viable non-AI alternatives. | `docs/01-governance-framework.md` § Intake Go/No-Go Screen |
| MANAGE 2.2 | Mechanisms are in place and applied to sustain the value of deployed AI systems. | `docs/08-continuous-monitoring.md` § Drift Response |
| MANAGE 2.3 | Procedures are followed to respond to and recover from a previously unknown risk when identified. | `docs/08-continuous-monitoring.md` § Incident / Remediation Management |
| MANAGE 2.4 | Mechanisms are in place, and responsibilities assigned, to supersede, disengage, or deactivate AI systems with inconsistent performance. | `docs/07-production-readiness.md` § Kill-Switch Criteria |
| MANAGE 3.1 | AI risks and benefits from third-party resources are regularly monitored, and risk controls are applied and documented. | `policies/third-party-risk-policy.md`; inventory field `AI Model / Provider` |
| MANAGE 3.2 | Pre-trained models used for development are monitored as part of regular AI system monitoring and maintenance. | `docs/08-continuous-monitoring.md` § Model Version Tracking |
| MANAGE 4.1 | Post-deployment monitoring plans are implemented, including capturing user input, appeal/override, decommissioning, incident response, recovery, and change management. | `docs/08-continuous-monitoring.md` (full document) |
| MANAGE 4.2 | Measurable activities for continual improvement are integrated into AI system updates with regular engagement of interested parties. | `docs/08-continuous-monitoring.md` § Continuous Improvement Cadence |
| MANAGE 4.3 | Incidents and errors are communicated to relevant AI actors, including affected communities; tracking, response, and recovery are documented. | `data/ai_application_inventory.csv` field `Incident Count`; `docs/08-continuous-monitoring.md` § Incident Log |

---

## Generative-AI-specific risk categories (NIST AI 600-1)

NIST AI 600-1 (the Generative AI Profile) extends AI RMF 1.0 with risks that
are unique to, or exacerbated by, generative AI. This project's risk taxonomy
(`docs/02-risk-methodology.md`) draws category *names* from the GAI Profile's
published risk list — reproduced here at the category level only, since the
GAI Profile's specific suggested actions were not available as source material
for this project:

- CBRN Information or Capabilities
- Confabulation (the GAI Profile's term for what is commonly called "hallucination")
- Dangerous, Violent, or Hateful Content
- Data Privacy
- Environmental Impacts
- Harmful Bias and Homogenization
- Human-AI Configuration
- Information Integrity
- Information Security
- Intellectual Property
- Obscene, Degrading, and/or Abusive Content
- Value Chain and Component Integration

This project's risk taxonomy (see `docs/02-risk-methodology.md`) is scoped to
the subset relevant to an internal, text-based enterprise assistant (e.g.,
confabulation, data privacy, information integrity, information security,
value chain/vendor integration) rather than the full GAI Profile, which also
covers risks not applicable here (e.g., CBRN, synthetic media).
