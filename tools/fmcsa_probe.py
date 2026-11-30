"""Counts of active household-goods movers in the public FMCSA Company Census File, to size the mover pages.
Approved by Ward on Nov 30, 2026 ("approve the GitHub data job"). Reads counts only; no personal fields."""
import json, urllib.request, urllib.parse
UA = {"User-Agent": "movingcompanylookup.com data build (hello@movingcompanylookup.com)"}
B = "https://data.transportation.gov/resource/az4n-8mr2.json?"
def q(**p):
    u = B + urllib.parse.urlencode({"$" + k: v for k, v in p.items()})
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180) as r:
        return json.load(r)
W = "crgo_household='X' AND status_code='A'"
out = {"where": W}
for name, grp in [("total", None), ("by_org", "business_org_desc"), ("by_operation", "carrier_operation"), ("by_state", "phy_state"),
                  ("by_fleetsize", "fleetsize"), ("by_rating", "safety_rating"), ("by_docket1prefix", "docket1prefix"), ("by_docket1_status", "docket1_status_code")]:
    try:
        out[name] = q(select="count(*)", where=W) if grp is None else q(select=f"{grp},count(*)", where=W, group=grp, order="count(*) DESC", limit=70)
    except Exception as e:
        out[name] = "ERR " + str(e)
try:
    out["with_docket"] = q(select="count(*)", where=W + " AND docket1 IS NOT NULL")
    out["power_units_ge_5"] = q(select="count(*)", where=W + " AND power_units::number >= 5")
    out["sample"] = q(select="dot_number,legal_name,dba_name,phy_city,phy_state,power_units,total_drivers,carrier_operation,business_org_desc,docket1prefix,docket1,docket1_status_code,safety_rating,safety_rating_date,add_date,mcs150_date,mcs150_mileage,mcs150_mileage_year,classdef,carship,fleetsize",
                      where=W + " AND power_units::number >= 50 AND business_org_desc='CORPORATION'", order="power_units::number DESC", limit=5)
except Exception as e:
    out["extra_err"] = str(e)
json.dump(out, open("data/move/_probe.json", "w"), indent=1)
print("ok")
