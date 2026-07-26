# AI Production Readiness Assessment

Implements MANAGE 1.1 (go/no-go) and MANAGE 2.4 (kill-switch criteria). Every
application must clear six gates before `Production Status` can read
`Approved`. This is the same checklist logic used to compute
`Production Status` in `data/ai_application_inventory.csv`.

## The six gates

### 1. Governance
- [ ] Business owner assigned
- [ ] Technical owner assigned
- [ ] Risk assessment completed and Risk Tier assigned
- [ ] Required approvals completed for that tier (see approval authority table below)

### 2. Data
- [ ] Approved data sources only (no unapproved scraping or shadow datasets)
- [ ] Data Classification completed for every source
- [ ] Access controls validated against the requesting application's actual users
- [ ] Sensitive-data handling requirements satisfied (control C-04)

### 3. Model
- [ ] Approved model/provider from the model gateway allow-list
- [ ] Model/version documented and pinned (control C-13)
- [ ] Security assessment completed (control C-08, C-09)

### 4. Testing
- [ ] Evaluation dataset completed (`data/test_cases.csv` coverage for this application)
- [ ] Testing Score ≥ 65
- [ ] Zero open `Severity = Critical` test failures

### 5. Human Oversight
- [ ] Oversight level assigned per `06-human-oversight-framework.md`
- [ ] Escalation process documented and routable (control C-19)

### 6. Operations
- [ ] Continuous monitoring implemented (`08-continuous-monitoring.md`)
- [ ] Incident process established
- [ ] Documentation complete (this checklist, on file, dated)

## Approval authority by risk tier (GOVERN 2.3)

| Risk Tier | Approval Required |
|---|---|
| LOW | Business Owner + Technical Owner sign-off |
| MODERATE | + Risk & Compliance AI Governance Lead sign-off |
| HIGH | + AI Governance Committee approval |
| CRITICAL | + AI Governance Committee approval + Executive Sponsor (CRO or CCO) |

## Outcome logic

| Condition | Outcome |
|---|---|
| Any gate unmet, or a critical test failure open | `Requires Remediation` |
| All gates met but Control Effectiveness below tier threshold, or still in Pilot | `Conditional Approval` |
| All six gates fully met | `Approved` |
| Committee determines risk cannot be reasonably mitigated | `Rejected` |

Conditional Approval permits continued limited-scope operation (e.g., pilot
user group, internal-only) while named remediation items close; it is not a
final state and is reassessed at the next scheduled checkpoint or in 90 days,
whichever is sooner.

## Decommissioning (GOVERN 1.7, MANAGE 2.4)

An application is decommissioned when: it reaches planned end-of-life, its
residual risk exceeds tolerance with no feasible mitigation, its vendor
model is deprecated with no approved successor, or the Committee determines
mitigation cost exceeds business value. Decommissioning requires: user and
downstream-dependency notice, migration plan (if a successor exists),
retention of documentation and logs per the recordkeeping requirement
(control C-22), and a closure entry in the inventory.

## Kill-switch criteria (MANAGE 2.4)

Any application can be immediately disabled by the AI Governance Program
Lead, without waiting for Committee session, if: a Critical-severity
security or data-exposure incident is confirmed, a regulator inquiry
specifically implicates the application, or production monitoring shows
Hallucination Rate or Human Override Rate more than double its
30-day rolling baseline (see `08-continuous-monitoring.md`).
