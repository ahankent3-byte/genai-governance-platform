"""
Builds platform.html: a single artifact that hosts both the Executive
Dashboard and the Compliance Policy Assistant as two toggleable "pages",
each rendered in its own sandboxed iframe (via srcdoc) so their CSS/JS
never collide with each other or with the wrapper.
"""
import json
import re

BASE = "/Users/ahankent/genai-governance-platform"

with open(f"{BASE}/dashboard/executive-dashboard.html") as f:
    dashboard_html = f.read()
with open(f"{BASE}/compliance-assistant/compliance-assistant.html") as f:
    assistant_html = f.read()

def js_safe_doc_string(html_text):
    """JSON-encode an HTML document for embedding as a JS string, then
    neutralize any literal '</script' sequence so the browser's HTML
    parser doesn't prematurely close the *outer* page's script tag while
    scanning past this string."""
    encoded = json.dumps(html_text)
    encoded = re.sub(r"</(script)", r"<\\/\1", encoded, flags=re.IGNORECASE)
    return encoded

DASHBOARD_SRC = js_safe_doc_string(dashboard_html)
ASSISTANT_SRC = js_safe_doc_string(assistant_html)

HTML = r"""<title>Meridian Point Capital — AI Governance Platform</title>
<style>
  :root{
    color-scheme: light;
    --paper: #EFF1EC; --plane: #E7E9E3; --surface: #FBFBF9; --surface-raised: #FFFFFF;
    --ink-900: #151A18; --ink-700: #3C4642; --ink-500: #5C6660; --ink-400: #7C8680;
    --hairline: rgba(21,26,24,0.12); --hairline-strong: rgba(21,26,24,0.22);
    --accent: #1F6F6B; --accent-ink: #0F3E3B; --accent-wash: rgba(31,111,107,0.10);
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
      --accent: #45B0A6; --accent-ink: #A9E8E0; --accent-wash: rgba(69,176,166,0.14);
    }
  }
  :root[data-theme="dark"]{
    color-scheme: dark;
    --paper: #0D1512; --plane: #0A100D; --surface: #131D19; --surface-raised: #16211C;
    --ink-900: #F1F4F2; --ink-700: #C7D0CA; --ink-500: #99A49D; --ink-400: #71807A;
    --hairline: rgba(255,255,255,0.11); --hairline-strong: rgba(255,255,255,0.20);
    --accent: #45B0A6; --accent-ink: #A9E8E0; --accent-wash: rgba(69,176,166,0.14);
  }
  :root[data-theme="light"]{
    color-scheme: light;
    --paper: #EFF1EC; --plane: #E7E9E3; --surface: #FBFBF9; --surface-raised: #FFFFFF;
    --ink-900: #151A18; --ink-700: #3C4642; --ink-500: #5C6660; --ink-400: #7C8680;
    --hairline: rgba(21,26,24,0.12); --hairline-strong: rgba(21,26,24,0.22);
    --accent: #1F6F6B; --accent-ink: #0F3E3B; --accent-wash: rgba(31,111,107,0.10);
  }
  *{box-sizing:border-box;}
  html,body{margin:0;padding:0;height:100%;}
  body{background:var(--plane); color:var(--ink-900); font-family:var(--font-sans); -webkit-font-smoothing:antialiased;
       display:flex; flex-direction:column; height:100vh; overflow:hidden;}

  header.bar{
    flex:0 0 auto; display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap;
    padding:12px 20px; background:var(--surface-raised); border-bottom:1px solid var(--hairline);
  }
  .brand{display:flex; flex-direction:column; gap:1px;}
  .eyebrow{font-family:var(--font-mono); font-size:10.5px; letter-spacing:.1em; text-transform:uppercase; color:var(--accent); font-weight:700; display:flex; align-items:center; gap:7px;}
  .eyebrow::before{content:""; width:6px; height:6px; border-radius:50%; background:var(--accent); display:inline-block;}
  .brand h1{font-family:var(--font-serif); font-size:16.5px; font-weight:600; margin:2px 0 0; color:var(--ink-900);}

  .toggle{display:flex; gap:3px; background:var(--plane); border:1px solid var(--hairline-strong); border-radius:9px; padding:3px;}
  .toggle button{
    font-family:var(--font-sans); font-size:12.5px; font-weight:600; padding:7px 14px; border-radius:7px;
    border:none; background:transparent; color:var(--ink-500); cursor:pointer; white-space:nowrap;
  }
  .toggle button.active{background:var(--accent); color:#fff;}
  .toggle button:not(.active):hover{color:var(--ink-900); background:var(--surface);}
  .toggle button:focus-visible{outline:2px solid var(--accent); outline-offset:2px;}

  main{flex:1 1 auto; position:relative; min-height:0;}
  iframe{
    position:absolute; inset:0; width:100%; height:100%; border:0; background:var(--paper);
  }
  iframe.hidden{visibility:hidden; pointer-events:none;}

  @media (max-width:640px){
    .brand h1{font-size:14px;}
    .toggle button{padding:6px 10px; font-size:11.5px;}
  }
</style>

<header class="bar">
  <div class="brand">
    <span class="eyebrow">AI Governance Program · Synthetic Demo</span>
    <h1>Meridian Point Capital — AI Governance Platform</h1>
  </div>
  <div class="toggle" role="tablist" aria-label="Choose view">
    <button type="button" id="tab-dashboard" class="active" role="tab" aria-selected="true">Executive Dashboard</button>
    <button type="button" id="tab-assistant" role="tab" aria-selected="false">Compliance Assistant</button>
  </div>
</header>

<main>
  <iframe id="frame-dashboard" title="Executive AI Governance Dashboard"></iframe>
  <iframe id="frame-assistant" class="hidden" title="AI Compliance Policy Assistant"></iframe>
</main>

<script>
(function(){
  "use strict";
  const DASHBOARD_SRC = __DASHBOARD_SRC__;
  const ASSISTANT_SRC = __ASSISTANT_SRC__;

  const frameDashboard = document.getElementById("frame-dashboard");
  const frameAssistant = document.getElementById("frame-assistant");
  const tabDashboard = document.getElementById("tab-dashboard");
  const tabAssistant = document.getElementById("tab-assistant");

  // Wire up the tab buttons FIRST, before doing any heavy work, so a
  // problem loading either iframe can never leave the tabs non-functional.
  tabDashboard.addEventListener("click", () => show("dashboard"));
  tabAssistant.addEventListener("click", () => show("assistant"));
  window.addEventListener("keydown", function(e){
    if (e.altKey && e.key === "1") show("dashboard");
    if (e.altKey && e.key === "2") show("assistant");
  });

  function fallbackHtml(label, err){
    return "<div style=\"font-family:system-ui,sans-serif;padding:32px;max-width:520px;\">" +
      "<h2 style=\"margin:0 0 8px;\">Couldn't load " + label + "</h2>" +
      "<p style=\"color:#666;\">" + String(err && err.message ? err.message : err) + "</p></div>";
  }

  function loadFrame(frame, src, label){
    if (frame.dataset.loaded === "1") return;
    try{
      frame.srcdoc = src;
      frame.dataset.loaded = "1";
    } catch (err){
      frame.srcdoc = fallbackHtml(label, err);
    }
  }

  function show(which){
    const dash = which === "dashboard";
    frameDashboard.classList.toggle("hidden", !dash);
    frameAssistant.classList.toggle("hidden", dash);
    tabDashboard.classList.toggle("active", dash);
    tabAssistant.classList.toggle("active", !dash);
    tabDashboard.setAttribute("aria-selected", String(dash));
    tabAssistant.setAttribute("aria-selected", String(!dash));
    // lazy-load each iframe the first time its tab is actually shown, so a
    // failure loading one never blocks the other from being reachable
    if (dash) loadFrame(frameDashboard, DASHBOARD_SRC, "Executive Dashboard");
    else loadFrame(frameAssistant, ASSISTANT_SRC, "Compliance Assistant");
  }

  // default view
  show("dashboard");
})();
</script>
"""

HTML = HTML.replace("__DASHBOARD_SRC__", DASHBOARD_SRC).replace("__ASSISTANT_SRC__", ASSISTANT_SRC)

with open(f"{BASE}/platform.html", "w") as f:
    f.write(HTML)

print("Wrote platform.html,", len(HTML), "bytes")
