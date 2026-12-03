"""Fetch U.S. Census Bureau Gazetteer "places" file (city and town centre points) and save a compact copy.
Used only by the moving site's search box, to find the listed movers closest to a city that has none.
Source: U.S. Census Bureau Gazetteer Files (a work of the U.S. government). Runs in GitHub Actions."""
import io, json, re, sys, urllib.request, zipfile, pathlib
OUT = pathlib.Path("data/move/places.json")
URLS = [f"https://www2.census.gov/geo/docs/maps-data/data/gazetteer/{y}_Gazetteer/{y}_Gaz_place_national.zip" for y in (2025, 2024, 2023)]

def clean(name):
    name = re.sub(r"\s*\(.*?\)\s*$", "", name.strip())          # "(balance)"
    parts = name.split(" ")
    while len(parts) > 1 and (parts[-1].islower() or parts[-1] == "CDP"):   # legal suffix words are lower case: city, town, village...
        parts.pop()
    return " ".join(parts)

def main():
    raw = None
    for u in URLS:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "movingcompanylookup.com data fetch (hello@movingcompanylookup.com)"})
            raw = urllib.request.urlopen(req, timeout=120).read(); used = u; break
        except Exception as e:
            print("skip", u, e)
    if raw is None: sys.exit("no gazetteer file could be fetched")
    z = zipfile.ZipFile(io.BytesIO(raw)); txt = z.read(z.namelist()[0]).decode("utf-8", "replace")
    lines = txt.splitlines(); sep = "|" if "|" in lines[0] else "\t"
    head = [h.strip() for h in lines[0].split(sep)]
    ix = {h: i for i, h in enumerate(head)}
    rows, seen = [], set()
    for ln in lines[1:]:
        f = [x.strip() for x in ln.split(sep)]
        if len(f) < len(head): continue
        st, name = f[ix["USPS"]], clean(f[ix["NAME"]])
        try: lat, lon = round(float(f[ix["INTPTLAT"]]), 3), round(float(f[ix["INTPTLONG"]]), 3)
        except ValueError: continue
        names = [name] + ([re.split(r"[-/]", name)[0].strip()] if re.search(r"[-/]", name) else [])   # "Nashville-Davidson" also answers to "Nashville"
        for n in names:
            if n and (n.lower(), st) not in seen:
                seen.add((n.lower(), st)); rows.append([n, st, lat, lon])
    rows.sort()
    OUT.write_text(json.dumps({"source": used, "count": len(rows), "places": rows}, separators=(",", ":"), ensure_ascii=False))
    print(len(rows), "places from", used)
    # ZIP code areas, so each mover can be placed by the ZIP on its federal record
    zu = used.replace("_Gaz_place_national", "_Gaz_zcta_national")
    req = urllib.request.Request(zu, headers={"User-Agent": "movingcompanylookup.com data fetch (hello@movingcompanylookup.com)"})
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=120).read())); lines = z.read(z.namelist()[0]).decode("utf-8", "replace").splitlines()
    sep = "|" if "|" in lines[0] else "\t"; head = [h.strip() for h in lines[0].split(sep)]; ix = {h: i for i, h in enumerate(head)}
    zc = {}
    for ln in lines[1:]:
        f = [x.strip() for x in ln.split(sep)]
        try: zc[f[ix["GEOID"]]] = [round(float(f[ix["INTPTLAT"]]), 3), round(float(f[ix["INTPTLONG"]]), 3)]
        except (ValueError, IndexError): pass
    pathlib.Path("data/move/zcta.json").write_text(json.dumps({"source": zu, "count": len(zc), "zips": zc}, separators=(",", ":")))
    print(len(zc), "ZIP areas from", zu)

if __name__ == "__main__":
    main()
