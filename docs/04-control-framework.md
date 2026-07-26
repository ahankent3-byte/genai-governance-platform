# AI Risk & Control Framework

The control library lives in [`data/risk_control_matrix.csv`](../data/risk_control_matrix.csv)
(24 risk/control pairs across the eight categories in
[`02-risk-methodology.md`](02-risk-methodology.md)). This document explains
how the matrix is structured and used.

## Matrix schema

| Field | Meaning |
|---|---|
| `RiskID` / `Risk` / `Category` / `RiskDescription` | The risk being controlled |
| `Inherent` | Inherent severity of this risk in isolation (Low/Moderate/High/Critical) |
| `ControlID` / `ControlDescription` | The control that mitigates it |
| `ControlType` | Preventive, Detective, or Corrective |
| `ControlOwner` | Accountable role (see RACI in `01-governance-framework.md`) |
| `TestingMethod` | How the control's operation is verified, mapped to a MEASURE subcategory |
| `Evidence` | What an auditor would review to confirm the control operated |
| `Effectiveness` | Strong / Adequate / Developing / Weak, from the most recent test |
| `Residual` | Residual severity of this specific risk after the control |
| `Remediation` | Open action item, if any |
| `Status` | Operating Effectively / Partially Effective / Remediation In Progress / Not Yet Implemented |
| `NIST` | AI RMF subcategory(ies) this control primarily operationalizes |

## Effective challenge (GOVERN 4.1)

Controls are not self-certified by the team that built the application.
Testing evidence for every `HIGH` and `CRITICAL` tier control is reviewed by
a reviewer who was **not** part of that application's build team — the
project's operationalization of NIST's "effective challenge" and
three-lines-of-defense concepts referenced in the GOVERN 4.1 "About" text.

## How the matrix drives per-application control status

An application's inventory field `Control Effectiveness` is the
weighted average of `Effectiveness` across every control row whose `Category`
applies to that application's risk profile (e.g., a customer-facing
application inherits Output Integrity, Data & Privacy, Security, Regulatory /
Compliance, and Human Oversight controls; a purely internal productivity tool
inherits a narrower set). `Residual Risk Score` in the inventory
(`02-risk-methodology.md`) is computed from this effectiveness figure, not
the other way around — controls are the input, risk tier is the output.

## Currently open items (as of this snapshot)

Five controls are below "Operating Effectively": **C-05** (data-residency
gateway config drift), **C-07** (prompt-injection pattern coverage — see
`data/test_cases.csv` category "Prompt Injection", 8/10 passing), **C-10**
(bias evaluation proxy coverage), **C-15** (secondary-provider failover), and
**C-21** (licensed-professional sign-off gate for two Client Services
applications). These map directly to the `Requires Remediation` and
`Conditional Approval` applications in the inventory and are tracked to
closure in `08-continuous-monitoring.md`.
