#!/usr/bin/env python3
"""Check and save one batch of vet sweep findings.
python3 tools/vet_add.py <ST> /tmp/batch.json
batch.json: {"done_cities": ["City", ...], "state_done": false, "records": [ {...}, ... ]}
Bad records are refused with the reason (fix and re-run; good ones are saved either way). Duplicates are merged."""
import json, re, sys, datetime
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "data" / "vet" / "sweep"
KINDS = {"low_cost_vet", "free_vet", "spay_neuter", "vaccines", "emergency_24h", "bill_help", "pet_food", "mobile_clinic",
         "dental", "euthanasia", "microchip"}
BAD_HOST = re.compile(r"facebook\.com|instagram\.com|yelp\.com|google\.|petfinder|adoptapet|bestfriends\.org|nextdoor|mapquest|yellowpages", re.I)


def words(s):
    return len(re.findall(r"[A-Za-z0-9$']+", s or ""))


TEXT = ("name", "run_by", "city", "address", "zip", "service_area", "species", "eligibility", "booking", "hours", "payment", "phone",
        "website", "about", "checked", "email", "notes")


def and_join(xs):
    xs = [str(x).strip() for x in xs if str(x).strip()]
    return xs[0] if len(xs) == 1 else (", ".join(xs[:-1]) + " and " + xs[-1] if xs else "")


def fix_types(r):
    """The site builder expects plain text in the fact fields. A list of short words (species: ["dogs", "cats"]) is turned
    into text; anything else of the wrong type is refused, so one odd record can never stop the build (Dec 16, 2026)."""
    for k in TEXT:
        v = r.get(k)
        if v is None or isinstance(v, str): continue
        if isinstance(v, list) and all(isinstance(x, str) for x in v) and k in ("species", "service_area", "hours", "payment", "eligibility", "booking"):
            r[k] = and_join(v) if k in ("species", "service_area") else "; ".join(x.strip() for x in v if x.strip())
            continue
        return f"{k} must be plain text, not a {type(v).__name__}"
    if isinstance(r.get("src"), str):  # one address given as text instead of a list
        r["src"] = [u for u in re.split(r"[\s,;]+", r["src"]) if u.startswith("http")]
    for k in ("kinds", "src", "services"):
        v = r.get(k)
        if v is not None and not (isinstance(v, list) and all(isinstance(x, str) for x in v)): return f"{k} must be a list of text items"
    v = r.get("prices")
    if v is not None:
        if not (isinstance(v, list) and all(isinstance(x, dict) for x in v)): return "prices must be a list of {item, price, as_shown}"
        for x in v:
            for kk, vv in x.items():
                if not isinstance(vv, (str, int, float, bool, type(None))): return f"price field {kk} must be plain text or a number"
    return ""


def why_not(r, st):
    if not isinstance(r, dict): return "a record must be an object"
    t = fix_types(r)
    if t: return t
    if r.get("state") not in (st, "US"): return "state must be " + st
    if not (r.get("name") or "").strip(): return "no name"
    k = r.get("kinds") or []
    if not k or not set(k) <= KINDS: return "kinds must be a list from " + ", ".join(sorted(KINDS))
    if not (r.get("website") or "").startswith("http") or BAD_HOST.search(r["website"]): return "website must be the organization's own site"
    src = r.get("src") or []
    if not src or any(BAD_HOST.search(u) for u in src): return "src must list the own-site or government pages the facts came from"
    if not (r.get("city") or r.get("service_area")): return "needs a city or a service_area"
    if words(r.get("about")) < 60: return "about must be 60+ words in our own words, facts only"
    if len([s for s in (r.get("services") or []) if s.strip()]) < 2: return "list at least 2 services"
    for p in r.get("prices") or []:
        if not (p.get("item") and p.get("price") and p.get("as_shown")): return "each price needs item, price and as_shown (month year)"
    if "emergency_24h" in k and not r.get("open_24h_confirmed"): return "emergency_24h needs open_24h_confirmed: true (own site says 24 hours)"
    if not r.get("checked"): return "needs checked (e.g. December 2026)"
    return ""


def key(r):
    return (re.sub(r"[^a-z0-9]", "", r["name"].lower()), (r.get("city") or "").lower())


def main():
    st, batch = sys.argv[1], json.loads(Path(sys.argv[2]).read_text())
    f = D / f"{st}.json"
    s = json.loads(f.read_text()) if f.exists() else {"state": st, "state_done": False, "cities": {}, "records": []}
    have = {key(r): i for i, r in enumerate(s["records"])}
    added = merged = 0
    refused = []
    for r in batch.get("records", []):
        w = why_not(r, st)
        if w:
            refused.append(f'{r.get("name")}: {w}'); continue
        if key(r) in have:
            old = s["records"][have[key(r)]]
            r["kinds"] = sorted(set(old.get("kinds", [])) | set(r["kinds"]))
            r["src"] = list(dict.fromkeys(old.get("src", []) + r["src"]))
            if words(old.get("about")) > words(r.get("about")): r["about"] = old["about"]
            s["records"][have[key(r)]] = r; merged += 1
        else:
            have[key(r)] = len(s["records"]); s["records"].append(r); added += 1
    today = datetime.date.today().isoformat()
    for c in batch.get("done_cities", []):
        s["cities"].setdefault(c, today)
    if batch.get("state_done"): s["state_done"] = True
    # Second pass (Dec 13, 2026): a city only counts as done with proof of the work: at least 6 organizations examined,
    # or at least 12 searches when fewer than 6 organizations exist to examine.
    bad2 = []
    for c in batch.get("done_cities2", []):
        ex = [e for e in (batch.get("examined", {}).get(c) or []) if isinstance(e, dict) and e.get("name") and e.get("outcome")]
        sr = [q for q in (batch.get("searches", {}).get(c) or []) if isinstance(q, str) and len(q) > 8]
        if len(ex) >= 6 or (len(set(sr)) >= 12):
            n_rec = sum(1 for r in s["records"] if (r.get("city") or "").lower() == c.lower())
            s.setdefault("cities2", {})[c] = {"date": today, "examined": len(ex), "searches": len(set(sr)), "records_now": n_rec,
                                              "outcomes": [[e["name"][:80], e.get("website", "")[:120], e["outcome"][:60]] for e in ex][:40]}
        else:
            bad2.append(f"{c}: second pass needs 6+ organizations in examined[{c!r}] (name, website, outcome) or 12+ different searches in searches[{c!r}]; got {len(ex)} and {len(set(sr))}")
    if batch.get("done_cities2") is not None:
        f.write_text(json.dumps(s, indent=1, ensure_ascii=False))
        print(f"{st}: second pass, {len(s.get('cities2', {}))} cities done")
        for x in bad2: print("  NOT COUNTED", x)
    f.write_text(json.dumps(s, indent=1, ensure_ascii=False))
    print(f"{st}: +{added} new, {merged} merged, {len(refused)} refused; file now has {len(s['records'])} records, {len(s['cities'])} cities done")
    for x in refused: print("  REFUSED", x)


if __name__ == "__main__":
    main()
