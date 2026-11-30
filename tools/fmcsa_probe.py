"""One-off: record the public FMCSA Company Census File's column list and two sample rows so the mover pages can be designed.
Approved by Ward on Nov 30, 2026 ("approve the GitHub data job")."""
import json, urllib.request
UA = {"User-Agent": "movingcompanylookup.com data build (hello@movingcompanylookup.com)"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r:
        return json.load(r)
base = "https://data.transportation.gov"
out = {}
for ds in ["az4n-8mr2"]:
    meta = get(f"{base}/api/views/{ds}.json")
    out[ds] = {"name": meta.get("name"), "license": meta.get("license"), "licenseId": meta.get("licenseId"),
               "attribution": meta.get("attribution"), "rowsUpdatedAt": meta.get("rowsUpdatedAt"),
               "columns": [[c["fieldName"], c["name"], c["dataTypeName"]] for c in meta.get("columns", [])],
               "sample": get(f"{base}/resource/{ds}.json?$limit=2")}
    try:
        out[ds]["count"] = get(f"{base}/resource/{ds}.json?$select=count(*)")
    except Exception as e:
        out[ds]["count"] = str(e)
json.dump(out, open("data/move/_probe.json", "w"), indent=1)
print("ok")
