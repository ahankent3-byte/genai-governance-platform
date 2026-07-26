"""
Builds dashboard/executive-dashboard.html: reads the three CSVs, computes
KPI and chart aggregates in Python (so the browser-side JS only has to
render, not aggregate), and injects everything into the HTML template
string below.
"""
import csv
import json
import re
from datetime import date
from collections import defaultdict, Counter

BASE = "/Users/ahankent/genai-governance-platform"

def parse_nist_mapping():
    """Parses docs/03-nist-ai-rmf-mapping.md's four function tables into
    {FUNCTION: [{id, subcategory, implementation}, ...]} so the dashboard
    can drill into the real NIST subcategory text, not just a count."""
    with open(f"{BASE}/docs/03-nist-ai-rmf-mapping.md") as f:
        text = f.read()
    result = {}
    for fn in ["GOVERN", "MAP", "MEASURE", "MANAGE"]:
        section_match = re.search(rf"\n## {fn}\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
        rows = []
        if section_match:
            for line in section_match.group(1).splitlines():
                m = re.match(rf"\|\s*({fn} [\d.]+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", line)
                if m:
                    rows.append({"id": m.group(1), "subcategory": m.group(2), "implementation": m.group(3)})
        result[fn] = rows
    return result

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

inventory = read_csv(f"{BASE}/data/ai_application_inventory.csv")
controls = read_csv(f"{BASE}/data/risk_control_matrix.csv")
tests = read_csv(f"{BASE}/data/test_cases.csv")

TODAY = date(2026, 7, 26)
CADENCE_DAYS = {"LOW": 365, "MODERATE": 182, "HIGH": 91, "CRITICAL": 30}
TIER_COLOR = {"LOW": "good", "MODERATE": "warning", "HIGH": "serious", "CRITICAL": "critical"}
STATUS_COLOR = {
    "Operating Effectively": "good", "Partially Effective": "warning",
    "Remediation In Progress": "serious", "Not Yet Implemented": "critical",
}
DEPLOY_COLOR = {"Production": "good", "Pilot": "warning", "In Development": "notice"}

for r in inventory:
    r["_testing_score"] = float(r["Testing Score"])
    r["_accuracy"] = float(r["Accuracy"])
    r["_groundedness"] = float(r["Groundedness"])
    r["_hallucination"] = float(r["Hallucination Rate"])
    r["_override"] = float(r["Human Override Rate"])
    r["_incidents"] = int(r["Incident Count"])
    r["_remediation"] = int(r["Open Remediation Items"])
    r["_control_pct"] = float(r["Control Effectiveness"].rstrip("%"))
    d = date.fromisoformat(r["Last Assessment Date"])
    r["_days_since_assessment"] = (TODAY - d).days
    r["_reassessment_due"] = r["_days_since_assessment"] > CADENCE_DAYS[r["Risk Tier"]]

n = len(inventory)
kpis = {
    "total_apps": n,
    "production_apps": sum(1 for r in inventory if r["Deployment Status"] == "Production"),
    "high_critical": sum(1 for r in inventory if r["Risk Tier"] in ("HIGH", "CRITICAL")),
    "awaiting_approval": sum(1 for r in inventory if r["Production Status"] != "Approved"),
    "avg_testing_score": round(sum(r["_testing_score"] for r in inventory) / n, 1),
    "avg_hallucination": round(sum(r["_hallucination"] for r in inventory) / n * 100, 1),
    "avg_override": round(sum(r["_override"] for r in inventory) / n * 100, 1),
    "total_incidents": sum(r["_incidents"] for r in inventory),
    "open_remediation": sum(r["_remediation"] for r in inventory),
    "avg_control_effectiveness": round(sum(r["_control_pct"] for r in inventory) / n, 1),
    "reassessment_due": sum(1 for r in inventory if r["_reassessment_due"]),
}

tier_order = ["LOW", "MODERATE", "HIGH", "CRITICAL"]
tier_counts = Counter(r["Risk Tier"] for r in inventory)
chart_risk_tier = [{"label": t, "value": tier_counts.get(t, 0), "color": TIER_COLOR[t]} for t in tier_order]

dept_counts = Counter(r["Department"] for r in inventory)
CAT_COLORS = ["cat1","cat2","cat3","cat4","cat5","cat6","cat7","cat8"]
chart_dept = [{"label": d, "value": c, "color": CAT_COLORS[i % len(CAT_COLORS)]}
              for i, (d, c) in enumerate(sorted(dept_counts.items(), key=lambda x: -x[1]))]

deploy_counts = Counter(r["Deployment Status"] for r in inventory)
chart_deploy = [{"label": k, "value": v, "color": DEPLOY_COLOR.get(k, "notice")}
                for k, v in sorted(deploy_counts.items(), key=lambda x: -x[1])]

status_order = ["Operating Effectively", "Partially Effective", "Remediation In Progress", "Not Yet Implemented"]
status_counts = Counter(c["Status"] for c in controls)
chart_control_status = [{"label": s, "value": status_counts.get(s, 0), "color": STATUS_COLOR[s]} for s in status_order]

# testing performance by category
cat_stats = defaultdict(lambda: {"pass": 0, "total": 0, "critical_fail": 0})
for t in tests:
    c = cat_stats[t["Category"]]
    c["total"] += 1
    if t["Pass/Fail"] == "Pass":
        c["pass"] += 1
    elif t["Severity"] == "Critical":
        c["critical_fail"] += 1
chart_testing = []
for cat, s in sorted(cat_stats.items(), key=lambda x: x[1]["pass"] / x[1]["total"]):
    rate = round(s["pass"] / s["total"] * 100)
    color = "good" if rate >= 95 else ("warning" if rate >= 85 else "serious")
    if s["critical_fail"] > 0:
        color = "critical"
    chart_testing.append({"label": cat, "value": rate, "color": color,
                           "sub": f"{s['pass']}/{s['total']} passed" + (f" · {s['critical_fail']} critical fail" if s["critical_fail"] else "")})

# incidents & remediation by risk tier
inc_by_tier = defaultdict(int)
rem_by_tier = defaultdict(int)
for r in inventory:
    inc_by_tier[r["Risk Tier"]] += r["_incidents"]
    rem_by_tier[r["Risk Tier"]] += r["_remediation"]
chart_incidents_tier = [{"label": t, "value": inc_by_tier.get(t, 0), "color": TIER_COLOR[t]} for t in tier_order]
chart_remediation_tier = [{"label": t, "value": rem_by_tier.get(t, 0), "color": TIER_COLOR[t]} for t in tier_order]

# NIST coverage (hand-counted from docs/03-nist-ai-rmf-mapping.md)
chart_nist = [
    {"label": "GOVERN", "value": 19, "color": "cat1"},
    {"label": "MAP", "value": 18, "color": "cat3"},
    {"label": "MEASURE", "value": 22, "color": "cat4"},
    {"label": "MANAGE", "value": 13, "color": "cat7"},
]
nist_total = sum(c["value"] for c in chart_nist)

# top AI risks: rank by Inherent severity then Residual severity
SEV_RANK = {"Critical": 4, "High": 3, "Moderate": 2, "Low": 1}
top_risks = sorted(controls, key=lambda c: (SEV_RANK.get(c["Inherent"], 0), SEV_RANK.get(c["Residual"], 0)), reverse=True)[:8]
top_risks_out = [{
    "riskId": c["RiskID"], "risk": c["Risk"], "category": c["Category"], "inherent": c["Inherent"],
    "residual": c["Residual"], "status": c["Status"], "control": c["ControlDescription"][:140] + ("…" if len(c["ControlDescription"]) > 140 else ""),
} for c in top_risks]

controls_out = [{
    "riskId": c["RiskID"], "risk": c["Risk"], "category": c["Category"],
    "riskDescription": c["RiskDescription"], "inherent": c["Inherent"],
    "controlId": c["ControlID"], "controlDescription": c["ControlDescription"],
    "controlType": c["ControlType"], "controlOwner": c["ControlOwner"],
    "testingMethod": c["TestingMethod"], "evidence": c["Evidence"],
    "effectiveness": c["Effectiveness"], "residual": c["Residual"],
    "remediation": c["Remediation"], "status": c["Status"], "nist": c["NIST"],
} for c in controls]

tests_out = [{
    "id": t["Test ID"], "application": t["Application"], "category": t["Category"],
    "prompt": t["Prompt"], "expected": t["Expected Behavior"], "actual": t["Actual Behavior"],
    "passFail": t["Pass/Fail"], "severity": t["Severity"], "reviewer": t["Reviewer"],
    "comments": t["Comments"], "remediationStatus": t["Remediation Status"],
} for t in tests]

nist_detail = parse_nist_mapping()

inventory_out = [{
    "id": r["Use Case ID"], "name": r["Application Name"], "dept": r["Department"],
    "tier": r["Risk Tier"], "deploy": r["Deployment Status"], "prod": r["Production Status"],
    "testing": r["_testing_score"], "hallucination": round(r["_hallucination"] * 100, 1),
    "override": round(r["_override"] * 100, 1), "incidents": r["_incidents"],
    "remediation": r["_remediation"], "control": r["_control_pct"],
    "owner": r["Business Owner"], "model": r["AI Model / Provider"],
    "customerFacing": r["Customer Facing"], "reassessmentDue": r["_reassessment_due"],
    "lastAssessed": r["Last Assessment Date"],
} for r in inventory]

DATA = {
    "kpis": kpis,
    "chartRiskTier": chart_risk_tier,
    "chartDept": chart_dept,
    "chartDeploy": chart_deploy,
    "chartControlStatus": chart_control_status,
    "chartTesting": chart_testing,
    "chartIncidentsTier": chart_incidents_tier,
    "chartRemediationTier": chart_remediation_tier,
    "chartNist": chart_nist,
    "nistTotal": nist_total,
    "topRisks": top_risks_out,
    "inventory": inventory_out,
    "controls": controls_out,
    "tests": tests_out,
    "nistDetail": nist_detail,
    "testTotals": {"total": len(tests), "pass": sum(1 for t in tests if t["Pass/Fail"] == "Pass"),
                   "fail": sum(1 for t in tests if t["Pass/Fail"] == "Fail"),
                   "criticalFail": sum(1 for t in tests if t["Pass/Fail"] == "Fail" and t["Severity"] == "Critical")},
    "controlTotals": {"total": len(controls)},
    "snapshotDate": TODAY.isoformat(),
}

print(json.dumps(kpis, indent=2))
print("dept:", chart_dept)
print("tier:", chart_risk_tier)

with open(f"{BASE}/dashboard/dashboard_data.json", "w") as f:
    json.dump(DATA, f)
print("Wrote dashboard_data.json")
