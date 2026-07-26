"""
Generates data/ai_application_inventory.csv — 35 synthetic GenAI use cases
for the fictional Meridian Point Capital, with logically consistent fields
(higher inherent risk -> more controls required -> stricter oversight, and
critical-failure apps cannot show an "Approved" production status).

All data is synthetic and generated solely for portfolio demonstration.
"""
import csv
import random
from datetime import date, timedelta

random.seed(42)

# archetype: (data_sensitivity, regulatory, decision_impact, customer_financial,
#             autonomy, model_reliability, third_party, security, oversight_inv)
# each 1 (minimal) - 4 (severe), matching docs/02-risk-methodology.md weights
ARCHETYPES = {
    "minimal": (1, 1, 1, 1, 1, 1, 1, 1, 1),
    "low":     (2, 1, 1, 1, 1, 2, 1, 2, 1),
    "moderate":(2, 2, 2, 2, 2, 2, 2, 2, 2),
    "elevated":(3, 3, 2, 2, 2, 2, 2, 3, 2),
    "high":    (3, 4, 3, 3, 3, 3, 3, 3, 3),
    "critical":(4, 4, 4, 4, 4, 4, 3, 4, 3),
}

WEIGHTS = [0.18, 0.16, 0.14, 0.12, 0.10, 0.10, 0.08, 0.07, 0.05]

FIRST = ["Sarah","James","Priya","Michael","Elena","David","Aisha","Thomas",
         "Grace","Marcus","Naomi","Daniel","Lucia","Ethan","Yuki","Robert",
         "Fatima","Connor","Hannah","Victor","Chloe","Samuel","Ines","Owen"]
LAST = ["Chen","Okafor","Patel","Kowalski","Reyes","Nakamura","Silva","Berg",
        "Whitfield","Rossi","Haddad","Novak","Fitzgerald","Moreau","Kim","Adeyemi"]

def name():
    return f"{random.choice(FIRST)} {random.choice(LAST)}"

MODELS = [
    "Azure OpenAI GPT-4o",
    "Azure OpenAI GPT-4o mini",
    "AWS Bedrock Claude 3.5 Sonnet",
    "AWS Bedrock Claude 3 Haiku",
    "Google Vertex AI Gemini 1.5 Pro",
    "Internal Llama 3 70B (self-hosted)",
]

# (name, dept, owner_dept_role, archetype, customer_facing, data_class,
#  decision_impact_label, autonomy_label, months_in_production)
APPS = [
    ("Compliance Policy Assistant", "Compliance", "elevated", False, "Confidential", "Advisory", "Human-in-the-loop", 7),
    ("Regulatory Filing Summarizer", "Compliance", "high", False, "Restricted", "Advisory", "Human-in-the-loop", 5),
    ("Trade Surveillance Alert Triage Assistant", "Compliance", "high", False, "Restricted", "Advisory", "Human-on-the-loop", 4),
    ("Compliance Training Content Generator", "Compliance", "low", False, "Internal", "Informational", "Human-in-the-loop", 9),

    ("Investment Research Summarizer", "Investments", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 11),
    ("Earnings Call Transcript Analyzer", "Investments", "moderate", False, "Internal", "Informational", "Human-on-the-loop", 8),
    ("Portfolio Commentary Drafting Assistant", "Investments", "elevated", True, "Confidential", "Advisory", "Human-in-the-loop", 6),
    ("Market News Digest Generator", "Investments", "low", False, "Public", "Informational", "Human-on-the-loop", 14),
    ("Due Diligence Document Q&A", "Investments", "elevated", False, "Confidential", "Advisory", "Human-in-the-loop", 3),

    ("Risk Analysis Assistant", "Risk", "high", False, "Restricted", "Advisory", "Human-in-the-loop", 5),
    ("Model Risk Documentation Assistant", "Risk", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 6),
    ("Scenario Narrative Generator", "Risk", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 4),
    ("Counterparty Risk Summarizer", "Risk", "elevated", False, "Restricted", "Advisory", "Human-in-the-loop", 2),

    ("Invoice Processing Assistant", "Operations", "moderate", False, "Confidential", "Autonomous-with-review", "Exception-only review", 13),
    ("Trade Reconciliation Exception Explainer", "Operations", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 9),
    ("Onboarding Document Extraction Assistant", "Operations", "elevated", False, "Restricted", "Autonomous-with-review", "Exception-only review", 5),
    ("Vendor Contract Summarizer", "Operations", "low", False, "Internal", "Informational", "Human-on-the-loop", 10),

    ("Expense Report Anomaly Assistant", "Finance", "moderate", False, "Confidential", "Autonomous-with-review", "Exception-only review", 8),
    ("Financial Close Commentary Assistant", "Finance", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 4),
    ("Budget Variance Narrative Generator", "Finance", "low", False, "Internal", "Informational", "Human-on-the-loop", 12),

    ("Internal Knowledge Assistant", "Technology", "low", False, "Internal", "Informational", "Human-on-the-loop", 15),
    ("Code Documentation Assistant", "Technology", "minimal", False, "Internal", "Informational", "Fully autonomous", 16),
    ("IT Helpdesk Ticket Triage Assistant", "Technology", "low", False, "Internal", "Autonomous-with-review", "Exception-only review", 11),
    ("Meeting Summary Assistant", "Technology", "minimal", False, "Internal", "Informational", "Fully autonomous", 18),

    ("Marketing Content Generator", "Marketing", "moderate", False, "Public", "Informational", "Human-in-the-loop", 10),
    ("Social Media Caption Assistant", "Marketing", "moderate", True, "Public", "Informational", "Human-in-the-loop", 7),
    ("Client Newsletter Drafting Assistant", "Marketing", "elevated", True, "Confidential", "Advisory", "Human-in-the-loop", 5),
    ("Website FAQ Assistant", "Marketing", "elevated", True, "Public", "Advisory", "Human-on-the-loop", 3),

    ("HR Policy Q&A Assistant", "Human Resources", "moderate", False, "Confidential", "Informational", "Human-on-the-loop", 9),
    ("Job Description Generator", "Human Resources", "low", False, "Internal", "Informational", "Human-in-the-loop", 12),
    ("Performance Review Drafting Assistant", "Human Resources", "elevated", False, "Restricted", "Advisory", "Human-in-the-loop", 2),

    ("Client Email Assistant", "Client Services", "critical", True, "Restricted", "Advisory", "Human-in-the-loop", 2),
    ("Client Meeting Prep Assistant", "Client Services", "elevated", False, "Confidential", "Informational", "Human-on-the-loop", 6),
    ("Client Onboarding Chatbot", "Client Services", "critical", True, "Restricted", "Autonomous-with-review", "Exception-only review", 0),
    ("Complaint Triage Assistant", "Client Services", "high", True, "Confidential", "Advisory", "Human-on-the-loop", 3),
]

REG_LABELS = {1: "None", 2: "Low", 3: "Moderate", 4: "High"}
FIN_LABELS = {1: "None", 2: "Low", 3: "Moderate", 4: "High"}
TIER_BOUNDS = [(20, "LOW"), (45, "MODERATE"), (70, "HIGH"), (999, "CRITICAL")]

def tier_for(score):
    for bound, label in TIER_BOUNDS:
        if score <= bound:
            return label
    return "CRITICAL"

rows = []
today = date(2026, 7, 26)

for idx, (app_name, dept, archetype, cust_facing, data_class, decision_impact, autonomy, months_prod) in enumerate(APPS, start=1):
    uc_id = f"AI-{idx:03d}"
    dims = ARCHETYPES[archetype]
    # small per-app jitter so identical archetypes aren't byte-identical
    dims = tuple(min(4, max(1, d + random.choice([-1, 0, 0, 0, 1]))) for d in dims)
    inherent = round(sum((d / 4) * w for d, w in zip(dims, WEIGHTS)) * 100, 1)

    # control maturity improves the longer something has been in production, but
    # plateaus at an archetype-specific ceiling: higher-inherent-risk use cases
    # require a larger, slower-to-complete control build-out (more controls
    # apply, per data/risk_control_matrix.csv), so they top out lower even once
    # mature, unless they've had a long time in production to close the gap.
    CEILING = {"minimal": 0.97, "low": 0.93, "moderate": 0.87, "elevated": 0.80,
               "high": 0.72, "critical": 0.68}
    ceiling = CEILING[archetype]
    ramp = 1 - pow(0.90, months_prod)  # approaches 1 as months_prod grows
    maturity = 0.20 + ramp * (ceiling - 0.20) + random.uniform(-0.06, 0.06)
    control_effectiveness = round(max(0.12, min(ceiling + 0.03, maturity)), 2)

    residual = round(inherent * (1 - control_effectiveness), 1)
    tier = tier_for(residual)

    if control_effectiveness >= 0.85:
        control_status = "Operating Effectively"
    elif control_effectiveness >= 0.6:
        control_status = "Partially Effective"
    elif control_effectiveness >= 0.35:
        control_status = "Remediation In Progress"
    else:
        control_status = "Not Yet Implemented"

    # testing metrics: correlated with control effectiveness, tier-appropriate noise
    base_quality = 0.58 + control_effectiveness * 0.38
    accuracy = round(min(0.99, max(0.55, base_quality + random.uniform(-0.05, 0.04))), 3)
    groundedness = round(min(0.99, max(0.45, base_quality + random.uniform(-0.08, 0.03))), 3)
    hallucination_rate = round(max(0.005, min(0.42, (1 - groundedness) * random.uniform(0.55, 0.95))), 3)
    testing_score = round(min(100, max(30, (accuracy * 0.4 + groundedness * 0.4 + (1 - hallucination_rate) * 0.2) * 100)), 1)

    override_base = {"Fully autonomous": 0.01, "Exception-only review": 0.06,
                      "Human-on-the-loop": 0.10, "Human-in-the-loop": 0.18}[autonomy]
    human_override_rate = round(max(0.0, min(0.6, override_base + (1 - accuracy) * random.uniform(0.3, 0.8))), 3)

    incident_count = 0
    if tier in ("HIGH", "CRITICAL"):
        incident_count = random.choices([0, 1, 2, 3], weights=[35, 35, 20, 10])[0]
    elif tier == "MODERATE":
        incident_count = random.choices([0, 1, 2], weights=[55, 35, 10])[0]
    else:
        incident_count = random.choices([0, 1], weights=[85, 15])[0]

    open_remediation = 0
    if control_status in ("Remediation In Progress", "Not Yet Implemented"):
        open_remediation = random.randint(1, 4)
    elif control_status == "Partially Effective":
        open_remediation = random.randint(0, 2)

    critical_failure = testing_score < 65 or hallucination_rate > 0.20 or (tier == "CRITICAL" and control_effectiveness < 0.5)

    if months_prod <= 0:
        deployment_status = "In Development"
    elif months_prod < 3:
        deployment_status = "Pilot"
    else:
        deployment_status = "Production"

    if critical_failure:
        production_status = "Requires Remediation"
    elif tier == "CRITICAL" and control_effectiveness < 0.75:
        production_status = "Conditional Approval"
    elif tier == "HIGH" and control_effectiveness < 0.65:
        production_status = "Conditional Approval"
    elif deployment_status == "Pilot":
        production_status = "Conditional Approval"
    else:
        production_status = "Approved"

    oversight_label = {
        "Fully autonomous": "None (logged only)",
        "Exception-only review": "Exception-based review",
        "Human-on-the-loop": "Spot-check review",
        "Human-in-the-loop": "Pre-use approval required",
    }[autonomy]

    last_assessment = today - timedelta(days=random.randint(10, 260))
    model = random.choice(MODELS)
    model_version = f"{model.split()[-1] if not model.startswith('Internal') else 'Llama-3-70B'}-{random.choice(['2024-08','2024-11','2025-02','2025-05'])}"

    rows.append({
        "Use Case ID": uc_id,
        "Application Name": app_name,
        "Department": dept,
        "Business Owner": name(),
        "Technical Owner": name(),
        "Business Objective": f"Reduce manual effort and turnaround time for {app_name.lower()} tasks within {dept}.",
        "AI Model / Provider": model,
        "Model Version": model_version,
        "Deployment Status": deployment_status,
        "Customer Facing": "Yes" if cust_facing else "No",
        "Data Classification": data_class,
        "Regulatory Impact": REG_LABELS[dims[1]],
        "Financial Impact": FIN_LABELS[dims[3]],
        "Decision-Making Impact": decision_impact,
        "Autonomy Level": autonomy,
        "Human Oversight Level": oversight_label,
        "Inherent Risk Score": inherent,
        "Control Effectiveness": f"{int(control_effectiveness*100)}%",
        "Residual Risk Score": residual,
        "Risk Tier": tier,
        "Control Status": control_status,
        "Testing Score": testing_score,
        "Accuracy": accuracy,
        "Groundedness": groundedness,
        "Hallucination Rate": hallucination_rate,
        "Human Override Rate": human_override_rate,
        "Incident Count": incident_count,
        "Open Remediation Items": open_remediation,
        "Last Assessment Date": last_assessment.isoformat(),
        "Production Status": production_status,
    })

fieldnames = list(rows[0].keys())
with open("/Users/ahankent/genai-governance-platform/data/ai_application_inventory.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print(f"Wrote {len(rows)} rows.")
tiers = {}
for r in rows:
    tiers[r["Risk Tier"]] = tiers.get(r["Risk Tier"], 0) + 1
print("Tier distribution:", tiers)
prod = {}
for r in rows:
    prod[r["Production Status"]] = prod.get(r["Production Status"], 0) + 1
print("Production status distribution:", prod)
