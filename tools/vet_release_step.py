#!/usr/bin/env python3
"""Weekly gated release for lowcostvetnearme.com (launched Dec 25, 2026), the same "earn the next batch" rule as charityrated.com.
  - Look at listing pages released at least 21 days ago.
  - Ask Search Console (URL Inspection API, read-only gsc-reader) about a random sample of up to 40 of them.
  - If at least 60% are indexed, release 10% more listing pages (at least 25), richest first, via tools/vet_release.py. Otherwise hold.
  - Ward's rules: never add a bunch of pages at once; never release a page under 250 words (vet_release.py enforces that).
  python3 tools/vet_release_step.py [--probe]   (writes old/new to GITHUB_OUTPUT)"""
import datetime as dt, json, os, random, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "data/vet/release.json"
PROBE = "--probe" in sys.argv
r = json.loads(P.read_text()); old = len(r["released"]); today = dt.date.today()
def out(new, why):
    r = json.loads(P.read_text()); r["last_gate"] = {"date": str(today), "decision": why}; P.write_text(json.dumps(r, indent=1))
    print(why); print("released", old, "->", new)
    if os.environ.get("GITHUB_OUTPUT"): open(os.environ["GITHUB_OUTPUT"], "a").write(f"old={old}\nnew={new}\n")
    sys.exit(0)
if not r.get("launched") or r.get("paused"): out(old, "not launched or paused: no change")
launched = dt.date.fromisoformat(r["launched"])
# when each page was released: launch set on the launch date, later batches from the log (in order)
mature_n = 0
for e in r.get("log", []):
    d = max(dt.date.fromisoformat(e["date"]), launched)
    if d <= today - dt.timedelta(days=21): mature_n = max(mature_n, e["total"])
if launched <= today - dt.timedelta(days=21): mature_n = max(mature_n, r.get("launch_total", 200))
if mature_n == 0 and not PROBE: out(old, f"hold: no batch is 21+ days old yet (launched {launched})")
pool = r["released"][:]  # order does not matter for a sample of mature pages when every page is mature; else sample the oldest set
if mature_n and mature_n < len(pool):
    first = set(r.get("launch_set", pool[:mature_n])); pool = [p for p in pool if p in first] or pool[:mature_n]
sample = random.sample(pool, min(3 if PROBE else 40, len(pool)))
import google.auth
from google.auth.transport.requests import AuthorizedSession
creds, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
s = AuthorizedSession(creds)
idx = checked = 0; states = {}
for p in sample:
    try:
        j = s.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", json={"inspectionUrl": "https://lowcostvetnearme.com" + p, "siteUrl": "https://lowcostvetnearme.com/"}, timeout=60).json()
        st = j["inspectionResult"]["indexStatusResult"].get("coverageState", "?")
    except Exception as e:
        st = "error"
    states[st] = states.get(st, 0) + 1
    if st != "error":
        checked += 1; idx += st.startswith("Submitted and indexed") or st.startswith("Indexed")
print("inspection results:", states)
if PROBE: print(f"probe ok: {checked} of {len(sample)} checked, {idx} indexed"); sys.exit(0)
share = idx / checked if checked else 0
if checked < 15: out(old, f"hold: only {checked} pages could be checked in Search Console")
if share < 0.60: out(old, f"hold: {idx} of {checked} sampled pages released 21+ days ago are indexed ({share:.0%}), below 60%")
n = max(25, old // 10)
subprocess.run([sys.executable, str(ROOT / "tools/vet_release.py"), str(n)], check=True)
new = len(json.loads(P.read_text())["released"])
out(new, f"grow: {idx} of {checked} sampled pages indexed ({share:.0%}); +{new - old} pages")
