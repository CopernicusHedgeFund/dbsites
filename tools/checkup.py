"""Bookkeeping for the twice-monthly check-up, so a run that is cut off still leaves its work saved and the next run knows where to pick up.
  python3 tools/checkup.py due          -> "DUE" or "DONE <date>" (done = a finished check-up in the last 6 days)
  python3 tools/checkup.py next         -> the 4 state pages and 10 partner links this run should check (rotates)
  python3 tools/checkup.py mark <step> [note]   -> record a finished step (build, page, law, links); commit and push right after
  python3 tools/checkup.py done "<summary>"     -> record the run as finished
State lives in data/checkup.json."""
import json, re, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
F = ROOT / "data/checkup.json"
S = json.loads(F.read_text()) if F.exists() else {"law_next": 0, "link_next": 0, "runs": []}
today = datetime.now(timezone(timedelta(hours=-7))).date().isoformat()   # Denver date, near enough for a day stamp

def run():
    if not S["runs"] or S["runs"][-1].get("done") or S["runs"][-1]["date"] < (date.fromisoformat(today) - timedelta(days=2)).isoformat():
        S["runs"].append({"date": today, "steps": [], "done": False})
    return S["runs"][-1]

def states(): return sorted(p.name for p in (ROOT / "data/pet/pages").glob("state-*.json"))
def links():
    src = (ROOT / "build.py").read_text()
    return sorted(set(re.findall(r'\("([^"]+)",\s*"[a-z0-9]+",\s*"(https://[^"]+)"\)', src)))

cmd = sys.argv[1] if len(sys.argv) > 1 else "due"
if cmd == "due":
    last = next((r for r in reversed(S["runs"]) if r.get("done")), None)
    recent = last and last["date"] >= (date.fromisoformat(today) - timedelta(days=6)).isoformat()
    print(f"DONE {last['date']}: {last.get('summary', '')}" if recent else "DUE")
elif cmd == "next":
    st, ln = states(), links()
    a, b = S["law_next"] % len(st), S["link_next"] % len(ln)
    print("LAW (re-open the cited official source for each, read twice):")
    for i in range(4): print("  data/pet/pages/" + st[(a + i) % len(st)])
    print("PARTNER LINKS (open each once, confirm it is still that company's page):")
    for i in range(10): print("  %s  %s" % ln[(b + i) % len(ln)])
    done_steps = [s["step"] for s in run()["steps"]]
    print("Steps already saved in this run:", ", ".join(done_steps) or "none")
elif cmd == "mark":
    step, note = sys.argv[2], " ".join(sys.argv[3:])
    r = run(); r["steps"].append({"step": step, "note": note})
    if step == "law": S["law_next"] = (S["law_next"] + 4) % max(1, len(states()))
    if step == "links": S["link_next"] = (S["link_next"] + 10) % max(1, len(links()))
    F.write_text(json.dumps(S, indent=1)); print("saved step:", step)
elif cmd == "done":
    r = run(); r["done"] = True; r["summary"] = " ".join(sys.argv[2:])
    S["runs"] = S["runs"][-40:]
    F.write_text(json.dumps(S, indent=1)); print("check-up recorded as done")
