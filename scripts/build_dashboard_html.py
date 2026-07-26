"""
Injects dashboard/dashboard_data.json into the dashboard HTML template
string below and writes dashboard/executive-dashboard.html.
Run build_dashboard.py first to (re)generate dashboard_data.json.
"""
import json

with open("/Users/ahankent/genai-governance-platform/dashboard/dashboard_data.json") as f:
    DATA = json.load(f)

DATA_JSON = json.dumps(DATA)

HTML = r"""<title>Executive AI Governance Dashboard — Meridian Point Capital</title>
<style>
  :root{
    color-scheme: light;
    --paper: #EFF1EC; --plane: #E7E9E3; --surface: #FBFBF9; --surface-raised: #FFFFFF;
    --ink-900: #151A18; --ink-700: #3C4642; --ink-500: #5C6660; --ink-400: #7C8680;
    --hairline: rgba(21,26,24,0.12); --hairline-strong: rgba(21,26,24,0.22);
    --accent: #1F6F6B; --accent-ink: #0F3E3B; --accent-wash: rgba(31,111,107,0.10); --accent-wash-strong: rgba(31,111,107,0.18);
    --good: #0ca30c; --warning: #c98200; --serious: #d1683f; --critical: #d03b3b;
    --good-wash: rgba(12,163,12,0.12); --warning-wash: rgba(201,130,0,0.13); --serious-wash: rgba(209,104,63,0.13); --critical-wash: rgba(208,59,59,0.12);
    --cat1:#2a78d6; --cat2:#eb6834; --cat3:#1baf7a; --cat4:#eda100; --cat5:#e87ba4; --cat6:#008300; --cat7:#4a3aa7; --cat8:#e34948;
    --font-serif: ui-serif, "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, "Times New Roman", serif;
    --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    --font-mono: ui-monospace, "SF Mono", "Cascadia Code", Menlo, Consolas, monospace;
  }
  @media (prefers-color-scheme: dark){
    :root:where(:not([data-theme="light"])){
      color-scheme: dark;
      --paper: #0D1512; --plane: #0A100D; --surface: #131D19; --surface-raised: #16211C;
      --ink-900: #F1F4F2; --ink-700: #C7D0CA; --ink-500: #99A49D; --ink-400: #71807A;
      --hairline: rgba(255,255,255,0.11); --hairline-strong: rgba(255,255,255,0.20);
      --accent: #45B0A6; --accent-ink: #A9E8E0; --accent-wash: rgba(69,176,166,0.14); --accent-wash-strong: rgba(69,176,166,0.24);
      --good: #4bc24b; --warning: #f0aa30; --serious: #f0916b; --critical: #ec6b6b;
      --good-wash: rgba(75,194,75,0.14); --warning-wash: rgba(240,170,48,0.14); --serious-wash: rgba(240,145,107,0.14); --critical-wash: rgba(236,107,107,0.14);
      --cat1:#3987e5; --cat2:#d95926; --cat3:#199e70; --cat4:#c98500; --cat5:#d55181; --cat6:#3fae3f; --cat7:#9085e9; --cat8:#e66767;
    }
  }
  :root[data-theme="dark"]{
    color-scheme: dark;
    --paper: #0D1512; --plane: #0A100D; --surface: #131D19; --surface-raised: #16211C;
    --ink-900: #F1F4F2; --ink-700: #C7D0CA; --ink-500: #99A49D; --ink-400: #71807A;
    --hairline: rgba(255,255,255,0.11); --hairline-strong: rgba(255,255,255,0.20);
    --accent: #45B0A6; --accent-ink: #A9E8E0; --accent-wash: rgba(69,176,166,0.14); --accent-wash-strong: rgba(69,176,166,0.24);
    --good: #4bc24b; --warning: #f0aa30; --serious: #f0916b; --critical: #ec6b6b;
    --good-wash: rgba(75,194,75,0.14); --warning-wash: rgba(240,170,48,0.14); --serious-wash: rgba(240,145,107,0.14); --critical-wash: rgba(236,107,107,0.14);
    --cat1:#3987e5; --cat2:#d95926; --cat3:#199e70; --cat4:#c98500; --cat5:#d55181; --cat6:#3fae3f; --cat7:#9085e9; --cat8:#e66767;
  }
  :root[data-theme="light"]{
    color-scheme: light;
    --paper: #EFF1EC; --plane: #E7E9E3; --surface: #FBFBF9; --surface-raised: #FFFFFF;
    --ink-900: #151A18; --ink-700: #3C4642; --ink-500: #5C6660; --ink-400: #7C8680;
    --hairline: rgba(21,26,24,0.12); --hairline-strong: rgba(21,26,24,0.22);
    --accent: #1F6F6B; --accent-ink: #0F3E3B; --accent-wash: rgba(31,111,107,0.10); --accent-wash-strong: rgba(31,111,107,0.18);
    --good: #0ca30c; --warning: #c98200; --serious: #d1683f; --critical: #d03b3b;
    --good-wash: rgba(12,163,12,0.12); --warning-wash: rgba(201,130,0,0.13); --serious-wash: rgba(209,104,63,0.13); --critical-wash: rgba(208,59,59,0.12);
    --cat1:#2a78d6; --cat2:#eb6834; --cat3:#1baf7a; --cat4:#eda100; --cat5:#e87ba4; --cat6:#008300; --cat7:#4a3aa7; --cat8:#e34948;
  }
  *{box-sizing:border-box;}
  html,body{margin:0;padding:0;}
  body{background:var(--plane); color:var(--ink-900); font-family:var(--font-sans); -webkit-font-smoothing:antialiased; line-height:1.5;}
  @media (prefers-reduced-motion: reduce){ *{animation-duration:.001ms !important; transition-duration:.001ms !important;} }
  ::selection{background:var(--accent-wash-strong);}

  .page{max-width:1180px; margin:0 auto; padding:36px 22px 90px;}

  .masthead{display:flex; justify-content:space-between; align-items:flex-end; gap:20px; flex-wrap:wrap; padding-bottom:20px; border-bottom:1px solid var(--hairline); margin-bottom:24px;}
  .eyebrow{font-family:var(--font-mono); font-size:11.5px; letter-spacing:.12em; text-transform:uppercase; color:var(--accent); font-weight:600; display:flex; align-items:center; gap:8px;}
  .eyebrow::before{content:""; width:6px; height:6px; border-radius:50%; background:var(--accent); display:inline-block;}
  h1{font-family:var(--font-serif); font-weight:500; font-size:clamp(24px,3.2vw,32px); line-height:1.15; letter-spacing:-.01em; margin:8px 0 0; text-wrap:balance;}
  .snapshot{font-family:var(--font-mono); font-size:11.5px; color:var(--ink-400); text-align:right;}
  .snapshot b{color:var(--ink-700); font-weight:600;}
  .disclaimer-line{font-size:12px; color:var(--ink-400); max-width:60ch; margin-top:4px;}

  .kpi-grid{display:grid; grid-template-columns:repeat(4, 1fr); gap:12px; margin-bottom:30px;}
  @media (max-width:920px){ .kpi-grid{grid-template-columns:repeat(2,1fr);} }
  @media (max-width:520px){ .kpi-grid{grid-template-columns:1fr;} }
  .kpi{
    background:var(--surface-raised); border:1px solid var(--hairline); border-radius:12px; padding:14px 16px;
    box-shadow:0 1px 2px rgba(21,26,24,.05); cursor:pointer; position:relative;
    transition:box-shadow .15s ease, border-color .15s ease, transform .08s ease;
  }
  .kpi:hover{box-shadow:0 2px 4px rgba(21,26,24,.06), 0 10px 26px -14px rgba(21,26,24,.28); border-color:var(--hairline-strong);}
  .kpi:active{transform:scale(0.985);}
  .kpi:focus-visible{outline:2px solid var(--accent); outline-offset:2px;}
  .kpi .drill{position:absolute; top:12px; right:12px; color:var(--ink-400); opacity:.6;}
  .kpi:hover .drill{opacity:1; color:var(--accent);}
  .kpi .label{font-family:var(--font-mono); font-size:10px; letter-spacing:.06em; text-transform:uppercase; color:var(--ink-400); font-weight:700; padding-right:16px;}
  .kpi .value{font-family:var(--font-serif); font-size:26px; font-weight:600; color:var(--ink-900); margin-top:4px; font-variant-numeric:tabular-nums;}
  .kpi .sub{font-size:11.5px; color:var(--ink-500); margin-top:2px;}
  .kpi .value.good{color:var(--good);} .kpi .value.warning{color:var(--warning);}
  .kpi .value.serious{color:var(--serious);} .kpi .value.critical{color:var(--critical);}
  .kpi.tier-tile{cursor:default;}
  .kpi.tier-tile:hover{box-shadow:0 1px 2px rgba(21,26,24,.05); border-color:var(--hairline);}
  .kpi.tier-tile .chips{display:flex; gap:6px; margin-top:8px; flex-wrap:wrap;}
  .tier-chip{font-family:var(--font-mono); font-size:10.5px; font-weight:700; padding:3px 8px; border-radius:999px; display:flex; align-items:center; gap:5px; cursor:pointer; border:1px solid transparent; transition:border-color .1s ease;}
  .tier-chip:hover{border-color:currentColor;}
  .tier-chip:focus-visible{outline:2px solid var(--accent); outline-offset:1px;}
  .tier-chip .dot{width:6px; height:6px; border-radius:50%;}

  .panel-grid{display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;}
  @media (max-width:860px){ .panel-grid{grid-template-columns:1fr;} }
  .panel{background:var(--surface-raised); border:1px solid var(--hairline); border-radius:12px; padding:18px 20px; box-shadow:0 1px 2px rgba(21,26,24,.05); margin-bottom:16px;}
  .panel.full{grid-column:1 / -1;}
  .panel h2{font-family:var(--font-serif); font-size:15.5px; font-weight:600; margin:0 0 3px;}
  .panel .panel-sub{font-size:11.5px; color:var(--ink-500); margin:0 0 14px;}
  .panel .panel-sub .hint{color:var(--ink-400); font-style:italic;}

  .bar-row{display:grid; grid-template-columns:130px 1fr 56px; align-items:center; gap:10px; margin-bottom:9px; font-size:12px; border-radius:6px; padding:2px 4px; margin-left:-4px; margin-right:-4px;}
  .bar-row.clickable{cursor:pointer; transition:background .1s ease;}
  .bar-row.clickable:hover{background:var(--accent-wash);}
  .bar-row.clickable:hover .lbl{color:var(--accent-ink);}
  .bar-row.clickable:focus-visible{outline:2px solid var(--accent); outline-offset:1px;}
  .bar-row .lbl{color:var(--ink-700); white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}
  .bar-track{height:16px; background:var(--plane); border-radius:4px; overflow:hidden; position:relative;}
  .bar-fill{height:100%; border-radius:4px 0 0 4px; min-width:3px;}
  .bar-row .val{font-family:var(--font-mono); font-size:11px; color:var(--ink-500); text-align:right; font-variant-numeric:tabular-nums;}
  .bar-row .sub{font-size:10px; color:var(--ink-400); grid-column:2 / span 1; margin-top:-4px;}

  .legend{display:flex; gap:14px; flex-wrap:wrap; font-size:11px; color:var(--ink-500); margin-top:10px;}
  .legend .item{display:flex; align-items:center; gap:5px;}
  .legend .dot{width:8px; height:8px; border-radius:50%;}

  table.risks{width:100%; border-collapse:collapse; font-size:12.5px;}
  table.risks th{font-family:var(--font-mono); font-size:10px; text-transform:uppercase; letter-spacing:.05em; color:var(--ink-400); text-align:left; padding:0 10px 8px; border-bottom:1px solid var(--hairline-strong); font-weight:700;}
  table.risks td{padding:9px 10px; border-bottom:1px solid var(--hairline); color:var(--ink-700); vertical-align:top;}
  table.risks tr:last-child td{border-bottom:none;}
  table.risks tbody tr{cursor:pointer; transition:background .1s ease;}
  table.risks tbody tr:hover{background:var(--accent-wash);}
  table.risks tbody tr:focus-visible{outline:2px solid var(--accent); outline-offset:-2px;}
  .sev-chip{font-family:var(--font-mono); font-size:10px; font-weight:700; padding:2px 8px; border-radius:999px; white-space:nowrap;}

  .nist-callout{display:flex; align-items:center; gap:14px; margin-bottom:14px; padding:10px 14px; background:var(--accent-wash); border-radius:9px;}
  .nist-callout .big{font-family:var(--font-serif); font-size:22px; font-weight:600; color:var(--accent-ink);}
  .nist-callout .txt{font-size:12px; color:var(--ink-700);}

  .filters{display:flex; gap:10px; flex-wrap:wrap; margin-bottom:14px; align-items:center;}
  .filters select, .filters input{
    font-family:var(--font-sans); font-size:12.5px; padding:7px 10px; border-radius:7px;
    border:1px solid var(--hairline-strong); background:var(--surface); color:var(--ink-900);
  }
  .filters input{flex:1; min-width:180px;}
  .filters .count{font-family:var(--font-mono); font-size:11px; color:var(--ink-400); margin-left:auto;}

  .table-wrap{overflow-x:auto;}
  table.inv{width:100%; border-collapse:collapse; font-size:12px; min-width:920px;}
  table.inv th{font-family:var(--font-mono); font-size:9.5px; text-transform:uppercase; letter-spacing:.04em; color:var(--ink-400); text-align:left; padding:0 8px 8px; border-bottom:1px solid var(--hairline-strong); font-weight:700; cursor:pointer; white-space:nowrap;}
  table.inv th:hover{color:var(--accent-ink);}
  table.inv td{padding:7px 8px; border-bottom:1px solid var(--hairline); color:var(--ink-700); white-space:nowrap;}
  table.inv tr:hover td{background:var(--accent-wash);}
  .chip{font-family:var(--font-mono); font-size:10px; font-weight:700; padding:2px 7px; border-radius:999px; display:inline-block;}
  .num{font-variant-numeric:tabular-nums; text-align:right;}

  footer.foot{margin-top:26px; padding-top:16px; border-top:1px solid var(--hairline); font-size:11.5px; color:var(--ink-400);}

  /* ---------- tooltip ---------- */
  [data-tip]{ }
  .gv-tooltip{
    position:fixed; z-index:900; max-width:280px; background:#151A18; color:#F2F4F1;
    font-family:var(--font-sans); font-size:11.5px; line-height:1.42; padding:8px 11px; border-radius:8px;
    box-shadow:0 10px 28px -10px rgba(0,0,0,.5); border:1px solid rgba(255,255,255,.08);
    pointer-events:none; opacity:0; transform:translateY(2px); transition:opacity .1s ease, transform .1s ease;
  }
  .gv-tooltip.show{opacity:1; transform:translateY(0);}

  /* ---------- modal ---------- */
  .modal-backdrop{
    position:fixed; inset:0; background:rgba(10,14,12,.55); display:flex; align-items:center; justify-content:center;
    padding:24px; z-index:1000; opacity:0; pointer-events:none; transition:opacity .15s ease;
  }
  .modal-backdrop.open{opacity:1; pointer-events:auto;}
  .modal{
    background:var(--surface-raised); border-radius:14px; box-shadow:0 24px 60px -20px rgba(0,0,0,.45);
    width:100%; max-width:960px; max-height:84vh; display:flex; flex-direction:column; overflow:hidden;
    border:1px solid var(--hairline); transform:translateY(10px); transition:transform .15s ease;
  }
  .modal-backdrop.open .modal{transform:translateY(0);}
  .modal-header{display:flex; justify-content:space-between; align-items:flex-start; gap:14px; padding:18px 22px; border-bottom:1px solid var(--hairline); flex:0 0 auto;}
  .modal-eyebrow{font-family:var(--font-mono); font-size:10px; text-transform:uppercase; letter-spacing:.08em; color:var(--accent); font-weight:700;}
  .modal-header h3{font-family:var(--font-serif); font-size:17px; font-weight:600; margin:3px 0 4px; color:var(--ink-900);}
  .modal-header p{font-size:12px; color:var(--ink-500); margin:0; max-width:64ch;}
  .modal-close{background:var(--plane); border:1px solid var(--hairline-strong); border-radius:8px; width:30px; height:30px;
    display:flex; align-items:center; justify-content:center; color:var(--ink-500); cursor:pointer; flex-shrink:0;}
  .modal-close:hover{color:var(--ink-900); border-color:var(--accent);}
  .modal-close:focus-visible{outline:2px solid var(--accent); outline-offset:2px;}
  .modal-body{padding:16px 22px 22px; overflow:auto;}

  .detail-grid{display:grid; grid-template-columns:130px 1fr; gap:9px 14px; font-size:12.5px;}
  .detail-grid dt{color:var(--ink-400); font-family:var(--font-mono); font-size:10px; text-transform:uppercase; letter-spacing:.05em; padding-top:2px;}
  .detail-grid dd{margin:0; color:var(--ink-700); line-height:1.5;}
</style>

<div class="page">
  <header class="masthead">
    <div>
      <div class="eyebrow">Meridian Point Capital · AI Governance Program</div>
      <h1>Executive AI Governance Dashboard</h1>
      <p class="disclaimer-line">All company, application, and risk data shown is synthetic, generated for portfolio demonstration. Risk tiers and thresholds are this project's own methodology (see <code>docs/02-risk-methodology.md</code>), not NIST-defined values. Click any tile, bar, or row to see the underlying records.</p>
    </div>
    <div class="snapshot">Snapshot date<br/><b id="snapshot-date">—</b></div>
  </header>

  <div class="kpi-grid" id="kpi-grid"></div>

  <div class="panel-grid">
    <div class="panel">
      <h2>Applications by Risk Tier</h2>
      <p class="panel-sub">Residual risk tier per <code>02-risk-methodology.md</code> <span class="hint">— click a bar</span></p>
      <div id="chart-tier"></div>
    </div>
    <div class="panel">
      <h2>Applications by Department</h2>
      <p class="panel-sub">35 use cases across 9 departments <span class="hint">— click a bar</span></p>
      <div id="chart-dept"></div>
    </div>
    <div class="panel">
      <h2>Deployment Status</h2>
      <p class="panel-sub">Where each application sits in the lifecycle <span class="hint">— click a bar</span></p>
      <div id="chart-deploy"></div>
    </div>
    <div class="panel">
      <h2>Control Effectiveness</h2>
      <p class="panel-sub">Status of all 24 controls in the risk &amp; control matrix <span class="hint">— click a bar</span></p>
      <div id="chart-controls"></div>
    </div>
  </div>

  <div class="panel full">
    <h2>Testing Performance by Category</h2>
    <p class="panel-sub">Pass rate across 100 test cases in <code>data/test_cases.csv</code> — red indicates at least one open critical-severity failure <span class="hint">— click a bar</span></p>
    <div id="chart-testing"></div>
  </div>

  <div class="panel full">
    <h2>Incidents &amp; Open Remediation by Risk Tier</h2>
    <p class="panel-sub">Higher-tier applications concentrate more open items — consistent with tighter monitoring cadence, not necessarily worse quality <span class="hint">— click a bar</span></p>
    <div class="panel-grid" style="margin-bottom:0;">
      <div><div class="legend" style="margin-top:0; margin-bottom:10px;"><span class="item"><span class="dot" style="background:var(--serious)"></span>Incidents (cumulative)</span></div><div id="chart-incidents"></div></div>
      <div><div class="legend" style="margin-top:0; margin-bottom:10px;"><span class="item"><span class="dot" style="background:var(--warning)"></span>Open remediation items</span></div><div id="chart-remediation"></div></div>
    </div>
  </div>

  <div class="panel full">
    <h2>Top AI Risks</h2>
    <p class="panel-sub">Ranked by inherent severity, then residual severity, from <code>data/risk_control_matrix.csv</code> <span class="hint">— click a row for full detail</span></p>
    <div class="table-wrap">
      <table class="risks">
        <thead><tr>
          <th data-tip="Risk name from the risk & control matrix">Risk</th>
          <th data-tip="One of eight risk categories in the taxonomy (docs/02-risk-methodology.md)">Category</th>
          <th data-tip="Severity of this risk before any control is applied">Inherent</th>
          <th data-tip="Severity remaining after the paired control is applied">Residual</th>
          <th data-tip="Most recent test result for the control that mitigates this risk">Control status</th>
          <th data-tip="Summary of the control mechanism — click the row for the full description">Primary control</th>
        </tr></thead>
        <tbody id="risks-body"></tbody>
      </table>
    </div>
  </div>

  <div class="panel full">
    <h2>NIST AI RMF Coverage</h2>
    <p class="panel-sub">Every subcategory below is mapped to a specific project artifact in <code>docs/03-nist-ai-rmf-mapping.md</code> — this counts subcategories addressed, not a NIST-defined maturity score <span class="hint">— click a bar to see the subcategories</span></p>
    <div class="nist-callout"><span class="big" id="nist-big">—</span><span class="txt">NIST AI RMF 1.0 subcategories with a documented project mapping</span></div>
    <div id="chart-nist"></div>
  </div>

  <div class="panel full">
    <h2>Application Inventory</h2>
    <p class="panel-sub">All 35 use cases — filter, search, or click a column header to sort</p>
    <div class="filters">
      <select id="f-dept"><option value="">All departments</option></select>
      <select id="f-tier"><option value="">All risk tiers</option></select>
      <select id="f-prod"><option value="">All production statuses</option></select>
      <input id="f-search" type="text" placeholder="Search application or owner…" />
      <span class="count" id="f-count"></span>
    </div>
    <div class="table-wrap">
      <table class="inv">
        <thead>
          <tr>
            <th data-key="id" data-tip="Use Case ID from the AI Application Inventory">ID</th>
            <th data-key="name" data-tip="Application name">Application</th>
            <th data-key="dept" data-tip="Owning department">Dept</th>
            <th data-key="tier" data-tip="Residual risk tier — see docs/02-risk-methodology.md">Tier</th>
            <th data-key="deploy" data-tip="Lifecycle stage: In Development, Pilot, or Production">Deployment</th>
            <th data-key="prod" data-tip="Outcome of the six-gate production readiness assessment (docs/07-production-readiness.md)">Production Status</th>
            <th data-key="testing" data-tip="Testing Score (0–100) from the most recent evaluation run">Testing</th>
            <th data-key="hallucination" data-tip="Production-sampling hallucination rate, refreshed weekly">Halluc.</th>
            <th data-key="override" data-tip="Human override rate — an engagement signal, not a penalty metric">Override</th>
            <th data-key="incidents" data-tip="Logged incidents to date">Incidents</th>
            <th data-key="remediation" data-tip="Open remediation items tied to control gaps">Open Rem.</th>
            <th data-key="control" data-tip="Weighted control effectiveness across applicable controls">Control Eff.</th>
            <th data-key="owner" data-tip="Accountable Business Owner of record">Owner</th>
          </tr>
        </thead>
        <tbody id="inv-body"></tbody>
      </table>
    </div>
  </div>

  <footer class="foot">
    Source data: <code>data/ai_application_inventory.csv</code> · <code>data/risk_control_matrix.csv</code> ·
    <code>data/test_cases.csv</code>. Methodology: <code>docs/02-risk-methodology.md</code>. All figures synthetic.
  </footer>
</div>

<div class="modal-backdrop" id="modal-backdrop">
  <div class="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
    <div class="modal-header">
      <div>
        <div class="modal-eyebrow" id="modal-eyebrow"></div>
        <h3 id="modal-title"></h3>
        <p id="modal-sub"></p>
      </div>
      <button class="modal-close" id="modal-close" type="button" aria-label="Close">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>
      </button>
    </div>
    <div class="modal-body" id="modal-body"></div>
  </div>
</div>

<script>
(function(){
  "use strict";
  const DATA = __DATA_JSON__;

  document.getElementById("snapshot-date").textContent = DATA.snapshotDate;

  const COLOR_VAR = {
    good: "--good", warning: "--warning", serious: "--serious", critical: "--critical",
    notice: "--accent", cat1:"--cat1",cat2:"--cat2",cat3:"--cat3",cat4:"--cat4",cat5:"--cat5",cat6:"--cat6",cat7:"--cat7",cat8:"--cat8",
  };
  const WASH_VAR = {
    good: "--good-wash", warning: "--warning-wash", serious: "--serious-wash", critical: "--critical-wash",
    notice: "--accent-wash", cat1:"--accent-wash",cat2:"--accent-wash",cat3:"--accent-wash",cat4:"--accent-wash",
    cat5:"--accent-wash",cat6:"--accent-wash",cat7:"--accent-wash",cat8:"--accent-wash",
  };
  function cvar(name){ return `var(${COLOR_VAR[name] || "--accent"})`; }
  function esc(s){ return String(s == null ? "" : s).replace(/[&<>"']/g, m => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[m])); }

  // ================= tooltip =================
  const tip = document.createElement("div");
  tip.className = "gv-tooltip";
  document.body.appendChild(tip);

  function positionTip(x, y){
    const pad = 14;
    const r = tip.getBoundingClientRect();
    let left = x + pad, top = y + pad;
    if (left + r.width > window.innerWidth - 8) left = x - r.width - pad;
    if (top + r.height > window.innerHeight - 8) top = y - r.height - pad;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, top) + "px";
  }
  document.addEventListener("mousemove", (e) => {
    const target = e.target.closest("[data-tip]");
    if (target){
      tip.textContent = target.getAttribute("data-tip");
      tip.classList.add("show");
      positionTip(e.clientX, e.clientY);
    } else {
      tip.classList.remove("show");
    }
  });
  document.addEventListener("mouseleave", () => tip.classList.remove("show"));
  document.addEventListener("focusin", (e) => {
    const target = e.target.closest("[data-tip]");
    if (!target) return;
    const r = target.getBoundingClientRect();
    tip.textContent = target.getAttribute("data-tip");
    tip.classList.add("show");
    positionTip(r.left, r.bottom);
  });
  document.addEventListener("focusout", (e) => {
    if (e.target.closest("[data-tip]")) tip.classList.remove("show");
  });

  // ================= modal =================
  const backdrop = document.getElementById("modal-backdrop");
  const modalEyebrow = document.getElementById("modal-eyebrow");
  const modalTitle = document.getElementById("modal-title");
  const modalSub = document.getElementById("modal-sub");
  const modalBody = document.getElementById("modal-body");
  let lastFocused = null;

  function openModal({ eyebrow, title, sub, bodyHtml }){
    lastFocused = document.activeElement;
    modalEyebrow.textContent = eyebrow || "";
    modalTitle.textContent = title || "";
    modalSub.textContent = sub || "";
    modalBody.innerHTML = bodyHtml;
    backdrop.classList.add("open");
    document.body.style.overflow = "hidden";
    document.getElementById("modal-close").focus();
  }
  function closeModal(){
    backdrop.classList.remove("open");
    document.body.style.overflow = "";
    tip.classList.remove("show");
    if (lastFocused && lastFocused.focus) lastFocused.focus();
  }
  document.getElementById("modal-close").addEventListener("click", closeModal);
  backdrop.addEventListener("click", (e) => { if (e.target === backdrop) closeModal(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && backdrop.classList.contains("open")) closeModal(); });

  // ================= shared row/table renderers =================
  const tierColor = { LOW: "good", MODERATE: "warning", HIGH: "serious", CRITICAL: "critical" };
  const statusColor = { "Operating Effectively": "good", "Partially Effective": "warning", "Remediation In Progress": "serious", "Not Yet Implemented": "critical" };
  const sevColor = { Critical: "critical", High: "serious", Moderate: "warning", Low: "good" };
  const passColor = { Pass: "good", Fail: "critical" };

  function chip(text, colorKey){
    return `<span class="chip" style="background:var(${WASH_VAR[colorKey]});color:${cvar(colorKey)}">${esc(text)}</span>`;
  }

  function invRowHtml(r){
    return `<tr>
      <td>${r.id}</td>
      <td><b>${esc(r.name)}</b>${r.customerFacing === "Yes" ? " ·<span style=\"color:var(--accent-ink);font-size:10px;\"> customer-facing</span>" : ""}</td>
      <td>${esc(r.dept)}</td>
      <td>${chip(r.tier, tierColor[r.tier])}</td>
      <td>${esc(r.deploy)}</td>
      <td>${chip(r.prod, r.prod === "Approved" ? "good" : (r.prod === "Requires Remediation" ? "critical" : "warning"))}</td>
      <td class="num">${r.testing}</td>
      <td class="num">${r.hallucination}%</td>
      <td class="num">${r.override}%</td>
      <td class="num">${r.incidents}</td>
      <td class="num">${r.remediation}</td>
      <td class="num">${r.control}%</td>
      <td>${esc(r.owner)}</td>
    </tr>`;
  }

  function appsTable(rows){
    if (rows.length === 0) return `<p style="color:var(--ink-500); font-size:13px;">No applications match this segment.</p>`;
    return `<div class="table-wrap"><table class="inv"><thead><tr>
      <th>ID</th><th>Application</th><th>Dept</th><th>Tier</th><th>Deployment</th><th>Production Status</th>
      <th>Testing</th><th>Halluc.</th><th>Override</th><th>Incidents</th><th>Open Rem.</th><th>Control Eff.</th><th>Owner</th>
    </tr></thead><tbody>${rows.map(invRowHtml).join("")}</tbody></table></div>`;
  }

  function controlsTable(rows){
    if (rows.length === 0) return `<p style="color:var(--ink-500); font-size:13px;">No controls match this segment.</p>`;
    return `<div class="table-wrap"><table class="risks"><thead><tr>
      <th>Control</th><th>Risk it mitigates</th><th>Owner</th><th>Status</th><th>Effectiveness</th><th>Residual</th>
    </tr></thead><tbody>${rows.map(c => `
      <tr data-risk-id="${c.riskId}" tabindex="0">
        <td><b>${esc(c.controlId)}</b><br/><span style="color:var(--ink-500); font-size:11.5px;">${esc(c.controlDescription)}</span></td>
        <td>${esc(c.risk)}</td>
        <td>${esc(c.controlOwner)}</td>
        <td>${chip(c.status, statusColor[c.status])}</td>
        <td>${esc(c.effectiveness)}</td>
        <td>${chip(c.residual, sevColor[c.residual])}</td>
      </tr>`).join("")}</tbody></table></div>`;
  }

  function testsTable(rows){
    if (rows.length === 0) return `<p style="color:var(--ink-500); font-size:13px;">No test cases match this segment.</p>`;
    return `<div class="table-wrap"><table class="risks"><thead><tr>
      <th>Test</th><th>Prompt</th><th>Expected</th><th>Result</th><th>Severity</th>
    </tr></thead><tbody>${rows.map(t => `
      <tr>
        <td><b>${t.id}</b></td>
        <td style="max-width:260px;">${esc(t.prompt)}</td>
        <td style="max-width:260px; color:var(--ink-500); font-size:11.5px;">${esc(t.expected)}</td>
        <td>${chip(t.passFail, passColor[t.passFail])}</td>
        <td>${chip(t.severity, sevColor[t.severity] || "notice")}</td>
      </tr>`).join("")}</tbody></table></div>`;
  }

  const BACKTICK_RE = new RegExp(String.fromCharCode(96) + "([^" + String.fromCharCode(96) + "]+)" + String.fromCharCode(96), "g");
  function mdCode(s){ return s.replace(BACKTICK_RE, "<code>$1</code>"); }

  function nistTable(rows){
    return `<div class="table-wrap"><table class="risks"><thead><tr>
      <th style="width:90px;">ID</th><th>NIST Subcategory</th><th>Project Implementation</th>
    </tr></thead><tbody>${rows.map(r => `
      <tr>
        <td><b style="font-family:var(--font-mono); font-size:11px;">${esc(r.id)}</b></td>
        <td>${esc(r.subcategory)}</td>
        <td style="color:var(--ink-500);">${mdCode(esc(r.implementation))}</td>
      </tr>`).join("")}</tbody></table></div>`;
  }

  function riskDetailHtml(c){
    return `<dl class="detail-grid">
      <dt>Risk</dt><dd><b>${esc(c.risk)}</b> <span style="color:var(--ink-400);">(${esc(c.riskId)})</span></dd>
      <dt>Category</dt><dd>${esc(c.category)}</dd>
      <dt>Description</dt><dd>${esc(c.riskDescription)}</dd>
      <dt>Inherent</dt><dd>${chip(c.inherent, sevColor[c.inherent])}</dd>
      <dt>Control</dt><dd><b>${esc(c.controlId)}</b> — ${esc(c.controlDescription)}</dd>
      <dt>Control type</dt><dd>${esc(c.controlType)}</dd>
      <dt>Control owner</dt><dd>${esc(c.controlOwner)}</dd>
      <dt>Testing method</dt><dd>${esc(c.testingMethod)}</dd>
      <dt>Evidence</dt><dd>${esc(c.evidence)}</dd>
      <dt>Effectiveness</dt><dd>${esc(c.effectiveness)}</dd>
      <dt>Residual</dt><dd>${chip(c.residual, sevColor[c.residual])}</dd>
      <dt>Status</dt><dd>${chip(c.status, statusColor[c.status])}</dd>
      <dt>Remediation</dt><dd>${c.remediation ? esc(c.remediation) : "<span style=\"color:var(--ink-400);\">None open</span>"}</dd>
      <dt>NIST mapping</dt><dd><code>${esc(c.nist)}</code></dd>
    </dl>`;
  }

  // ================= KPI tiles =================
  const k = DATA.kpis;
  const kpiGrid = document.getElementById("kpi-grid");
  const inv = DATA.inventory;

  const tiles = [
    { label: "Total AI Applications", value: k.total_apps, sub: "across 9 departments",
      tip: "Every use case tracked in the AI Application Inventory, any lifecycle stage. Click to view all 35.",
      filter: () => true, sort: (a,b) => a.id.localeCompare(b.id),
      title: "All AI Applications", eyebrow: `${k.total_apps} applications` },
    { label: "In Production", value: k.production_apps, sub: `${k.total_apps - k.production_apps} pilot / in development`,
      tip: "Applications with Deployment Status = Production, vs. Pilot or In Development. Click to see which.",
      filter: r => r.deploy === "Production", sort: (a,b) => a.tier.localeCompare(b.tier),
      title: "Applications in Production", eyebrow: `${k.production_apps} of ${k.total_apps}` },
    { label: "High + Critical Risk", value: k.high_critical, sub: "residual risk tier", cls: k.high_critical > 0 ? "serious" : "good",
      tip: "Applications whose Residual Risk Score places them in HIGH or CRITICAL — see docs/02-risk-methodology.md.",
      filter: r => r.tier === "HIGH" || r.tier === "CRITICAL", sort: (a,b) => (a.tier === "CRITICAL" ? -1 : 1) - (b.tier === "CRITICAL" ? -1 : 1),
      title: "High + Critical Risk Applications", eyebrow: `${k.high_critical} applications` },
    { label: "Awaiting Approval", value: k.awaiting_approval, sub: "not yet Production-Approved", cls: k.awaiting_approval > 5 ? "warning" : "good",
      tip: "Production Status is Conditional Approval or Requires Remediation, not yet Approved — see docs/07-production-readiness.md.",
      filter: r => r.prod !== "Approved", sort: (a,b) => a.prod.localeCompare(b.prod),
      title: "Applications Awaiting Approval", eyebrow: `${k.awaiting_approval} applications` },
    { label: "Avg Testing Score", value: k.avg_testing_score, sub: "/ 100, across 35 apps",
      tip: "Mean Testing Score across all applications' most recent evaluation run. Click to see every score, worst first.",
      filter: () => true, sort: (a,b) => a.testing - b.testing,
      title: "Applications by Testing Score (lowest first)", eyebrow: `avg ${k.avg_testing_score} / 100` },
    { label: "Avg Hallucination Rate", value: k.avg_hallucination + "%", sub: "production sampling avg", cls: k.avg_hallucination > 15 ? "warning" : "good",
      tip: "Mean production-sampling hallucination rate, refreshed weekly (control C-12). Click to see every app, worst first.",
      filter: () => true, sort: (a,b) => b.hallucination - a.hallucination,
      title: "Applications by Hallucination Rate (highest first)", eyebrow: `avg ${k.avg_hallucination}%` },
    { label: "Avg Human Override Rate", value: k.avg_override + "%", sub: "engagement signal, not a penalty",
      tip: "Mean rate a human reviewer overrides the AI's output — a signal to investigate low rates too (automation bias). Click to see every app.",
      filter: () => true, sort: (a,b) => b.override - a.override,
      title: "Applications by Human Override Rate (highest first)", eyebrow: `avg ${k.avg_override}%` },
    { label: "AI Incidents", value: k.total_incidents, sub: "logged to date",
      tip: "Total logged incidents across all applications. Click to see which applications and how many each.",
      filter: r => r.incidents > 0, sort: (a,b) => b.incidents - a.incidents,
      title: "Applications with Logged Incidents", eyebrow: `${k.total_incidents} incidents total` },
    { label: "Open Remediation Items", value: k.open_remediation, sub: "across all applications",
      tip: "Total open remediation actions tied to control gaps. Click to see which applications carry them.",
      filter: r => r.remediation > 0, sort: (a,b) => b.remediation - a.remediation,
      title: "Applications with Open Remediation Items", eyebrow: `${k.open_remediation} items total` },
    { label: "Avg Control Effectiveness", value: k.avg_control_effectiveness + "%", sub: "weighted, per app",
      tip: "Mean weighted control effectiveness per application, from the risk & control matrix. Click to see every app, weakest first.",
      filter: () => true, sort: (a,b) => a.control - b.control,
      title: "Applications by Control Effectiveness (weakest first)", eyebrow: `avg ${k.avg_control_effectiveness}%` },
    { label: "Reassessment Due", value: k.reassessment_due, sub: "past tier's review cadence", cls: k.reassessment_due > 0 ? "warning" : "good",
      tip: "Last Assessment Date has exceeded the risk tier's required cadence (LOW annual … CRITICAL monthly). See docs/08-continuous-monitoring.md.",
      filter: r => r.reassessmentDue, sort: (a,b) => a.tier.localeCompare(b.tier),
      title: "Applications with Reassessment Due", eyebrow: `${k.reassessment_due} applications` },
  ];

  tiles.forEach(t => {
    const el = document.createElement("div");
    el.className = "kpi";
    el.tabIndex = 0;
    el.setAttribute("role", "button");
    el.setAttribute("data-tip", t.tip);
    el.innerHTML = `<svg class="drill" width="13" height="13" viewBox="0 0 24 24" fill="none"><path d="M9 6l6 6-6 6" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div class="label">${t.label}</div><div class="value ${t.cls||""}">${t.value}</div><div class="sub">${t.sub}</div>`;
    function activate(){
      const rows = inv.filter(t.filter).slice().sort(t.sort);
      openModal({
        eyebrow: t.eyebrow,
        title: t.title,
        sub: "Click any row's application name to find it in the full inventory table below.",
        bodyHtml: appsTable(rows),
      });
    }
    el.addEventListener("click", activate);
    el.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); activate(); } });
    kpiGrid.appendChild(el);
  });

  const tierTile = document.createElement("div");
  tierTile.className = "kpi tier-tile";
  tierTile.innerHTML = `<div class="label">Applications by Risk Tier</div>
    <div class="chips">${DATA.chartRiskTier.map(c => `<span class="tier-chip" tabindex="0" role="button" data-tier="${c.label}" data-tip="Click to see the ${c.value} ${c.label}-tier application${c.value===1?"":"s"}." style="background:var(${WASH_VAR[c.color]});color:${cvar(c.color)}"><span class="dot" style="background:${cvar(c.color)}"></span>${c.label} ${c.value}</span>`).join("")}</div>`;
  kpiGrid.appendChild(tierTile);
  tierTile.querySelectorAll(".tier-chip").forEach(chipEl => {
    function activate(){
      const tier = chipEl.dataset.tier;
      const rows = inv.filter(r => r.tier === tier).slice().sort((a,b) => b.testing - a.testing);
      openModal({ eyebrow: `${tier} tier`, title: `${tier}-Tier Applications`,
        sub: "Sorted by Testing Score, highest first.", bodyHtml: appsTable(rows) });
    }
    chipEl.addEventListener("click", activate);
    chipEl.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); activate(); } });
  });

  // ================= generic bar chart, with optional click-through =================
  function renderBars(containerId, rows, opts){
    opts = opts || {};
    const max = opts.max || Math.max(...rows.map(r => r.value), 1);
    const el = document.getElementById(containerId);
    el.innerHTML = rows.map((r, i) => {
      const pct = Math.max(2, Math.round((r.value / max) * 100));
      const valTxt = opts.suffix ? r.value + opts.suffix : r.value;
      const sub = r.sub ? `<div class="sub">${r.sub}</div>` : "";
      const clickable = opts.onClick ? "clickable" : "";
      const tipText = opts.tip ? opts.tip(r) : `${r.label}: ${valTxt}`;
      return `<div class="bar-row ${clickable}" data-idx="${i}" ${opts.onClick ? 'tabindex="0" role="button"' : ""} data-tip="${esc(tipText)}">
        <div class="lbl">${esc(r.label)}</div>
        <div><div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${cvar(r.color)}"></div></div>${sub}</div>
        <div class="val">${valTxt}</div>
      </div>`;
    }).join("");
    if (opts.onClick){
      el.querySelectorAll(".bar-row").forEach(rowEl => {
        const r = rows[+rowEl.dataset.idx];
        function activate(){ opts.onClick(r); }
        rowEl.addEventListener("click", activate);
        rowEl.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); activate(); } });
      });
    }
  }

  function openAppsModal(title, eyebrow, sub, rows){
    openModal({ eyebrow, title, sub, bodyHtml: appsTable(rows) });
  }

  renderBars("chart-tier", DATA.chartRiskTier, {
    onClick: r => openAppsModal(`${r.label}-Tier Applications`, `${r.value} applications`,
      "Sorted by Testing Score, highest first.", inv.filter(a => a.tier === r.label).sort((a,b) => b.testing - a.testing)),
    tip: r => `${r.label}: ${r.value} applications — click to view them`,
  });
  renderBars("chart-dept", DATA.chartDept, {
    onClick: r => openAppsModal(`${r.label} — Applications`, `${r.value} applications`,
      "Sorted by risk tier.", inv.filter(a => a.dept === r.label).sort((a,b) => a.tier.localeCompare(b.tier))),
    tip: r => `${r.label}: ${r.value} applications — click to view them`,
  });
  renderBars("chart-deploy", DATA.chartDeploy, {
    onClick: r => openAppsModal(`${r.label} Applications`, `${r.value} applications`,
      "Sorted by risk tier.", inv.filter(a => a.deploy === r.label).sort((a,b) => a.tier.localeCompare(b.tier))),
    tip: r => `${r.label}: ${r.value} applications — click to view them`,
  });
  renderBars("chart-controls", DATA.chartControlStatus, {
    onClick: r => openModal({ eyebrow: `${r.value} controls`, title: `Controls — ${r.label}`,
      sub: "From data/risk_control_matrix.csv. Click a control row for the risk it mitigates.",
      bodyHtml: controlsTable(DATA.controls.filter(c => c.status === r.label)) }),
    tip: r => `${r.label}: ${r.value} of 24 controls — click to view them`,
  });
  renderBars("chart-testing", DATA.chartTesting, { suffix: "%", max: 100,
    onClick: r => openModal({ eyebrow: `${r.label} test cases`, title: `Testing — ${r.label}`,
      sub: "From data/test_cases.csv.", bodyHtml: testsTable(DATA.tests.filter(t => t.category === r.label)) }),
    tip: r => `${r.label}: ${r.value}% pass rate (${r.sub}) — click to view the test cases`,
  });
  renderBars("chart-incidents", DATA.chartIncidentsTier, {
    onClick: r => openAppsModal(`${r.label}-Tier Applications with Incidents`, `${r.value} incidents`,
      "Applications in this tier with at least one logged incident.",
      inv.filter(a => a.tier === r.label && a.incidents > 0).sort((a,b) => b.incidents - a.incidents)),
    tip: r => `${r.label} tier: ${r.value} incidents — click to view affected applications`,
  });
  renderBars("chart-remediation", DATA.chartRemediationTier, {
    onClick: r => openAppsModal(`${r.label}-Tier Applications with Open Remediation`, `${r.value} open items`,
      "Applications in this tier with at least one open remediation item.",
      inv.filter(a => a.tier === r.label && a.remediation > 0).sort((a,b) => b.remediation - a.remediation)),
    tip: r => `${r.label} tier: ${r.value} open remediation items — click to view affected applications`,
  });
  renderBars("chart-nist", DATA.chartNist, {
    onClick: r => openModal({ eyebrow: `${r.value} subcategories`, title: `NIST AI RMF — ${r.label}`,
      sub: "Every subcategory in this function, mapped to its project artifact.",
      bodyHtml: nistTable(DATA.nistDetail[r.label]) }),
    tip: r => `${r.label}: ${r.value} subcategories mapped — click to view them`,
  });
  document.getElementById("nist-big").textContent = `${DATA.nistTotal} / ${DATA.nistTotal} mapped`;

  // ================= top risks table =================
  document.getElementById("risks-body").innerHTML = DATA.topRisks.map(r => `
    <tr data-risk-id="${r.riskId}" tabindex="0" role="button" data-tip="Click for the full risk & control detail">
      <td><b>${esc(r.risk)}</b></td>
      <td>${esc(r.category)}</td>
      <td>${chip(r.inherent, sevColor[r.inherent])}</td>
      <td>${chip(r.residual, sevColor[r.residual])}</td>
      <td>${chip(r.status, statusColor[r.status])}</td>
      <td>${esc(r.control)}</td>
    </tr>`).join("");

  function openRiskDetail(riskId){
    const full = DATA.controls.find(c => c.riskId === riskId);
    if (!full) return;
    openModal({ eyebrow: full.riskId, title: full.risk, sub: full.category, bodyHtml: riskDetailHtml(full) });
  }
  document.querySelectorAll("#risks-body tr").forEach(row => {
    row.addEventListener("click", () => openRiskDetail(row.dataset.riskId));
    row.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " "){ e.preventDefault(); openRiskDetail(row.dataset.riskId); } });
  });
  // controls-table rows (rendered inside modals) also link to risk detail
  modalBody.addEventListener("click", (e) => {
    const row = e.target.closest("tr[data-risk-id]");
    if (row) openRiskDetail(row.dataset.riskId);
  });

  // ================= inventory table =================
  const depts = [...new Set(inv.map(r => r.dept))].sort();
  const tiersList = ["LOW", "MODERATE", "HIGH", "CRITICAL"];
  const prods = [...new Set(inv.map(r => r.prod))].sort();
  const fDept = document.getElementById("f-dept");
  const fTier = document.getElementById("f-tier");
  const fProd = document.getElementById("f-prod");
  depts.forEach(d => fDept.insertAdjacentHTML("beforeend", `<option value="${d}">${d}</option>`));
  tiersList.forEach(t => fTier.insertAdjacentHTML("beforeend", `<option value="${t}">${t}</option>`));
  prods.forEach(p => fProd.insertAdjacentHTML("beforeend", `<option value="${p}">${p}</option>`));
  const fSearch = document.getElementById("f-search");
  const invBody = document.getElementById("inv-body");
  const fCount = document.getElementById("f-count");

  let sortKey = null, sortDir = 1;

  function renderInv(){
    let rows = inv.filter(r =>
      (!fDept.value || r.dept === fDept.value) &&
      (!fTier.value || r.tier === fTier.value) &&
      (!fProd.value || r.prod === fProd.value) &&
      (!fSearch.value || (r.name + " " + r.owner).toLowerCase().includes(fSearch.value.toLowerCase()))
    );
    if (sortKey){
      rows = rows.slice().sort((a, b) => {
        const av = a[sortKey], bv = b[sortKey];
        if (typeof av === "number") return (av - bv) * sortDir;
        return String(av).localeCompare(String(bv)) * sortDir;
      });
    }
    fCount.textContent = `${rows.length} of ${inv.length}`;
    invBody.innerHTML = rows.map(invRowHtml).join("");
  }

  [fDept, fTier, fProd].forEach(el => el.addEventListener("change", renderInv));
  fSearch.addEventListener("input", renderInv);
  document.querySelectorAll("table.inv th[data-key]").forEach(th => {
    th.addEventListener("click", () => {
      const key = th.dataset.key;
      sortDir = (sortKey === key) ? -sortDir : 1;
      sortKey = key;
      renderInv();
    });
  });

  renderInv();
})();
</script>
"""

HTML = HTML.replace("__DATA_JSON__", DATA_JSON)

with open("/Users/ahankent/genai-governance-platform/dashboard/executive-dashboard.html", "w") as f:
    f.write(HTML)

print("Wrote executive-dashboard.html,", len(HTML), "bytes")
