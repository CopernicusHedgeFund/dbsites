#!/usr/bin/env python3
"""What a vet sweep lane does next.  python3 tools/vet_next.py <lane number> [how many cities]
Prints the lane's next piece of work: a state's statewide step, or its next cities."""
import json, sys
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "data" / "vet"
lane, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 6
states = json.loads((D / "lanes.json").read_text())[lane]
cities = json.loads((D / "cities.json").read_text())
left = 0
todo = None
for st in states:
    f = D / "sweep" / f"{st}.json"
    s = json.loads(f.read_text()) if f.exists() else {}
    if not s.get("state_done"):
        todo = todo or ("STATE", st, [])
        left += 1
    rest = [c for c in cities.get(st, []) if c not in s.get("cities", {})]
    left += len(rest)
    if rest and not todo:
        todo = ("CITIES", st, rest[:n])
if not todo:
    # Second pass (Dec 13, 2026): the first pass was fast and thin (640 records, 49 cities with 3 or more, none in DC).
    # Every city with fewer than 3 records is researched again, 2 at a time, emptiest first, by the deeper method in
    # tools/vet_sweep.md ("Second pass").
    left2, pick = 0, None
    for st in states:
        f = D / "sweep" / f"{st}.json"
        s = json.loads(f.read_text()) if f.exists() else {}
        cnt = {}
        for r in s.get("records", []):
            cnt[(r.get("city") or "").lower()] = cnt.get((r.get("city") or "").lower(), 0) + 1
        rest = [c for c in cities.get(st, []) if c not in s.get("cities2", {}) and cnt.get(c.lower(), 0) < 3]
        rest.sort(key=lambda c: cnt.get(c.lower(), 0))
        left2 += len(rest)
        if rest and not pick:
            pick = (st, rest[:2], sorted({r["name"] for r in s.get("records", [])}))
    if not pick:
        print("ALL DONE for lane", lane)
    else:
        print(f"NEXT (SECOND PASS): cities in {pick[0]}: " + " | ".join(pick[1]) + f"   (second-pass cities left for this lane: {left2})")
        print("Already recorded in this state (do not re-research these; note them as outcome 'already have'): " + "; ".join(pick[2]))
elif todo[0] == "STATE":
    print(f"NEXT: statewide step for {todo[1]}   (pieces left for this lane: {left})")
else:
    print(f"NEXT: cities in {todo[1]}: " + " | ".join(todo[2]) + f"   (pieces left for this lane: {left})")
