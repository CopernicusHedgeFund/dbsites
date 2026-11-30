"""Pull active household-goods carriers with active operating authority from the public FMCSA Company Census File.
Source: FMCSA Open Data Program (data.transportation.gov, dataset az4n-8mr2). Terms checked Nov 30, 2026 (data/sources.json).
Approved by Ward on Nov 30, 2026 ("approve the GitHub data job").
Company records only: officer names, email addresses and cell phone numbers are never requested."""
import csv, gzip, json, os, time, urllib.request, urllib.parse, urllib.error
UA = {"User-Agent": "movingcompanylookup.com data build (hello@movingcompanylookup.com)"}
B = "https://data.transportation.gov/resource/az4n-8mr2.json?"
CARGO = ["crgo_genfreight","crgo_household","crgo_metalsheet","crgo_motoveh","crgo_drivetow","crgo_logpole","crgo_bldgmat","crgo_mobilehome","crgo_machlrg","crgo_produce","crgo_liqgas","crgo_intermodal","crgo_passengers","crgo_oilfield","crgo_livestock","crgo_grainfeed","crgo_coalcoke","crgo_meat","crgo_garbage","crgo_usmail","crgo_chem","crgo_drybulk","crgo_coldfood","crgo_beverages","crgo_paperprod","crgo_utility","crgo_farmsupp","crgo_construct","crgo_waterwell","crgo_cargoothr"]
F = ["dot_number","legal_name","dba_name","phy_street","phy_city","phy_state","phy_zip","phone","power_units","truck_units","total_drivers","total_cdl",
     "carrier_operation","business_org_desc","docket1prefix","docket1","docket1_status_code","safety_rating","safety_rating_date","review_date",
     "add_date","mcs150_date","mcs150_mileage","mcs150_mileage_year","classdef","hm_ind","carship"]
W = "crgo_household='X' AND status_code='A' AND docket1_status_code='A'"
PAGE = 5000
rows, off = [], 0
def fetch(off):
    u = B + urllib.parse.urlencode({"$select": ",".join(F + CARGO), "$where": W, "$order": "dot_number", "$limit": PAGE, "$offset": off})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            msg = f"HTTP {e.code} at offset {off}: {e.read()[:800]!r}"
        except Exception as e:
            msg = f"{type(e).__name__} at offset {off}: {e}"
        time.sleep(10 * (attempt + 1))
    open("data/move/_fetch_error.txt", "w").write(msg + "\n")
    raise SystemExit(msg)
while True:
    page = fetch(off)
    rows += page
    if len(page) < PAGE: break
    off += PAGE; time.sleep(1)
with gzip.open("data/move/census_hhg.csv.gz", "wt", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(F + ["cargo"])
    for r in rows:
        if (r.get("business_org_desc") or "") == "INDIVIDUAL": continue      # sole proprietors: the legal name is a person's name
        w.writerow([r.get(k, "") for k in F] + [";".join(c[5:] for c in CARGO if r.get(c) == "X")])
json.dump({"pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "where": W, "rows_from_source": len(rows)}, open("data/move/census_hhg_meta.json", "w"))
if os.path.exists("data/move/_fetch_error.txt"): os.remove("data/move/_fetch_error.txt")
print(len(rows))
