import pathlib, re
"""Home page, section hubs and About page. Hubs are only built for sections that have pages."""
from html import escape as esc
import art
import json as _json

HUBS = {
    "pet": {
        "/companies/": ("Who is behind each brand", "Pet insurance companies: who is behind each brand", "Who actually underwrites each pet insurance brand and what its own filings show, so you know who you are buying from."),
        "/states/": ("Your rights by state", "Pet insurance laws by state: your rights", "What your state's pet insurance law does for you: limits on waiting periods, days to cancel for a refund, and what insurers must tell you."),
        "/questions/": ("Before you buy: common questions", "Pet insurance questions, answered plainly", "Plain answers to the questions pet owners ask before buying insurance, with the law behind each answer."),
        "/vet-costs/": ("Veterinary costs", "What vet care costs", "What common veterinary procedures cost, from published public sources."),
        "/breeds/": ("Insurance by breed", "Pet insurance by dog breed", "For each breed: the health problems vets record most often, from published studies, and the policy terms to read with them in mind."),
    },
    "cat": {
        "/questions/": ("Before you insure your cat", "Cat insurance questions, answered plainly", "Plain answers to what cat owners ask before buying insurance, with the law or federal record behind each answer."),
        "/costs/": ("What cat insurance and cat care cost", "Cat insurance and vet costs", "What insurance for a cat costs and what common cat treatments cost, from published public sources."),
        "/companies/": ("Companies that insure cats", "Companies that insure cats: public-record profiles", "Public-record profiles of the companies that sell insurance for cats."),
    },
    "move": {
        "/companies/": ("Moving companies", "Moving company records", "Public registration, authority, insurance and safety records for moving companies."),
        "/states/": ("Movers by state", "Moving companies by state: federal records", "Moving companies in each state that hold active federal operating authority, with the trucks, drivers and safety rating each has on file."),
        "/cities/": ("Movers by city", "Moving companies by city: federal records", "Moving companies in each city that hold active federal operating authority, with the USDOT number, trucks, drivers and safety rating each has on file."),
        "/guides/": ("Know the rules before you sign", "Moving guides: know the rules before you sign", "Plain-English guides to estimates, damaged goods and checking a mover, from the federal rules that protect you."),
    },
}


ABBR = {"california": "CA", "delaware": "DE", "florida": "FL", "hawaii": "HI", "louisiana": "LA", "maryland": "MD", "montana": "MT", "new-hampshire": "NH", "ohio": "OH",
        "pennsylvania": "PA", "rhode-island": "RI", "vermont": "VT", "washington": "WA", "new-jersey": "NJ", "mississippi": "MS", "nebraska": "NE", "maine": "ME"}



LOOKUP_JS = r"""(function(){var q=document.getElementById('q'),o=document.getElementById('qr'),D=null,P=null,L=0,PL=0;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nk(s){return s.toLowerCase().replace(/saint /g,'st ').replace(/-/g,' ').replace(/[^a-z0-9 ]/g,'').replace(/\s+/g,' ').trim()}
function row(d,x){return '<li><a href="'+d[4]+'">'+esc(d[0])+'</a> <span>'+esc(d[1])+', '+d[2]+' &middot; USDOT '+d[3]+(x||'')+'</span></li>'}
function mi(a,b,c,e){var r=Math.PI/180,x=Math.sin((c-a)*r/2),y=Math.sin((e-b)*r/2),h=x*x+Math.cos(a*r)*Math.cos(c*r)*y*y;return 3958.8*2*Math.asin(Math.sqrt(h))}
function near(p){var m=[];for(var i=0;i<D.length;i++){var d=D[i];if(d.length>6)m.push([mi(p[2],p[3],d[5],d[6]),d])}m.sort(function(a,b){return a[0]-b[0]});return m.slice(0,6)}
function show(){var raw=q.value.trim();if(raw.length<2||!D){o.innerHTML='';return}
var v=nk(raw),w=v.split(' '),r=[],st='',city=v,m=raw.match(/^(.*?)[,\s]+([A-Za-z]{2})$/);
if(m){st=m[2].toUpperCase();city=nk(m[1])}
for(var i=0;i<D.length&&r.length<12;i++){var d=D[i],h=' '+nk(d[0]+' '+d[1]+' '+d[2]+' '+d[3]);if(w.every(function(x){return h.indexOf(' '+x)>=0}))r.push(d)}
var cityHit=D.some(function(d){var c=nk(d[1]);return c===v||(st&&c===city&&d[2]===st)}),out='';
if(!cityHit&&v.length>=3){if(!P){loadP()}else{var ps=P.filter(function(p){return nk(p[0])===v||(st&&nk(p[0])===city&&p[1]===st)});
if(st){var e=ps.filter(function(p){return p[1]===st&&nk(p[0])===city});if(e.length)ps=e}
ps=ps.slice(0,4);ps.forEach(function(p){var n=near(p).slice(0,ps.length>1?3:6);if(!n.length)return;
out+='<li class="nh"><b>No movers are listed in '+esc(p[0])+', '+p[1]+'.</b> The closest listed movers:</li>'+n.map(function(x){return row(x[1],' &middot; about '+Math.round(x[0])+' miles away')}).join('')});
if(out)out+='<li class="nn">Distances are approximate straight lines between places, not driving miles. A mover does not have to be near you to move you.</li>'}}
if(r.length)out+=(out?'<li class="nh"><b>Movers matching &ldquo;'+esc(raw)+'&rdquo; by name:</b></li>':'')+r.map(function(d){return row(d)}).join('');
o.innerHTML=out||'<li>No mover or city by that name in this database. It lists movers with active federal authority and at least 5 trucks. <a href="/guides/">See how to check any mover</a>.</li>'}
function load(){if(L)return;L=1;fetch('/assets/movers.json').then(function(r){return r.json()}).then(function(j){D=j;show()})}
function loadP(){if(PL)return;PL=1;fetch('/assets/places.json').then(function(r){return r.json()}).then(function(j){P=j;show()})}
q.addEventListener('focus',load);q.addEventListener('input',function(){load();show()})})();"""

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
        if site.key in ("pet", "cat") and p["path"].startswith("/states/"):
            p["abbr"] = ABBR.get(p["path"].strip("/").split("/")[-1], "")
        if p["hub"]:
            by_hub.setdefault(p["hub"], []).append(p)
    sections = ""
    hub_items = list(HUBS[site.key].items())
    if site.key == "move":
        hub_items.sort(key=lambda kv: 0 if kv[0] == "/guides/" else 1)
    for hub, (name, title, desc) in hub_items:
        ps = by_hub.get(hub)
        if not ps:
            continue
        extra = compare(ps) if hub == "/states/" and site.key in ("pet", "cat") else ""
        site.page(hub, title, desc, f'<h1>{esc(title)}</h1>\n<p class="lede">{esc(desc)}</p>\n' + site.cta_top({"path": hub}) + f'{extra}{cards(ps)}' + site.cta({"path": hub}), crumbs=())
        top6 = sorted(ps, key=lambda p: -p.get("n", 0))[:6] if site.key == "move" else ps[:6]
        more = f'<p><a href="{hub}">See all {len(ps):,}</a></p>' if len(ps) > 6 else ""
        sections += f'<h2><a href="{hub}">{esc(name)}</a></h2>\n{cards(top6)}\n{more}\n'
    top = f"""<h1>{esc(c['tagline'])}</h1>
<p class="lede">{c['what']}</p>"""
    st = getattr(site, "stats", None)
    if site.key == "move" and st:
        top = (f'<div class="hero"><div><h1>{esc(c["tagline"])}</h1><p class="lede">Look up any of {st["movers"]:,} moving companies in {st["states"]:,} states before you sign, and learn the rules that protect you. Free. No ads from movers, no paid rankings.</p></div>{art.HERO_MOVE}</div>'
               + art.tiles([("box", f'{st["movers"]:,}', "moving companies listed"), ("map", f'{st["states"]:,}', "states covered"), ("truck", f'{st["pu"]:,}', "trucks and tractors on record"), ("driver", f'{st["dr"]:,}', "drivers on record")])
               + f'<p>{c["what"]}</p>'
               + '<h2>Three checks before you hire a mover</h2><ul class="steps">'
               + f'<li>{art.ICON["search"]}<b>1. Get the USDOT number</b>Ask the mover for it, then find its record here or on the federal lookup.</li>'
               + f'<li>{art.ICON["doc"]}<b>2. Match the name and address</b>The company on your estimate should be the company on the federal record.</li>'
               + f'<li>{art.ICON["shield"]}<b>3. Check its authority</b>Moving to another state? The mover needs active interstate authority.</li></ul>')
    if site.key == "pet":
        nst = len(by_hub.get("/states/", []))
        top = (f'<div class="hero"><div><h1>{esc(c["tagline"])}</h1><p class="lede">Free, plain-English help for pet owners: waiting periods, refunds, preexisting conditions and the rules in {nst:,} states. No insurer pays us.</p></div>{art.HERO_PET}</div>'
               + art.tiles([("heart", "Free", "no sign-up, no sales calls"), ("map", f"{nst:,}", "state laws explained"), ("calendar", "10 to 30 days", "to change your mind, by state"), ("clock", "30 days", "longest illness wait these laws allow")])
               + '<h2>Four things to check before you buy</h2><ul class="steps" style="grid-template-columns:repeat(auto-fit,minmax(190px,1fr))">'
               + f'<li>{art.ICON["clock"]}<b>1. The waiting period</b>How long before coverage starts? <a href="/questions/pet-insurance-waiting-periods-by-state/">See what your state allows</a>.</li>'
               + f'<li>{art.ICON["calendar"]}<b>2. Your time to change your mind</b>You can send a new policy back for a refund. <a href="/questions/pet-insurance-free-look-period-by-state/">See how many days you get</a>.</li>'
               + f'<li>{art.ICON["scale"]}<b>3. Preexisting conditions</b>What counts, and who has to prove it. <a href="/questions/pet-insurance-preexisting-conditions-law/">Read the rules</a>.</li>'
               + f'<li>{art.ICON["shield"]}<b>4. Who is really behind the brand</b>The name on the ad is often not the insurer. <a href="/companies/">Look up a company</a>.</li></ul>'
               + f'<p>{c["what"]}</p>')
        bp = by_hub.get("/breeds/", [])
        if bp:
            names = [[x["path"].split("pet-insurance-for-")[1].strip("/").replace("-", " "), x["path"]] for x in bp]
            top += ('<form class="lookup" role="search" onsubmit="return false"><label for="bq"><b>Search by breed</b></label>'
                    '<input id="bq" type="search" autocomplete="off" placeholder="Type a dog breed, such as French Bulldog" aria-controls="bqr"><ul id="bqr" aria-live="polite"></ul></form>'
                    '<script>(function(){var B=' + _json.dumps(names) + ',q=document.getElementById("bq"),o=document.getElementById("bqr");'
                    'function t(s){return s.replace(/\\b[a-z]/g,function(c){return c.toUpperCase()})}'
                    'q.addEventListener("input",function(){var v=q.value.toLowerCase().replace(/[^a-z ]/g,"").trim();if(v.length<2){o.innerHTML="";return}'
                    'var r=B.filter(function(b){return b[0].indexOf(v)>=0||v.indexOf(b[0])>=0||(v.indexOf("frenchie")>=0&&b[0]=="french bulldog")||(v.indexOf("gsd")>=0&&b[0]=="german shepherd")});'
                    'o.innerHTML=r.length?r.map(function(b){return \'<li><a href="\'+b[1]+\'">Pet insurance for a \'+t(b[0])+\'</a></li>\'}).join(""):'
                    '\'<li>We do not have a page for that breed yet. The same checks apply to any dog: <a href="/questions/pet-insurance-preexisting-conditions-law/">what counts as preexisting</a>. <a href="/breeds/">See the breeds we cover</a>.</li>\'})})();</script>')
        order = ["/breeds/", "/questions/", "/states/", "/companies/", "/vet-costs/"]
        sections = ""
        for hub in order:
            ps = by_hub.get(hub)
            if ps:
                sections += f'<h2><a href="{hub}">{esc(HUBS["pet"][hub][0])}</a></h2>\n{cards(ps if hub == "/states/" else ps[:6])}\n'
    if site.key == "cat":
        top = (f'<div class="hero" style="background:linear-gradient(135deg,#f1e6fa 0%,#fff4dc 100%)"><div><h1>{esc(c["tagline"])}</h1><p class="lede">Free, plain-English help for cat owners: chronic illness, older cats, waiting periods and your rights. No insurer pays us.</p></div>{art.HERO_CAT}</div>'
               + art.tiles([("heart", "Free", "no sign-up, no sales calls"), ("paw", "Cats only", "written for cat owners"), ("scale", "Insurer", "must prove a condition is preexisting"), ("clock", "30 days", "longest illness wait state laws allow")])
               + f'<p>{c["what"]}</p>')
    bar = site.cta_top({"path": "/"})
    if site.key == "move" and getattr(site, "search_index", None):
        (site.dist / "assets").mkdir(exist_ok=True)
        idx = sorted(site.search_index)
        rows = [r[:5] for r in idx]
        pf, zf = pathlib.Path("data/move/places.json"), pathlib.Path("data/move/zcta.json")
        if pf.exists():
            places = _json.loads(pf.read_text())["places"]
            zips = _json.loads(zf.read_text())["zips"] if zf.exists() else {}
            nk = lambda s: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", s.lower().replace("saint ", "st ").replace("-", " "))).strip()
            pm = {(nk(n), st): (la, lo) for n, st, la, lo in places}
            for r, out in zip(idx, rows):
                pt = pm.get((nk(r[1]), r[2])) or zips.get(r[5] if len(r) > 5 else "")   # city centre first (big rural ZIP areas have centres far from town), ZIP area as the fallback
                if pt: out.extend(pt)
            (site.dist / "assets" / "places.json").write_text(_json.dumps(places, separators=(",", ":"), ensure_ascii=False))
        (site.dist / "assets" / "movers.json").write_text(_json.dumps(rows, separators=(",", ":"), ensure_ascii=False))
        bar = ('<form class="lookup" role="search" onsubmit="return false"><label for="q"><b>Look up a mover</b></label>'
               '<input id="q" type="search" autocomplete="off" placeholder="Company name, city or USDOT number" aria-controls="qr">'
               '<ul id="qr" aria-live="polite"></ul></form><script>' + LOOKUP_JS + '</script>') + bar
    k = top.find('class="tiles"')
    k = top.find("</ul>", k) if k >= 0 else -1
    top = (top[:k + 5] + bar + top[k + 5:]) if k >= 0 else top + bar   # quote bar straight under the hero tiles
    home = f"""{top}
{sections}
<h2>How this site works</h2>
<p>Every fact names the public record it came from and the date we checked it. We read each source's terms of use before using it, and we list them all on <a href="/sources/">Our sources</a>. Figures are shown exactly as the source gives them.</p>
<div class="box">{c['advice']}</div>"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": c["brand"], "url": site.url + "/"},
          {"@context": "https://schema.org", "@type": "Organization", "name": c["brand"], "url": site.url + "/", "email": c["contact"]}]
    site.page("/", c["home_title"], c["what"], home + site.cta({"path": "/"}), ld=ld)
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
