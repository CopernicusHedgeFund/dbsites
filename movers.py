"""Mover record pages for movingcompanylookup.com, built from the public FMCSA Company Census File
(data/move/census_hhg.csv.gz, refreshed weekly by .github/workflows/fmcsa_fetch.yml).

Who gets a page (v1, "start small and strong"):
  * active USDOT record with active operating authority, household goods listed as cargo, and no cargo type other than
    household goods and general freight;
  * a business name that says it moves or stores (so records filed under a person's own name are left out);
  * 5 to 2,000 power units and at least 1 driver reported (drops obvious data-entry errors).
Every figure is shown exactly as the carrier reported it to FMCSA. Nothing is rounded or estimated."""
import csv, gzip, json, re, statistics
from datetime import date
from html import escape as esc
import art
from pathlib import Path

ROOT = Path(__file__).parent
SRC_URL = "https://data.transportation.gov/Trucking-and-Motorcoaches/Company-Census-File/az4n-8mr2"
STATES = {"AL":"Alabama","AK":"Alaska","AZ":"Arizona","AR":"Arkansas","CA":"California","CO":"Colorado","CT":"Connecticut","DE":"Delaware","DC":"District of Columbia","FL":"Florida","GA":"Georgia","HI":"Hawaii","ID":"Idaho","IL":"Illinois","IN":"Indiana","IA":"Iowa","KS":"Kansas","KY":"Kentucky","LA":"Louisiana","ME":"Maine","MD":"Maryland","MA":"Massachusetts","MI":"Michigan","MN":"Minnesota","MS":"Mississippi","MO":"Missouri","MT":"Montana","NE":"Nebraska","NV":"Nevada","NH":"New Hampshire","NJ":"New Jersey","NM":"New Mexico","NY":"New York","NC":"North Carolina","ND":"North Dakota","OH":"Ohio","OK":"Oklahoma","OR":"Oregon","PA":"Pennsylvania","RI":"Rhode Island","SC":"South Carolina","SD":"South Dakota","TN":"Tennessee","TX":"Texas","UT":"Utah","VT":"Vermont","VA":"Virginia","WA":"Washington","WV":"West Virginia","WI":"Wisconsin","WY":"Wyoming"}
NAME_OK = re.compile(r"\b(MOV(E|ES|ER|ERS|ING)|VAN LINES?|RELOCATIONS?|STORAGE|TRANSFER)\b")
OPER = {"A": ("interstate", "It is registered as an interstate carrier, which means it may carry household goods across state lines under its federal operating authority."),
        "B": ("intrastate (hazardous materials)", "It is registered as an intrastate carrier, which means its federal registration covers moves inside one state. State rules, not federal ones, govern most of its moving work."),
        "C": ("intrastate", "It is registered as an intrastate carrier, which means its federal registration covers moves inside one state. State rules, not federal ones, govern most of its moving work.")}
RATING = {"S": "Satisfactory", "C": "Conditional", "U": "Unsatisfactory"}
SMALL = {"AND", "OF", "THE", "A", "IN", "FOR"}
KEEP_UP = {"LLC", "INC", "LP", "LLP", "USA", "US", "II", "III", "IV", "DBA", "NYC", "LA", "DC", "PA", "CO"}


def num(x):
    try:
        return int(float(x))
    except Exception:
        return 0


def nice(name):
    out = []
    for i, w in enumerate(re.sub(r"\s+", " ", name.strip()).split(" ")):
        core = re.sub(r"[^A-Z0-9&]", "", w)
        if core in KEEP_UP and not (core == "CO" and i == 0):
            out.append(w.replace("CO", "Co") if core == "CO" else w)
        elif core in SMALL and i:
            out.append(w.lower())
        else:
            out.append("-".join(p[:1] + p[1:].lower() for p in w.split("-")))
    return " ".join(out)


def short_title(name, tail, n=60):
    """Long company names: cut the name at a word, keep the USDOT number whole."""
    cut = name[:n - len(tail) - 1]
    return cut[:cut.rfind(' ')].rstrip(' ,&-') + '…' + tail


def d(s):
    if not re.fullmatch(r"\d{8}", s or ""):
        return None
    try:
        return date(int(s[:4]), int(s[4:6]), int(s[6:]))
    except ValueError:
        return None


def long(dt):
    return dt.strftime("%B %-d, %Y")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def load():
    meta = json.loads((ROOT / "data/move/census_hhg_meta.json").read_text())
    pulled = date.fromisoformat(meta["pulled_utc"][:10])
    out = []
    with gzip.open(ROOT / "data/move/census_hhg.csv.gz", "rt", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cargo = set(r["cargo"].split(";"))
            dba = r["dba_name"].strip()
            if not re.search(r"[A-Za-z0-9]{2}", dba) or dba.upper() in ("NONE", "N/A", "NA", "SAME"):
                dba = r["dba_name"] = ""          # placeholder entries such as "--" are not a trading name
            name = dba or r["legal_name"].strip()
            if not cargo <= {"household", "genfreight"} or r["phy_state"] not in STATES or not r["phy_city"].strip():
                continue
            if not (NAME_OK.search(r["legal_name"].upper()) or NAME_OK.search(r["dba_name"].upper())):
                continue
            pu, dr = num(r["power_units"]), num(r["total_drivers"])
            if not (5 <= pu <= 2000) or dr < 1 or r["carrier_operation"] not in OPER or not r["docket1"]:
                continue
            r.update(pu=pu, dr=dr, cdl=num(r["total_cdl"]), name=nice(name), legal=nice(r["legal_name"]), city=nice(r["phy_city"]), st=r["phy_state"],
                     added=d(r["add_date"]), upd=d(r["mcs150_date"]), rated=d(r["safety_rating_date"]), miles=num(r["mcs150_mileage"]))
            out.append(r)
    return out, pulled


def pages(site):
    """Returns (mover_pages, state_pages) as dicts for Site.content_page."""
    rows, pulled = load()
    asof = f"FMCSA data pulled {long(pulled)}"
    by = {}
    for r in rows:
        by.setdefault(r["st"], []).append(r)
    movers, states = [], []
    used = set()
    tot = {"movers": 0, "states": 0, "pu": 0, "dr": 0}
    site.stats = tot
    site.search_index = []
    for st, lst in sorted(by.items()):
        sname = STATES[st]; spath = f"/states/{slug(sname)}/"
        n = len(lst)
        med_pu = statistics.median(x["pu"] for x in lst); med_dr = statistics.median(x["dr"] for x in lst)
        n_rated = sum(1 for x in lst if x["safety_rating"] in RATING)
        n_inter = sum(1 for x in lst if x["carrier_operation"] == "A")
        fmt = lambda v: f"{v:g}"
        for r in lst:
            base = f'/companies/{slug(r["name"])}-usdot-{r["dot_number"]}/'
            if base in used:
                continue
            used.add(base); r["path"] = base
            more = sum(1 for x in lst if x["pu"] > r["pu"]); same = sum(1 for x in lst if x["pu"] == r["pu"]) - 1
            oper, oper_txt = OPER[r["carrier_operation"]]
            docket = f'{r["docket1prefix"]}-{r["docket1"]}'
            src = lambda label, value: {"label": label, "value": value, "source": "fmcsa_open_data", "url": SRC_URL, "as_of": asof}
            facts = [src("USDOT number", r["dot_number"]), src("Registered name", r["legal"])]
            if r["dba_name"].strip():
                facts.append(src("Trade name", r["name"]))
            facts += [src("Location on file", f'{r["city"]}, {sname}'), src("Operating authority", f"{docket}, active"), src("Type of operation", oper.capitalize()),
                      src("Trucks and tractors reported", f'{r["pu"]:,}'), src("Drivers reported", f'{r["dr"]:,}' + (f' ({r["cdl"]:,} with a commercial license)' if r["cdl"] else ""))]
            rating = RATING.get(r["safety_rating"])
            facts.append(src("Federal safety rating", f'{rating}, issued {long(r["rated"])}' if rating and r["rated"] else (rating or "None on file")))
            if r["upd"]:
                facts.append(src("Registration last updated", long(r["upd"])))
            if r["added"]:
                facts.append(src("In federal records since", long(r["added"])))
            # --- size ---
            cmp_med = "more than" if r["pu"] > med_pu else ("fewer than" if r["pu"] < med_pu else "the same as")
            rank = (f'{more:,} report more trucks than {r["name"]} does' if more else f'none reports more trucks than {r["name"]} does')
            size = (f'<p>{esc(r["name"])} reports {r["pu"]:,} trucks and tractors and {r["dr"]:,} drivers. That is {cmp_med} the middle value for the {n:,} {sname} movers in this database, '
                    f'which is {fmt(med_pu)} trucks and {fmt(med_dr)} drivers. Of those {n:,} movers, {rank}' + (f', and {same:,} report the same number' if same > 0 else "") + ".</p>"
                    f'<p>These counts are what the company itself told the federal agency on its registration form. Nobody audits them line by line, so treat them as the company\'s own statement. '
                    + (f'It works out to {r["dr"] / r["pu"]:.2f} drivers for each truck. ' if r["pu"] else "")
                    + "A mover with more trucks is not better or worse. Size mostly tells you whether you are dealing with a small local outfit or a larger operation.</p>")
            # --- authority ---
            auth = (f'<p>{esc(r["name"])} holds active operating authority under docket number {docket}. {oper_txt}</p>'
                    f'<p>Of the {n:,} {sname} movers listed here, {n_inter:,} are registered for interstate work. If you are moving to another state, the mover you hire needs active interstate authority of its own, '
                    "or it must tell you in writing which carrier will actually haul your goods. A company that only arranges moves and hands them to someone else is a broker, and it must say so.</p>")
            # --- safety ---
            if rating and r["rated"]:
                yrs = (pulled - r["rated"]).days // 365
                saf = (f'<p>The federal record shows a {rating} safety rating for {esc(r["name"])}, issued on {long(r["rated"])}. That is {yrs:,} years before this data was pulled, '
                       "so it describes the company as it was then. A rating comes from an on-site federal compliance review, and many carriers are never reviewed again.</p>")
            elif rating:
                saf = f'<p>The federal record shows a {rating} safety rating for {esc(r["name"])}, with no date attached.</p>'
            else:
                saf = (f'<p>{esc(r["name"])} has no federal safety rating on file. That is the usual case, not a warning sign: only {n_rated:,} of the {n:,} {sname} movers in this database have one. '
                       "A rating is issued only after an on-site federal compliance review, and most carriers have never had one.</p>")
            saf += "<p>The three possible ratings are Satisfactory, Conditional and Unsatisfactory. This database shows the rating exactly as the federal file gives it and adds no score of its own.</p>"
            # --- freshness ---
            fresh = ""
            if r["upd"]:
                days = (pulled - r["upd"]).days
                fresh += (f'<p>The company last updated its federal registration on {long(r["upd"])}, {days:,} days before this data was pulled. Carriers are required to update that form every two years, '
                          + ("so this record is within that window." if days <= 731 else "so this record is past that window, and the truck and driver counts may be stale.") + "</p>")
            if r["miles"] and r["mcs150_mileage_year"]:
                fresh += f'<p>On that form it reported {r["miles"]:,} miles driven in {esc(r["mcs150_mileage_year"])}.</p>'
            if r["added"]:
                fresh += f'<p>Its USDOT record was created on {long(r["added"])}. June 1, 1974 is the earliest date in the federal file, so a company showing it may be older.</p>' if r["added"] == date(1974, 6, 1) else f'<p>Its USDOT record was created on {long(r["added"])}.</p>'
            check = ('<p>You can confirm every line on this page for free at the Federal Motor Carrier Safety Administration\'s own company lookup, at '
                     '<a href="https://safer.fmcsa.dot.gov/CompanySnapshot.aspx" rel="noopener nofollow">safer.fmcsa.dot.gov</a>. '
                     f'Search by USDOT number {r["dot_number"]}. The federal page also shows insurance filings and inspection results, which this page does not.</p>'
                     "<p>Before you hire any mover, ask for its USDOT number, check that the name and address match the federal record, and get the estimate in writing.</p>")
            bkind = {"S": "green", "C": "amber", "U": "red"}.get(r["safety_rating"], "grey")
            mart = ('<p>' + art.badge("blue", "Active federal authority") + art.badge("blue" if r["carrier_operation"] == "A" else "grey", oper.capitalize() + " mover", "check" if r["carrier_operation"] == "A" else "dot")
                    + art.badge(bkind, f"Safety rating: {rating}" if rating else "No safety rating on file", "check" if bkind == "green" else "dot") + '</p>'
                    + art.tiles([("truck", f'{r["pu"]:,}', "trucks and tractors reported"), ("driver", f'{r["dr"]:,}', "drivers reported"), ("doc", r["dot_number"], "USDOT number"), ("map", st, f'{r["city"]}, {sname}')]))
            size += (f'<h3>Trucks reported: {esc(r["name"])} and the {sname} middle value</h3>'
                     + art.bars([(r["name"], r["pu"], True), (f"{sname} middle value", med_pu, False)], "trucks reported"))
            r["_p"] = None
            site.search_index.append([r["name"], r["city"], st, str(r["dot_number"]), base, r["phy_zip"].strip()[:5]])
            p = {"path": base, "hub": None, "h1": f'{r["name"]}, {r["city"]}, {st}: federal mover record',
                 "title": next((t for t in (f'{r["name"]} ({r["city"]}, {st}): USDOT {r["dot_number"]} Record', f'{r["name"]}: USDOT {r["dot_number"]} Mover Record',
                                          f'{r["name"]}: USDOT {r["dot_number"]}') if len(t) <= 60), short_title(r["name"], f': USDOT {r["dot_number"]}')),
                 "desc": f'{r["name"]} in {r["city"]}, {sname}: USDOT {r["dot_number"]}, {docket}, {r["pu"]:,} trucks, {r["dr"]:,} drivers, safety rating {rating or "none on file"}. From federal records.',
                 "lede": (f'{esc(r["name"])} is a household goods mover in {esc(r["city"])}, {sname}, registered with the Federal Motor Carrier Safety Administration under USDOT number {r["dot_number"]}. '
                          f'This page shows what its federal registration says. It is a public record, not a review, and it does not rate the company.'),
                 "checked": long(pulled), "checked_iso": pulled.isoformat(), "crumbs": [("/states/", "Movers by state"), (spath, sname)],
                 "art": mart, "facts_h2": "Federal record at a glance", "facts": facts,
                 "sections": [{"h2": f"How big it is, compared with other {sname} movers", "html": size}, {"h2": "What its operating authority covers", "html": auth},
                              {"h2": "Safety rating", "html": saf}, {"h2": "How current this record is", "html": fresh or "<p>The federal file gives no update date for this record.</p>"},
                              {"h2": "How to check this mover yourself", "html": check}],
                 "faqs": [(f'What is the USDOT number for {r["name"]}?', f'{r["dot_number"]}. Its operating authority docket number is {docket}.'),
                          (f'Is {r["name"]} registered for interstate moves?', ("Yes. Its federal registration lists it as an interstate carrier with active operating authority." if r["carrier_operation"] == "A"
                                                                                else "Its federal registration lists it as an intrastate carrier, meaning moves inside one state.")),
                          (f'Does {r["name"]} have a federal safety rating?', (f'Yes: {rating}' + (f', issued {long(r["rated"])}.' if r["rated"] else ".")) if rating else "No. It has no federal safety rating on file, which is the case for most movers.")]}
            r["_p"] = p
            movers.append(p)
        # ---- state page ----
        lst2 = sorted([x for x in lst if "path" in x], key=lambda x: (-x["pu"], x["name"]))
        # related movers: same city first, then the rest of the state by closeness in size (internal links)
        for x in lst2:
            if not x.get("_p"):
                continue
            same = [y for y in lst2 if y is not x and y["city"] == x["city"]]
            rest = sorted([y for y in lst2 if y is not x and y["city"] != x["city"]], key=lambda y: (abs(y["pu"] - x["pu"]), y["name"]))
            rel = (same + rest)[:8]
            if rel:
                h2 = f'Other movers in {x["city"]} and elsewhere in {sname}' if same else f'Other {sname} movers of a similar size'
                li = "".join(f'<li><a href="{y["path"]}">{esc(y["name"])}</a>, {esc(y["city"])}: {y["pu"]:,} trucks</li>' for y in rel)
                x["_p"]["sections"].append({"h2": h2, "html": f'<ul>{li}</ul><p>See all <a href="{spath}">{len(lst2):,} moving companies in {sname}</a>.</p>'})
        trs = "".join(f'<tr><td><a href="{x["path"]}">{esc(x["name"])}</a></td><td>{esc(x["city"])}</td><td>{x["pu"]:,}</td><td>{x["dr"]:,}</td><td>{RATING.get(x["safety_rating"], "None")}</td></tr>' for x in lst2)
        top = lst2[0]; cities = {}
        for x in lst2:
            cities[x["city"]] = cities.get(x["city"], 0) + 1
        topc = sorted(cities.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
        s_src = lambda label, value: {"label": label, "value": value, "source": "fmcsa_open_data", "url": SRC_URL, "as_of": asof}
        sfacts = [s_src(f"{sname} movers in this database", f"{len(lst2):,}"), s_src("Registered for interstate moves", f"{n_inter:,}"), s_src("With a federal safety rating on file", f"{n_rated:,}"),
                  s_src("Middle value, trucks per mover", fmt(med_pu)), s_src("Middle value, drivers per mover", fmt(med_dr)),
                  s_src("Most trucks reported", f'{top["name"]}, {top["city"]}: {top["pu"]:,}')]
        body1 = (f'<p>This page lists {len(lst2):,} household goods movers based in {sname} that hold active federal operating authority and report at least 5 trucks. '
                 f'{n_inter:,} of them are registered for interstate moves, and {n_rated:,} have a federal safety rating on file. The cities with the most listed movers are '
                 + ", ".join(f"{esc(c)} ({k:,})" for c, k in topc) + ".</p>"
                 "<p>The list is built from the federal government's own registration file. A mover appears here because of what it filed, not because it paid, and no mover can pay to be added, removed or moved up. "
                 "The table is sorted by the number of trucks each company reports, largest first. That is a measure of size only.</p>")
        body2 = ("<p>Start with the federal record. Ask the mover for its USDOT number and compare the name and address it gives you with what is on file. If you are moving out of state, check that it is registered for interstate moves. "
                 "A safety rating, where one exists, tells you the result of a past federal review. Most movers have none, and that alone means nothing.</p>"
                 f"<p>Smaller local movers that report fewer than 5 trucks are not listed yet. Moves that stay inside {sname} may also be covered by state rules that this federal file does not show.</p>")
        sart = art.tiles([("box", f"{len(lst2):,}", f"{sname} movers listed"), ("road", f"{n_inter:,}", "registered for interstate moves"),
                          ("truck", f'{sum(x["pu"] for x in lst2):,}', "trucks and tractors reported"), ("driver", f'{sum(x["dr"] for x in lst2):,}', "drivers reported")])
        chart = (f'<h3>The {min(10, len(lst2)):,} {sname} movers reporting the most trucks</h3>' + art.bars([(x["name"], x["pu"], False) for x in lst2[:10]], "trucks reported")) if len(lst2) >= 3 else ""
        tot["movers"] += len(lst2); tot["states"] += 1; tot["pu"] += sum(x["pu"] for x in lst2); tot["dr"] += sum(x["dr"] for x in lst2)
        # ---- city pages (cities with 3 or more listed movers) ----
        bycity = {}
        for x in lst2:
            bycity.setdefault(x["city"], []).append(x)
        big = {c: v for c, v in bycity.items() if len(v) >= 3}
        cpath = lambda c: f"/cities/{slug(c)}-{st.lower()}/"
        city_links = ""
        for c, v in sorted(big.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            k = len(v); ci = sum(1 for x in v if x["carrier_operation"] == "A"); cr = sum(1 for x in v if x["safety_rating"] in RATING)
            cmed = statistics.median(x["pu"] for x in v); ctop = v[0]; tpu = sum(x["pu"] for x in v); tdr = sum(x["dr"] for x in v)
            ctrs = "".join(f'<tr><td><a href="{x["path"]}">{esc(x["name"])}</a></td><td>{x["dot_number"]}</td><td>{x["pu"]:,}</td><td>{x["dr"]:,}</td><td>{OPER[x["carrier_operation"]][0].capitalize()}</td><td>{RATING.get(x["safety_rating"], "None")}</td></tr>' for x in v)
            others = [o for o in sorted(big, key=lambda o: (-len(big[o]), o)) if o != c][:8]
            oth = ("<p>Other " + sname + " cities with listed movers: " + ", ".join(f'<a href="{cpath(o)}">{esc(o)}</a> ({len(big[o]):,})' for o in others) + ".</p>") if others else ""
            cf = [s_src(f"Movers based in {c} in this database", f"{k:,}"), s_src("Registered for interstate moves", f"{ci:,}"), s_src("With a federal safety rating on file", f"{cr:,}"),
                  s_src("Trucks and tractors reported, all together", f"{tpu:,}"), s_src("Drivers reported, all together", f"{tdr:,}"),
                  s_src("Middle value, trucks per mover", fmt(cmed)), s_src("Most trucks reported", f'{ctop["name"]}: {ctop["pu"]:,}')]
            c1 = (f'<p>This page lists the {k:,} household goods movers whose federal registration gives {esc(c)}, {sname} as their place of business, and that hold active federal operating authority and report at least 5 trucks. '
                  f'{ci:,} of the {k:,} are registered for interstate moves, which means they may carry household goods across state lines. {cr:,} have a federal safety rating on file. '
                  f'Across {sname} as a whole, this database lists {len(lst2):,} movers, so {esc(c)} accounts for {k:,} of them.</p>'
                  f'<p>Together the {esc(c)} movers listed here report {tpu:,} trucks and tractors and {tdr:,} drivers. The middle value is {fmt(cmed)} trucks per mover, against {fmt(med_pu)} for {sname} overall. '
                  f'The largest by reported trucks is {esc(ctop["name"])}, with {ctop["pu"]:,}.</p>'
                  "<p>The city shown is the one on the mover's federal registration. A mover based in a nearby town may also work here, and a mover listed here may serve a much wider area, so also look at the "
                  f'<a href="{spath}">full {sname} list</a>.</p>')
            c2 = ("<p>Pick a mover from the table and open its page to see its full federal record. Then ask the mover for its USDOT number yourself and check that it matches. The company named on your written estimate should be the same company, at the same address, as the one on the federal record.</p>"
                  "<p>If you are moving to another state, choose a mover marked Interstate in the table, or get it in writing which carrier will haul your goods. A safety rating of None is the usual case and is not a warning: a rating exists only after an on-site federal review. "
                  "Nothing in this table is a review or a recommendation, and no mover can pay to appear here or to move up the list.</p>" + oth)
            cart = art.tiles([("box", f"{k:,}", f"movers based in {c}"), ("road", f"{ci:,}", "registered for interstate moves"), ("truck", f"{tpu:,}", "trucks and tractors reported"), ("driver", f"{tdr:,}", "drivers reported")])
            cchart = f'<h3>Trucks reported by each {esc(c)} mover</h3>' + art.bars([(x["name"], x["pu"], False) for x in v[:10]], "trucks reported")
            states.append({"path": cpath(c), "hub": "/cities/", "abbr": st, "n": k, "art": cart, "h1": f"Moving companies in {c}, {st}: federal records",
                           "title": next((t for t in (f"Moving Companies in {c}, {st}: {k:,} Federal Records", f"Movers in {c}, {st}: {k:,} Federal Records") if len(t) <= 60), short_title(f"Movers in {c}, {st}", "")),
                           "desc": f"{k:,} moving companies based in {c}, {sname} with active federal operating authority: USDOT number, trucks, drivers and safety rating for each, from public records.",
                           "lede": f"Federal registration records for the {k:,} moving companies based in {esc(c)}, {sname}, with the USDOT number, trucks, drivers and safety rating each one has on file.",
                           "checked": long(pulled), "checked_iso": pulled.isoformat(), "crumbs": [("/states/", "Movers by state"), (spath, sname)], "facts_h2": f"{c} movers at a glance", "facts": cf,
                           "sections": [{"h2": f"What this {c} list covers", "html": c1}, {"h2": f"{c} movers and their federal records", "html": cchart + f'<table><tr><th>Mover</th><th>USDOT</th><th>Trucks</th><th>Drivers</th><th>Operation</th><th>Safety rating</th></tr>{ctrs}</table>'},
                                        {"h2": f"How to check a mover in {c}", "html": c2}],
                           "faqs": [(f"How many moving companies are based in {c}, {st}?", f"This database lists {k:,} with active federal operating authority and at least 5 trucks reported. {ci:,} of them are registered for interstate moves."),
                                    (f"Which {c} mover reports the most trucks?", f'{ctop["name"]}, with {ctop["pu"]:,} trucks and tractors on its federal registration. That is a measure of size only.')]})
            tot["cities"] = tot.get("cities", 0) + 1
            for x in v:
                if x.get("_p"):
                    x["_p"]["sections"][-1]["html"] += f'<p>See all <a href="{cpath(c)}">{k:,} moving companies in {esc(c)}, {st}</a>.</p>'
        if big:
            city_links = "<h3>" + sname + " cities</h3><p>" + ", ".join(f'<a href="{cpath(c)}">{esc(c)}</a> ({len(v):,})' for c, v in sorted(big.items(), key=lambda kv: (-len(kv[1]), kv[0]))) + ".</p>"
            body2 += city_links
        states.append({"path": spath, "hub": "/states/", "abbr": st, "n": len(lst2), "art": sart, "h1": f"Moving companies in {sname}: federal records", "title": f"Moving Companies in {sname}: {len(lst2):,} Federal Records",
                       "desc": f"{len(lst2):,} {sname} moving companies with active federal operating authority: USDOT number, trucks, drivers and safety rating for each, from public federal records.",
                       "lede": f"Federal registration records for {len(lst2):,} moving companies based in {sname}, with the trucks, drivers and safety rating each one has on file.",
                       "checked": long(pulled), "checked_iso": pulled.isoformat(), "crumbs": [("/states/", "Movers by state")], "facts_h2": f"{sname} at a glance", "facts": sfacts,
                       "sections": [{"h2": f"What this list covers", "html": body1},
                                    {"h2": f"{sname} movers by size", "html": chart + f'<table><tr><th>Mover</th><th>City</th><th>Trucks</th><th>Drivers</th><th>Safety rating</th></tr>{trs}</table>'},
                                    {"h2": "How to use these records", "html": body2}]})
    import collections
    dup = collections.Counter(p["h1"] for p in movers)
    for p in movers:
        if dup[p["h1"]] > 1:
            p["h1"] = p["h1"].replace(": federal mover record", f' (USDOT {p["path"].rstrip("/").split("-")[-1]}): federal mover record')
    return movers, states
