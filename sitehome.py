"""Home page, section hubs and About page. Hubs are only built for sections that have pages."""
from html import escape as esc
import art

HUBS = {
    "pet": {
        "/companies/": ("Pet insurance companies", "Pet insurance companies: public-record profiles", "Profiles of pet insurance companies built from public records: who underwrites each brand, what its filings show, and what regulators have on record."),
        "/states/": ("Pet insurance laws by state", "Pet insurance laws by state", "What each state's pet insurance law requires of insurers: disclosures, waiting periods, free-look periods and how to complain."),
        "/questions/": ("Pet insurance questions", "Pet insurance questions answered from public records", "Plain answers to common pet insurance questions, with the public source for each fact."),
        "/vet-costs/": ("Veterinary costs", "What vet care costs", "What common veterinary procedures cost, from published public sources."),
    },
    "cat": {
        "/questions/": ("Cat insurance questions", "Cat insurance questions answered from public records", "Plain answers to common questions about insurance for cats, with the public source for each fact."),
        "/costs/": ("What cat insurance and cat care cost", "Cat insurance and vet costs", "What insurance for a cat costs and what common cat treatments cost, from published public sources."),
        "/companies/": ("Companies that insure cats", "Companies that insure cats: public-record profiles", "Public-record profiles of the companies that sell insurance for cats."),
    },
    "move": {
        "/companies/": ("Moving companies", "Moving company records", "Public registration, authority, insurance and safety records for moving companies."),
        "/states/": ("Movers by state", "Moving companies by state: federal records", "Moving companies in each state that hold active federal operating authority, with the trucks, drivers and safety rating each has on file."),
        "/cities/": ("Movers by city", "Moving companies by city: federal records", "Moving companies in each city that hold active federal operating authority, with the USDOT number, trucks, drivers and safety rating each has on file."),
        "/guides/": ("Moving guides", "Guides to checking a moving company", "How to check a mover's registration, insurance and complaint record before you hire."),
    },
}


def cards(pages):
    return '<ul class="cards">' + "".join(
        f'<li>{("<div class=stabbr>" + p["abbr"] + "</div>") if p.get("abbr") else ""}<a href="{p["path"]}">{esc(p["h1"])}</a><div class="src">{esc(p["desc"])}</div></li>' for p in pages) + "</ul>"


def compare(ps):
    """Side-by-side table of the state law pages, built only from facts already on those pages."""
    def val(p, *keys):
        for f in p.get("facts", []):
            if any(k in f["label"].lower() for k in keys):
                return f["value"].split(" (")[0]
        return "See the state page"
    rows = "".join(f'<tr><td><a href="{p["path"]}">{esc(p["path"].strip("/").split("/")[-1].replace("-", " ").title())}</a></td>'
                   f'<td>{esc(val(p, "free look period", "right to cancel"))}</td><td>{esc(val(p, "waiting period for illness"))}</td><td>{esc(val(p, "waiting period for accidents", "waiting period after an accident"))}</td></tr>' for p in ps)
    return ('<h2>State pet insurance laws compared</h2><p>Each row comes from that state\'s own law. Open the state page for the section numbers and the full rules.</p>'
            f'<table><tr><th>State</th><th>Free look</th><th>Illness waiting period</th><th>Accident waiting period</th></tr>{rows}</table><h2>All state pages</h2>')


def build(site, built):
    c = site.c
    by_hub = {}
    for p in built:
        if p["hub"]:
            by_hub.setdefault(p["hub"], []).append(p)
    sections = ""
    for hub, (name, title, desc) in HUBS[site.key].items():
        ps = by_hub.get(hub)
        if not ps:
            continue
        extra = compare(ps) if hub == "/states/" and site.key in ("pet", "cat") else ""
        site.page(hub, title, desc, f'<h1>{esc(title)}</h1>\n<p class="lede">{esc(desc)}</p>\n{extra}{cards(ps)}', crumbs=())
        sections += f'<h2><a href="{hub}">{esc(name)}</a></h2>\n{cards(ps[:6])}\n'
    top = f"""<h1>{esc(c['tagline'])}</h1>
<p class="lede">{c['what']}</p>"""
    st = getattr(site, "stats", None)
    if site.key == "move" and st:
        top = (f'<div class="hero"><div><h1>{esc(c["tagline"])}</h1><p class="lede">Free, plain-English federal records for {st["movers"]:,} moving companies in {st["states"]:,} states. No ads from movers, no paid rankings.</p></div>{art.HERO_MOVE}</div>'
               + art.tiles([("box", f'{st["movers"]:,}', "moving companies listed"), ("map", f'{st["states"]:,}', "states covered"), ("truck", f'{st["pu"]:,}', "trucks and tractors on record"), ("driver", f'{st["dr"]:,}', "drivers on record")])
               + f'<p>{c["what"]}</p>'
               + '<h2>Three checks before you hire a mover</h2><ul class="steps">'
               + f'<li>{art.ICON["search"]}<b>1. Get the USDOT number</b>Ask the mover for it, then find its record here or on the federal lookup.</li>'
               + f'<li>{art.ICON["doc"]}<b>2. Match the name and address</b>The company on your estimate should be the company on the federal record.</li>'
               + f'<li>{art.ICON["shield"]}<b>3. Check its authority</b>Moving to another state? The mover needs active interstate authority.</li></ul>')
    home = f"""{top}
{sections}
<h2>How this site works</h2>
<p>Every fact names the public record it came from and the date we checked it. We read each source's terms of use before using it, and we list them all on <a href="/sources/">Our sources</a>. Figures are shown exactly as the source gives them.</p>
<div class="box">{c['advice']}</div>"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": c["brand"], "url": site.url + "/"},
          {"@context": "https://schema.org", "@type": "Organization", "name": c["brand"], "url": site.url + "/", "email": c["contact"]}]
    site.page("/", c["home_title"], c["what"], home, ld=ld)
    about = f"""<h1>About {esc(c['brand'])}</h1>
<p class="lede">{c['what']}</p>
<h2>Why it exists</h2>
<p>Most of what is written about this subject repeats what companies say about themselves. Public records say more: who is actually behind a brand, what it has filed with regulators, and what the law requires of it. Those records are scattered across government sites and hard to read. We collect them and write them up plainly.</p>
<h2>How we work</h2>
<p>We use public records and official publications only, we check each source's terms of use first, we write in our own words, and we show figures exactly as published. See <a href="/sources/">Our sources</a>.</p>
<h2>Who publishes it</h2>
<p>{esc(c['brand'])} is published by AltMountain LLC, PO Box 2341, Vail, CO 81658. It is independent and is not affiliated with any company it lists. Read <a href="/disclosure/">how we make money</a>.</p>
<h2>Contact</h2>
<p>Corrections and questions: <a href="mailto:{c['contact']}">{c['contact']}</a>.</p>"""
    site.page("/about/", f"About {c['brand']}", f"What {c['brand']} is, where its facts come from and who publishes it.", about)
