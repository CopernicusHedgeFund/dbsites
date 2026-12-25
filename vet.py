"""lowcostvetnearme.com pages (site key "vet"). Called from build.py.

Two layers of data:
  * data/vet/sweep/<ST>.json  low-cost, free and emergency care programs, each read from the organization's own site
  * data/vet/clinics/         the general clinic directory (OpenStreetMap, ODbL, credit shown; plus clinics confirmed on their own sites)
Every page is built only from recorded facts. Prices, hours and phone numbers are shown exactly as recorded, never rounded.
No person's name is ever output (the OpenStreetMap "operator" and "email" fields are not used).
"""
import json, math, re, statistics
from collections import Counter, defaultdict
from html import escape as esc
from pathlib import Path
import art

ROOT = Path(__file__).parent
STATES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"}

# kind -> (address, short label, plural phrase, page title phrase, what a visitor is looking for)
CATS = [
    ("low_cost_vet", "low-cost-vets", "Low-cost vet clinics", "low-cost vet clinics", "Low-Cost Vet Clinics", "a nonprofit, shelter-run or reduced-fee clinic for exams, sick visits and basic care"),
    ("spay_neuter", "spay-neuter", "Low-cost spay and neuter", "low-cost and free spay and neuter programs", "Low-Cost Spay and Neuter", "a low-cost or free spay or neuter surgery, or a voucher that pays for one"),
    ("vaccines", "vaccine-clinics", "Low-cost vaccine clinics", "low-cost and free pet vaccine clinics", "Low-Cost Pet Vaccine Clinics", "low-cost or free rabies, distemper and other shots for a dog or cat"),
    ("emergency_24h", "emergency-vets", "24-hour emergency vets", "24-hour emergency animal hospitals", "24-Hour Emergency Vets", "an animal hospital that is open right now, including nights, weekends and holidays"),
    ("free_vet", "free-vet-care", "Free vet care", "free vet clinics and free-care programs", "Free Vet Care", "free veterinary care for owners who qualify"),
    ("bill_help", "help-with-vet-bills", "Help with vet bills", "programs that help pay vet bills", "Help With Vet Bills", "a grant, fund or charity that helps pay a veterinary bill"),
    ("pet_food", "pet-food-banks", "Pet food banks", "pet food banks and pantries", "Pet Food Banks and Pantries", "free pet food to get through a hard stretch"),
    ("mobile_clinic", "mobile-vet-clinics", "Low-cost mobile clinics", "low-cost mobile vet clinics", "Low-Cost Mobile Vet Clinics", "a low-cost clinic that travels to neighborhoods on a published schedule"),
    ("dental", "low-cost-pet-dental", "Low-cost pet dental care", "clinics with low-cost pet dental care", "Low-Cost Dog and Cat Dental Care", "a lower-cost dental cleaning or extraction for a dog or cat"),
    ("euthanasia", "low-cost-pet-euthanasia", "Low-cost end-of-life care", "clinics with low-cost end-of-life services", "Low-Cost Pet Euthanasia", "a humane, lower-cost end-of-life service for a pet"),
    ("microchip", "low-cost-microchipping", "Low-cost microchipping", "low-cost microchip clinics", "Low-Cost Pet Microchipping", "a low-cost microchip so a lost pet can be returned"),
]
CAT = {k: dict(slug=s, label=l, plural=p, title=t, want=w) for k, s, l, p, t, w in CATS}
ORDER = [c[0] for c in CATS]


INTRO = {
    "low_cost_vet": "A low-cost clinic is usually run by a humane society, a shelter, a veterinary school or a nonprofit, and its fees are held down by donations or grants. Some serve anyone. Others ask for proof of income or of where you live. They handle exams, sick visits, vaccines and often surgery and dental work, but few can keep a pet overnight.",
    "spay_neuter": "Spay and neuter is the service with the most help available. High-volume clinics do the surgery for a fraction of the usual price, and many cities, counties and states hand out vouchers that cover part or all of the cost. Cat surgery nearly always costs less than dog surgery, and dog prices usually rise with weight.",
    "vaccines": "Vaccine clinics keep prices low by skipping the full exam and doing shots only, often on a walk-in basis on set days. Many county animal services departments run free or very cheap rabies clinics a few times a year, because rabies shots are required by law in most places.",
    "emergency_24h": "These hospitals say on their own websites that they are open 24 hours a day, every day of the year. Emergency care is not low-cost: expect an exam fee before anything else is done. Ask for a written estimate, and ask about payment plans before treatment starts. If your pet is struggling to breathe, bleeding heavily, has collapsed or may have eaten something poisonous, go now.",
    "free_vet": "Free veterinary care exists, but it is aimed at particular groups: people on public assistance, seniors, veterans, and people without housing. Most programs cover basic care and vaccines, not surgery or emergencies, and they often run as pop-up clinics on set days.",
    "bill_help": "When a bill is already more than you can pay, these funds and charities may cover part of it. Most pay the clinic directly, need an application and a vet's estimate, and cannot help with bills you have already paid. Apply to several at once, because each has limited money.",
    "pet_food": "A pet food bank gives out free dog and cat food so that a rough month does not mean giving up a pet. Some are run by humane societies and some by ordinary food banks. Most ask only that you live in their area, and many limit how often you can come.",
    "mobile_clinic": "Mobile clinics bring low-cost care to neighborhoods that have no clinic nearby. They publish a schedule of stops. Most offer vaccines, microchips and basic exams, and some do spay and neuter surgery on board.",
    "dental": "Dental work is one of the most expensive routine services because the pet has to be put under anesthesia. Nonprofit clinics that offer it charge well under private-practice prices, but they often have long waits and may only take pets that are already their patients.",
    "euthanasia": "Saying goodbye is hard enough without a bill you cannot pay. Many humane societies and nonprofit clinics offer end-of-life services for a low fee, and some can arrange cremation. Call ahead: most need an appointment.",
    "microchip": "A microchip is the surest way for a lost pet to get home. Low-cost clinics and animal services departments often chip for a small flat fee, sometimes free at community events. Check whether the price includes registering the chip, because an unregistered chip cannot be traced to you.",
}

# ---------- moving pictures (original art drawn from basic shapes; CSS animation only, no scripts, no image files) ----------
# Motion stops for visitors whose device asks for reduced motion.
MOTION_CSS = """
.mv{display:block;width:100%;height:auto}.mv *{transform-box:fill-box}
@keyframes mv-wag{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(22deg)}}
@keyframes mv-sway{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(11deg)}}
@keyframes mv-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes mv-blink{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
@keyframes mv-rise{0%{transform:translateY(0) scale(.6);opacity:0}15%{opacity:1}100%{transform:translateY(-70px) scale(1.1);opacity:0}}
@keyframes mv-spin{to{transform:rotate(360deg)}}
@keyframes mv-step{0%,100%{opacity:0}12%,55%{opacity:1}}
@keyframes mv-beat{0%,100%{transform:scale(1)}18%{transform:scale(1.22)}36%{transform:scale(1)}54%{transform:scale(1.14)}}
@keyframes mv-drive{0%{transform:translateX(-170px)}100%{transform:translateX(760px)}}
@keyframes mv-flash{0%,49%{opacity:1}50%,100%{opacity:.15}}
@keyframes mv-drop{0%{transform:translateY(-34px);opacity:0}25%{opacity:1}70%,100%{transform:translateY(0);opacity:1}}
@keyframes mv-tongue{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.35)}}
@keyframes mv-float{0%,100%{transform:translate(0,0)}50%{transform:translate(6px,-8px)}}
.mv-wag{transform-origin:10% 90%;animation:mv-wag .55s ease-in-out infinite}
.mv-sway{transform-origin:10% 95%;animation:mv-sway 2.4s ease-in-out infinite}
.mv-bob{animation:mv-bob 2.2s ease-in-out infinite}.mv-bob2{animation:mv-bob 2.6s ease-in-out .4s infinite}
.mv-blink{transform-origin:center;animation:mv-blink 4.5s infinite}
.mv-rise{animation:mv-rise 3.6s ease-in infinite}.mv-rise2{animation:mv-rise 3.6s ease-in 1.2s infinite}.mv-rise3{animation:mv-rise 3.6s ease-in 2.4s infinite}
.mv-spin{transform-origin:center;animation:mv-spin 28s linear infinite}
.mv-beat{transform-origin:center;animation:mv-beat 1.5s ease-in-out infinite}
.mv-drive{animation:mv-drive 9s linear infinite}.mv-flash{animation:mv-flash .6s steps(1) infinite}.mv-flash2{animation:mv-flash .6s steps(1) .3s infinite}
.mv-drop{animation:mv-drop 2.4s ease-in infinite}.mv-drop2{animation:mv-drop 2.4s ease-in .5s infinite}.mv-drop3{animation:mv-drop 2.4s ease-in 1s infinite}
.mv-tongue{transform-origin:top;animation:mv-tongue .5s ease-in-out infinite}.mv-float{animation:mv-float 5s ease-in-out infinite}
.mvstrip{background:linear-gradient(135deg,#e3f6f3 0%,#fff4dc 100%);border-radius:16px;margin:18px 0 6px;overflow:hidden}
.mv-st{opacity:0;animation:mv-step 3.9s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.mv *{animation:none!important}.mv-st{opacity:1}}
"""
MOTION = ""   # the styles live in the site stylesheet (build.py adds MOTION_CSS), so they never count as page words
_T, _O, _D, _C = "#0b7a75", "#ff8a3d", "#3a2e2a", "#fff"


def _paw(x, y, s=1, fill=_T, cls="", delay=None):
    st = f' style="animation-delay:{delay}s"' if delay is not None else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}"{st} fill="{fill}"><ellipse cx="0" cy="6" rx="7" ry="5.5"/><ellipse cx="-8" cy="-2" rx="2.8" ry="3.6"/>'
            f'<ellipse cx="-3" cy="-7" rx="2.8" ry="3.8"/><ellipse cx="3" cy="-7" rx="2.8" ry="3.8"/><ellipse cx="8" cy="-2" rx="2.8" ry="3.6"/></g></g>')


def _heart(x, y, s=1, cls="mv-rise", fill="#e8506a"):
    return f'<g transform="translate({x} {y}) scale({s})"><path class="{cls}" fill="{fill}" d="M0 6C-9-1-6-9 0-4C6-9 9-1 0 6z"/></g>'


def _dog(x, y, s=1):
    return f"""<g transform="translate({x} {y}) scale({s})"><g class="mv-bob">
<path class="mv-wag" d="M52 70q22-6 26-26" fill="none" stroke="#c98a4b" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="30" cy="78" rx="30" ry="24" fill="#e0a465"/><ellipse cx="30" cy="84" rx="16" ry="14" fill="#f7e3c8"/>
<rect x="10" y="92" width="12" height="16" rx="6" fill="#e0a465"/><rect x="38" y="92" width="12" height="16" rx="6" fill="#e0a465"/>
<circle cx="30" cy="36" r="26" fill="#e0a465"/><ellipse cx="7" cy="30" rx="9" ry="17" fill="#a86a33" transform="rotate(14 7 30)"/><ellipse cx="53" cy="30" rx="9" ry="17" fill="#a86a33" transform="rotate(-14 53 30)"/>
<ellipse cx="30" cy="46" rx="13" ry="10" fill="#f7e3c8"/><ellipse cx="30" cy="41" rx="4.5" ry="3.4" fill="{_D}"/>
<g class="mv-blink"><circle cx="20" cy="31" r="3.4" fill="{_D}"/><circle cx="40" cy="31" r="3.4" fill="{_D}"/></g>
<path d="M24 48q6 5 12 0" fill="none" stroke="{_D}" stroke-width="2" stroke-linecap="round"/><rect class="mv-tongue" x="27" y="50" width="6" height="8" rx="3" fill="#f2798b"/>
<rect x="14" y="58" width="32" height="6" rx="3" fill="{_T}"/><circle cx="30" cy="66" r="4" fill="#ffd24a"/></g></g>"""


def _cat(x, y, s=1):
    return f"""<g transform="translate({x} {y}) scale({s})"><g class="mv-bob2">
<path class="mv-sway" d="M50 96q30 0 26-34" fill="none" stroke="#7b8794" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="28" cy="80" rx="25" ry="24" fill="#9aa5b1"/><ellipse cx="28" cy="88" rx="13" ry="13" fill="#eef1f4"/>
<path d="M6 22l4-22 16 14zM50 22l-4-22-16 14z" fill="#9aa5b1"/><path d="M10 16l2-10 8 7zM46 16l-2-10-8 7z" fill="#f2a7b3"/>
<circle cx="28" cy="36" r="23" fill="#9aa5b1"/>
<g class="mv-blink"><ellipse cx="19" cy="34" rx="3.2" ry="4" fill="#2f6b3c"/><ellipse cx="37" cy="34" rx="3.2" ry="4" fill="#2f6b3c"/></g>
<path d="M25.500 42h5l-2.500 3z" fill="#f2798b"/><path d="M28 45q-4 4-8 1M28 45q4 4 8 1" fill="none" stroke="{_D}" stroke-width="1.600" stroke-linecap="round"/>
<path d="M12 42h-14M12 46l-13 4M44 42h14M44 46l13 4" stroke="{_D}" stroke-width="1.200" stroke-linecap="round"/></g></g>"""


def _clinic(x, y, s=1):
    return f"""<g transform="translate({x} {y}) scale({s})"><rect x="0" y="34" width="120" height="78" rx="6" fill="{_C}" stroke="#cfe6e3" stroke-width="3"/><path d="M-8 38l68-38 68 38z" fill="{_T}"/>
<rect x="48" y="66" width="24" height="46" rx="3" fill="#bfe3df"/><rect x="12" y="52" width="24" height="22" rx="3" fill="#dff3f1"/><rect x="84" y="52" width="24" height="22" rx="3" fill="#dff3f1"/>
<g class="mv-beat"><circle cx="60" cy="24" r="13" fill="{_C}"/><rect x="56" y="15" width="8" height="18" rx="2" fill="#e8506a"/><rect x="51" y="20" width="18" height="8" rx="2" fill="#e8506a"/></g></g>"""


def hero():
    """Home page scene: a dog and a cat outside a clinic. Tail wags, eyes blink, hearts rise, the sun turns."""
    rays = "".join(f'<rect x="-3" y="-44" width="6" height="14" rx="3" fill="#ffd24a" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return f"""<svg class="mv" viewBox="0 0 520 300" role="img" aria-label="A happy dog and a cat sitting outside a vet clinic, with small hearts floating up">
<g transform="translate(446 58)"><g class="mv-spin">{rays}</g><circle r="24" fill="#ffd24a"/></g>
<g class="mv-float"><ellipse cx="120" cy="46" rx="44" ry="15" fill="#fff" opacity=".9"/><ellipse cx="150" cy="36" rx="26" ry="13" fill="#fff" opacity=".9"/></g>
<ellipse cx="260" cy="286" rx="250" ry="22" fill="#cfead9"/>
{_clinic(300, 150, 1.15)}{_dog(70, 150, 1.25)}{_cat(196, 168, 1.1)}
{_heart(150, 150, 1.6, "mv-rise")}{_heart(246, 160, 1.3, "mv-rise2")}{_heart(196, 132, 1.1, "mv-rise3", _O)}
{_paw(360, 284, .8, "#9fd1c2", "mv-st", 0)}</svg>"""


def strip(kind="paws"):
    """A short banner for the top of a page. kind picks the scene."""
    paws = "".join(_paw(40 + i * 62, 62 if i % 2 else 40, .9, _T if i % 3 else _O, "mv-st", round(i * .35, 2)) for i in range(11))
    if kind == "emergency_24h":
        inner = f"""<line x1="0" y1="86" x2="760" y2="86" stroke="#c9d6d4" stroke-width="3" stroke-dasharray="14 12"/>
<g class="mv-drive"><g transform="translate(0 30)"><rect x="0" y="8" width="96" height="44" rx="8" fill="{_C}" stroke="#cfe6e3" stroke-width="3"/><path d="M96 22h26l16 16v14H96z" fill="{_T}"/><rect x="104" y="27" width="16" height="12" rx="2" fill="#dff3f1"/>
<rect x="34" y="16" width="10" height="28" rx="2" fill="#e8506a"/><rect x="25" y="25" width="28" height="10" rx="2" fill="#e8506a"/>
<rect class="mv-flash" x="60" y="0" width="12" height="8" rx="3" fill="#e8506a"/><rect class="mv-flash2" x="74" y="0" width="12" height="8" rx="3" fill="#3b82f6"/>
<circle cx="26" cy="54" r="10" fill="{_D}"/><circle cx="26" cy="54" r="4" fill="#fff"/><circle cx="112" cy="54" r="10" fill="{_D}"/><circle cx="112" cy="54" r="4" fill="#fff"/></g></g>"""
        label = "An animal ambulance with flashing lights driving across the page"
    elif kind == "pet_food":
        inner = (f'{_dog(250, 2, .62)}<g transform="translate(360 44)"><circle class="mv-drop" cx="14" cy="10" r="5" fill="#a86a33"/><circle class="mv-drop2" cx="30" cy="8" r="5" fill="#c98a4b"/><circle class="mv-drop3" cx="46" cy="10" r="5" fill="#a86a33"/>'
                 f'<path d="M-6 16h72l-10 30H4z" fill="{_O}"/><rect x="-10" y="12" width="80" height="8" rx="4" fill="#e0701f"/></g>{_cat(460, 12, .6)}{_heart(340, 40, 1.2, "mv-rise")}')
        label = "A dog and a cat waiting at a bowl as pet food drops in"
    elif kind in ("spay_neuter", "vaccines", "microchip", "low_cost_vet", "free_vet", "mobile_clinic", "dental"):
        inner = f'{_clinic(310, 6, .72)}{_dog(190, 4, .62)}{_cat(440, 14, .6)}{_heart(262, 40, 1.2, "mv-rise")}{_heart(430, 44, 1, "mv-rise2", _O)}' + "".join(_paw(30 + i * 50, 70 if i % 2 else 52, .7, "#9fd1c2", "mv-st", round(i * .35, 2)) for i in range(3)) + "".join(_paw(560 + i * 50, 70 if i % 2 else 52, .7, "#9fd1c2", "mv-st", round(1.05 + i * .35, 2)) for i in range(4))
        label = "A dog and a cat beside a vet clinic with a beating heart sign"
    elif kind in ("bill_help", "euthanasia"):
        inner = f'{_dog(280, 4, .62)}{_cat(380, 14, .6)}<g transform="translate(350 34)"><path class="mv-beat" fill="#e8506a" d="M0 16C-24-2-16-24 0-10C16-24 24-2 0 16z"/></g>{_heart(250, 44, 1, "mv-rise2", _O)}{_heart(470, 44, 1, "mv-rise3")}'
        label = "A dog and a cat sitting together under a beating heart"
    else:
        inner = paws; label = "Paw prints walking across the page"
    return (f'<div class="mvstrip"><svg class="mv" viewBox="0 0 760 100" role="img" aria-label="{label}">{inner}</svg></div>')


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower().replace("&", " and ").replace("'", "").replace("’", ""))).strip("-")


def n_of(n, one, many=None):
    return f"{n} {one if n == 1 else (many or one + 's')}"


def tel(p):
    d = re.sub(r"\D", "", p or "")
    if len(d) == 11 and d[0] == "1": d = d[1:]
    return (f"({d[:3]}) {d[3:6]}-{d[6:]}", "+1" + d) if len(d) == 10 else ((p or "").strip(), "")


def host(u):
    return re.sub(r"^www\.", "", re.sub(r"^https?://", "", u or "").split("/")[0])


def load():
    recs = []
    for f in sorted((ROOT / "data/vet/sweep").glob("*.json")):
        for r in json.loads(f.read_text()).get("records", []):
            if r.get("state") in STATES or r.get("state") == "US":
                recs.append(r)
    seen = Counter()
    for r in recs:
        base = slug(r["name"])[:70].strip("-")
        tail = slug(f'{r.get("city") or ""} {r["state"]}') if r["state"] != "US" else ""
        s = f"{base}-{tail}".strip("-")
        seen[s] += 1
        r["slug"] = s if seen[s] == 1 else f"{s}-{seen[s]}"
        r["kinds"] = [k for k in ORDER if k in r.get("kinds", [])]
    clinics, dup = [], set()
    osm = json.loads((ROOT / "data/vet/clinics/osm_vets.json").read_text())
    for src, rows in [("osm", osm["places"])] + [("own", json.loads(f.read_text())) for f in sorted((ROOT / "data/vet/clinics").glob("??.json"))]:
        for c in rows:
            if c.get("state") not in STATES or not c.get("name") or not c.get("city"): continue
            k = (re.sub(r"[^a-z0-9]", "", c["name"].lower()), c["city"].lower(), c["state"])
            if k in dup: continue
            dup.add(k)
            clinics.append({"name": c["name"].strip(), "city": c["city"].strip(), "state": c["state"], "street": (c.get("street") or "").strip(), "zip": (c.get("zip") or "").strip(),
                            "phone": c.get("phone") or "", "website": c.get("website") or "", "hours": c.get("hours") or "" if src == "osm" else "", "lat": c.get("lat"), "lon": c.get("lon"), "from": src})
    return recs, clinics, osm.get("fetched", "")


# ---------- pieces ----------
def kind_badges(r):
    return " ".join(art.badge("green" if k != "emergency_24h" else "red", CAT[k]["label"]) for k in r["kinds"])


def price_table(r, limit=None):
    ps = r.get("prices") or []
    if not ps: return ""
    rows = "".join(f'<tr><th scope="row">{esc(p["item"])}</th><td>{esc(p["price"])}</td></tr>' for p in (ps[:limit] if limit else ps))
    more = f'<p class="src">{len(ps) - limit} more published prices are on its page.</p>' if limit and len(ps) > limit else ""
    shown = ps[0].get("as_shown", r.get("checked", ""))
    return f'<table><tr><th>Service</th><th>Published price</th></tr>{rows}</table>{more}<p class="src">Prices as published by the organization, read {esc(shown)}. Confirm before you go: prices change.</p>'


def where(r):
    if r["state"] == "US": return "Nationwide"
    return ", ".join(x for x in [r.get("street"), r.get("city"), f'{r["state"]} {r.get("zip") or ""}'.strip()] if x)


CITY_INDEX = []   # [city, ST, path, programs] for every built city page (home-page search, Dec 25 2026)

FX = """<style>.find{background:#f0f8f7;border:1px solid #cfe7e3;border-radius:16px;padding:18px 20px;margin:22px 0}.find h2{margin:0 0 4px;font-size:22px}.find p{margin:0 0 10px;color:#3a4149;font-size:15px}
.find form{display:flex;gap:8px;flex-wrap:wrap;position:relative}.find input{flex:1 1 260px;font:inherit;padding:11px 14px;border:2px solid #0b7a75;border-radius:999px;outline:none}.find button{font:inherit;font-weight:700;background:#0b7a75;color:#fff;border:0;border-radius:999px;padding:11px 20px;cursor:pointer}
.find ul.sug{position:absolute;top:52px;left:0;right:0;max-width:560px;background:#fff;border:1px solid #d6dde3;border-radius:12px;list-style:none;margin:0;padding:6px 0;box-shadow:0 8px 24px rgba(0,0,0,.08);z-index:5}.find ul.sug:empty{display:none}.find ul.sug a{display:block;padding:8px 14px;text-decoration:none;color:#1b1f23}.find ul.sug a:hover,.find ul.sug a.on{background:#e8f4f2}.find ul.sug span{color:#5b6570;font-size:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px}.chips button{font:inherit;font-size:14px;font-weight:600;border:1.5px solid #0b7a75;background:#fff;color:#0b7a75;border-radius:999px;padding:6px 13px;cursor:pointer;transition:background .15s,color .15s}.chips button[aria-pressed=true]{background:#0b7a75;color:#fff}.prog[hidden]{display:none}
@media (prefers-reduced-motion:no-preference){.prog{transition:opacity .2s}}</style>"""

def city_search(site):
    import json as _j
    (site.dist / "assets").mkdir(parents=True, exist_ok=True)
    (site.dist / "assets" / "cities.json").write_text(_j.dumps(sorted(CITY_INDEX), separators=(",", ":")))
    return FX + """<div class="find"><h2>Find low-cost vet care in your city</h2><p>Type your city. We will take you to its page of low-cost clinics, spay and neuter, vaccines and emergency vets.</p>
<form id="cf" role="search" onsubmit="return false"><input id="cq" type="search" placeholder="City, for example Phoenix" autocomplete="off" aria-label="Your city"><button id="cb" type="submit">Find care</button><ul class="sug" id="cs" role="listbox"></ul></form><p id="cm" class="src" style="margin-top:8px"></p></div>
<script>(function(){var D=null,q=document.getElementById('cq'),s=document.getElementById('cs'),m=document.getElementById('cm'),f=document.getElementById('cf'),hit=[];
function load(cb){if(D)return cb();fetch('/assets/cities.json').then(function(r){return r.json()}).then(function(j){D=j;cb()}).catch(function(){m.textContent='Search is not available right now. Pick your state below.'})}
function e(t){return t.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function find(v){v=v.toLowerCase().replace(/,.*$/,'').trim();if(v.length<2)return[];var a=[],b=[];D.forEach(function(c){var n=c[0].toLowerCase();if(n.indexOf(v)===0)a.push(c);else if(n.indexOf(v)>0)b.push(c)});return a.concat(b).slice(0,8)}
function show(){load(function(){hit=find(q.value);s.innerHTML=hit.map(function(c){return '<li><a href="'+c[2]+'">'+e(c[0])+', '+c[1]+' <span>'+c[3]+' program'+(c[3]==1?'':'s')+'</span></a></li>'}).join('');m.textContent=''})}
q.addEventListener('input',show);q.addEventListener('focus',function(){load(function(){})});
f.addEventListener('submit',function(){load(function(){hit=find(q.value);if(hit.length)location.href=hit[0][2];else m.textContent='No city page yet for that name. Pick your state below to see programs that serve the whole state.'})})})();</script>"""

def chips(rs):
    from collections import Counter
    c = Counter(k for r in rs for k in r["kinds"])
    if len(rs) < 3 or len(c) < 2:
        return ""
    btn = "".join(f'<button type="button" data-k="{k}" aria-pressed="false">{esc(CAT[k]["label"])} ({c[k]:,})</button>' for k in ORDER if c[k])
    return FX + f"""<div class="chips" role="group" aria-label="Show only"><button type="button" data-k="" aria-pressed="true">All ({len(rs):,})</button>{btn}</div>
<script>(function(){{var g=document.currentScript.previousElementSibling;g.addEventListener('click',function(ev){{var b=ev.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});var k=b.dataset.k;document.querySelectorAll('.prog').forEach(function(p){{p.hidden=!!k&&(' '+p.dataset.k+' ').indexOf(' '+k+' ')<0}})}})}})();</script>"""

def card(r, prices=4):
    """One program on a state or city page: enough facts to act on, with a link to its full page."""
    t, t2 = tel(r.get("phone"))
    bits = [f'<h3 id="{r["slug"]}"><a href="/clinic/{r["slug"]}/">{esc(r["name"])}</a></h3>', f'<p>{kind_badges(r)}</p>', f'<p>{esc(r["about"])}</p>', "<ul>"]
    bits.append(f'<li><b>Where:</b> {esc(where(r))}' + (f' <span class="src">(serves: {esc(r["service_area"])})</span>' if r.get("service_area") else "") + "</li>")
    if r.get("eligibility"): bits.append(f'<li><b>Who qualifies:</b> {esc(r["eligibility"])}</li>')
    if r.get("booking"): bits.append(f'<li><b>How to get care:</b> {esc(r["booking"])}</li>')
    if r.get("hours"): bits.append(f'<li><b>Hours:</b> {esc(r["hours"])}</li>')
    if t: bits.append(f'<li><b>Phone:</b> ' + (f'<a href="tel:{t2}">{esc(t)}</a>' if t2 else esc(t)) + "</li>")
    bits.append(f'<li><b>Website:</b> <a href="{esc(r["website"])}" rel="noopener nofollow">{esc(host(r["website"]))}</a></li></ul>')
    bits.append(price_table(r, prices))
    return "\n".join(bits)


def faq(qas):
    html = "<h2>Questions people ask</h2>" + "".join(f"<h3>{esc(q)}</h3><p>{a}</p>" for q, a in qas)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in qas]}
    return html, ld


PRICE_ITEMS = [  # label, must match, must not match
    ("cat neuter (male cat)", r"^(male )?(cat|feline) neuter( \(male\))?$|^neuter,? (male )?cat$", None),
    ("cat spay (female cat)", r"^(female )?(cat|feline) spay( \(female\))?$|^spay,? (female )?cat$", None),
    ("rabies vaccine", r"^(dog |cat |dog and cat |canine |feline )?rabies (vaccine|vaccination|shot)( \(1[- ]year\))?$", None),
    ("microchip", r"^microchip(ping)?( with (lifetime )?registration)?$", None),
]


def price_facts(recs):
    """Exact summary of published prices for the few services that clinics name the same way."""
    out = []
    for label, rx, _ in PRICE_ITEMS:
        vals = []
        for r in recs:
            for p in r.get("prices") or []:
                m = re.fullmatch(r"\$(\d+(?:\.\d{1,2})?)", p["price"].strip())
                if m and re.search(rx, p["item"].strip().lower()):
                    vals.append((float(m.group(1)), r)); break
        if len(vals) >= 5:
            v = sorted(x for x, _ in vals)
            f = lambda x: f"${x:,.2f}".replace(".00", "")
            out.append((label, len(v), f(v[0]), f(statistics.median(v)), f(v[-1])))
    return out


def price_block(recs, where_txt):
    pf = price_facts(recs)
    if not pf: return "", 0
    rows = "".join(f'<tr><th scope="row">{esc(l)}</th><td>{n}</td><td>{lo}</td><td>{md}</td><td>{hi}</td></tr>' for l, n, lo, md, hi in pf)
    return (f'<h2>What low-cost clinics {where_txt} charge</h2><p>These figures come only from prices the clinics publish themselves, and only where a clinic lists one flat price for the service. '
            f'Clinics that price by weight or age are left out, so the table is a guide, not a quote.</p>'
            f'<table><tr><th>Service</th><th>Clinics with a published price</th><th>Lowest</th><th>Median</th><th>Highest</th></tr>{rows}</table>'
            f'<p class="src">Worked out from the price lists on each clinic\'s own page on this site. Each clinic\'s page shows its exact prices and the month they were read.</p>'), len(pf)


def build(site):
    CITY_INDEX.clear()
    recs, clinics, osm_date = load()
    U = site.url
    st_recs = defaultdict(list); city_recs = defaultdict(list)
    for r in recs:
        st_recs[r["state"]].append(r)
        if r["state"] != "US" and r.get("city"): city_recs[(r["state"], r["city"].strip().lower())].append(r)
    city_cl = defaultdict(list)
    for c in clinics: city_cl[(c["state"], c["city"].lower())].append(c)
    national = sorted(st_recs.get("US", []), key=lambda r: r["name"])
    sslug = {s: slug(n) for s, n in STATES.items()}
    def statewide(st):  # programs whose help reaches the whole state
        return [r for r in st_recs[st] if re.search(r"statewide|all (of )?" + STATES[st].lower() + r"|any county|residents of " + STATES[st].lower(), (r.get("service_area") or "").lower())]

    # which city pages exist: real low-cost help in the city (2+ programs, or 1 program and 3+ clinics to list)
    cities = {}
    for (st, ck), rs in city_recs.items():
        cl = city_cl.get((st, ck), [])
        if len(rs) >= 2 or (len(rs) == 1 and len(cl) >= 3):
            name = rs[0]["city"].strip()
            pts = [(c["lat"], c["lon"]) for c in cl if c.get("lat") and c.get("lon")]
            cities[(st, ck)] = {"name": name, "slug": slug(name), "recs": rs, "clinics": sorted(cl, key=lambda c: c["name"]),
                                "ll": (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None}
    def city_url(st, ck): return f"/{sslug[st]}/{cities[(st, ck)]['slug']}/"
    def rec_city_link(r):
        k = (r["state"], (r.get("city") or "").strip().lower())
        return f'<a href="{city_url(*k)}">{esc(r["city"])}</a>' if k in cities else esc(r.get("city") or "")
    def dist(a, b):
        return math.hypot((a[0] - b[0]) * 69.0, (a[1] - b[1]) * 69.0 * math.cos(math.radians(a[0])))

    counts = Counter(k for r in recs for k in r["kinds"])
    n_states = len([s for s in st_recs if s != "US" and st_recs[s]])
    built_cat_state = set()
    for st in STATES:
        for k in ORDER:
            if sum(1 for r in st_recs[st] if k in r["kinds"]) >= 3: built_cat_state.add((k, st))

    # ---------- one page per program ----------
    for r in recs:
        st = r["state"]; t, t2 = tel(r.get("phone"))
        loc = "nationwide" if st == "US" else f'{r.get("city") + ", " if r.get("city") else ""}{STATES[st]}'
        facts = [("What it is", ", ".join(CAT[k]["label"].lower() for k in r["kinds"])), ("Run by", r.get("run_by")), ("Location", where(r)), ("Area served", r.get("service_area")),
                 ("Animals", r.get("species")), ("Who qualifies", r.get("eligibility")), ("How to get care", r.get("booking")), ("Hours", r.get("hours")),
                 ("Open 24 hours", "Yes, every day, according to its own website" if r.get("open_24h_confirmed") else ""), ("Payment help", r.get("payment")), ("Phone", t)]
        # a fact must be text; if a list ever slips through the sweep's checks, show it as text instead of stopping the build
        facts = [(a, ", ".join(str(x) for x in b) if isinstance(b, (list, tuple)) else str(b)) for a, b in facts if b]
        rows = "".join(f'<tr><th scope="row">{esc(a)}</th><td>' + (f'<a href="tel:{t2}">{esc(b)}</a>' if a == "Phone" and t2 else esc(b)) + "</td></tr>" for a, b in facts)
        svc = "".join(f"<li>{esc(s)}</li>" for s in r.get("services") or [])
        same = [x for x in (city_recs.get((st, (r.get("city") or "").strip().lower()), []) if st != "US" else national) if x is not r][:8]
        if st != "US" and len(same) < 4:
            same += [x for x in st_recs[st] if x is not r and x not in same and set(x["kinds"]) & set(r["kinds"])][:8 - len(same)]
        near = "".join(f'<li><a href="/clinic/{x["slug"]}/">{esc(x["name"])}</a>' + (f', {esc(x["city"])}' if x.get("city") else "") + f' <span class="src">({esc(", ".join(CAT[k]["label"].lower() for k in x["kinds"][:3]))})</span></li>' for x in same)
        srcs = "".join(f'<li><a href="{esc(u)}" rel="noopener nofollow">{esc(u)}</a></li>' for u in ([r["src"]] if isinstance(r.get("src"), str) else r.get("src") or []))
        crumbs = [("/help-with-vet-bills/", "Help with vet bills")] if st == "US" else [(f"/{sslug[st]}/", STATES[st])]
        k0 = (st, (r.get("city") or "").strip().lower())
        if k0 in cities: crumbs.append((city_url(*k0), cities[k0]["name"]))
        body = f"""{MOTION}{strip(r['kinds'][0] if r['kinds'][0] in ('emergency_24h', 'pet_food', 'bill_help') else 'paws')}<h1>{esc(r['name'])}</h1>
<p class="lede">{esc(CAT[r['kinds'][0]]['label'])} in {esc(loc)}. {kind_badges(r)}</p>
<p>{esc(r['about'])}</p>
<h2>The facts at a glance</h2>
<table>{rows}<tr><th scope="row">Website</th><td><a href="{esc(r['website'])}" rel="noopener nofollow">{esc(host(r['website']))}</a></td></tr></table>
{f'<h2>Services it lists</h2><ul>{svc}</ul>' if svc else ''}
{('<h2>Published prices</h2>' + price_table(r)) if r.get('prices') else '<h2>Prices</h2><p>This organization does not publish a price list on the pages we read. Ask for the cost, and what is included, when you call or book.</p>'}
<h2>How {esc(CAT[r['kinds'][0]]['label'].lower())} usually {'work' if CAT[r['kinds'][0]]['label'].endswith('s') else 'works'}</h2>
<p>{INTRO[r['kinds'][0]]}</p>
<p>See more: <a href="/{CAT[r['kinds'][0]]['slug']}/">{esc(CAT[r['kinds'][0]]['label'])} in every state</a>{f' · <a href="/{sslug[st]}/">all low-cost vet care in {esc(STATES[st])}</a>' if st != 'US' else ''}.</p>
<h2>Before you go</h2>
<ul><li>Call or check its website first. Hours, prices and clinic dates change, and many low-cost clinics book up weeks ahead.</li>
<li>Ask what to bring. Programs with income limits usually want proof, such as a benefits card or a pay stub, and proof of where you live.</li>
<li>If your pet is in trouble right now, do not wait for a low-cost appointment. See <a href="/emergency-vets/">24-hour emergency vets</a>.</li></ul>
{f'<h2>Other low-cost help {"nationwide" if st == "US" else "nearby"}</h2><ul>{near}</ul>' if near else ''}
<h2>Where these facts come from</h2>
<p>Everything on this page was read on the organization's own website in {esc(r.get('checked', ''))} and written up in our own words. Pages used:</p><ul>{srcs}</ul>
<p class="src">Spot something out of date? Email <a href="mailto:{site.c['contact']}">{site.c['contact']}</a> and we will fix it. {esc(site.c['brand'])} is a free directory and is not connected to this organization.</p>"""
        ld = {"@context": "https://schema.org", "@type": "VeterinaryCare" if "bill_help" not in r["kinds"] and "pet_food" not in r["kinds"] else "Organization", "name": r["name"], "url": U + f"/clinic/{r['slug']}/", "sameAs": r["website"], "description": r["about"]}
        if st != "US" and r.get("city"):
            ld["address"] = {"@type": "PostalAddress", "addressLocality": r["city"], "addressRegion": st, "addressCountry": "US", **({"streetAddress": r["street"]} if r.get("street") else {}), **({"postalCode": r["zip"]} if r.get("zip") else {})}
        if t2: ld["telephone"] = t2
        if r.get("service_area"): ld["areaServed"] = r["service_area"]
        if site.gate(f"/clinic/{r['slug']}/", body, facts):
            title = r["name"] if st == "US" else f'{r["name"]}, {r.get("city") or STATES[st]}'
            site.page(f"/clinic/{r['slug']}/", title, f'{r["name"]} in {loc}: {", ".join(CAT[k]["label"].lower() for k in r["kinds"][:4])}. Who qualifies, published prices, hours and how to book.', body, crumbs, [ld])
            r["page"] = True
    live = [r for r in recs if r.get("page")]

    # ---------- city pages ----------
    for (st, ck), c in sorted(cities.items()):
        rs = sorted([r for r in c["recs"] if r.get("page")], key=lambda r: (ORDER.index(r["kinds"][0]), r["name"]))
        if not rs: continue
        name, sn = c["name"], STATES[st]
        sw = [r for r in statewide(st) if r not in rs and r.get("page")]
        kinds = Counter(k for r in rs for k in r["kinds"])
        have = [CAT[k]["label"].lower() for k in ORDER if kinds[k]]
        near = []
        if c["ll"]:
            near = sorted(((dist(c["ll"], o["ll"]), k2) for k2, o in cities.items() if k2 != (st, ck) and o["ll"] and k2[0] == st), key=lambda x: x[0])[:8]
        near_html = "".join(f'<li><a href="{city_url(*k2)}">{esc(cities[k2]["name"])}</a> <span class="src">(about {d:.0f} miles)</span></li>' for d, k2 in near if d < 120)
        cl = c["clinics"]
        cl_rows = ""
        for x in cl[:60]:
            t, t2 = tel(x["phone"])
            cl_rows += (f'<tr><th scope="row">{esc(x["name"])}</th><td>{esc(", ".join(p for p in [x["street"], x["zip"]] if p))}</td><td>' + (f'<a href="tel:{t2}">{esc(t)}</a>' if t2 else esc(t)) + "</td><td>"
                        + (f'<a href="{esc(x["website"])}" rel="noopener nofollow">{esc(host(x["website"]))}</a>' if x["website"].startswith("http") else "") + "</td></tr>")
        osm_used = any(x["from"] == "osm" for x in cl[:60])
        em = [r for r in rs if "emergency_24h" in r["kinds"]]
        qas = [(f"Where can I find a low-cost vet in {name}?", f"We list {n_of(len(rs), 'low-cost or free program')} in {name}, {sn}: " + "; ".join(f'<a href="/clinic/{r["slug"]}/">{esc(r["name"])}</a>' for r in rs[:6]) + ". Each one's page shows who qualifies, what it charges where it publishes prices, and how to book."),
               (f"Is there free or low-cost spay and neuter in {name}?", (f"Yes. {n_of(kinds['spay_neuter'], 'program')} in {name} " + ("offers" if kinds['spay_neuter'] == 1 else "offer") + " low-cost or free spay and neuter: " + ", ".join(esc(r["name"]) for r in rs if "spay_neuter" in r["kinds"]) + ".") if kinds["spay_neuter"] else f"We have not confirmed a low-cost spay and neuter program based in {name} yet. " + (f"{sn} programs that serve the whole state are listed on this page." if sw else f'See <a href="/spay-neuter/">all low-cost spay and neuter programs</a>.')),
               (f"Is there a 24-hour emergency vet in {name}?", ("Yes: " + ", ".join(f'<a href="/clinic/{r["slug"]}/">{esc(r["name"])}</a>' for r in em) + ". Its own website says it is open 24 hours, every day. Call ahead if you can so the team is ready.") if em else f'We have not confirmed a hospital in {name} whose own website says it is open 24 hours every day. See <a href="/emergency-vets/{sslug[st]}/">24-hour emergency vets in {sn}</a> if that page is listed, or call your regular vet\'s number: most play a message naming the nearest emergency hospital.' if ("emergency_24h", st) in built_cat_state else f'We have not confirmed a hospital in {name} whose own website says it is open 24 hours every day. Call your regular vet\'s number: most play a message naming the nearest emergency hospital.'),
               ("What if I can't afford the vet at all?", 'Start with the free and income-based programs on this page, then look at <a href="/help-with-vet-bills/">national programs that help pay vet bills</a>. Ask the clinic about a payment plan before treatment starts. Many will work something out if you ask first.')]
        fq, fld = faq(qas)
        body = f"""{MOTION}{strip(max(kinds, key=kinds.get))}<h1>Low-cost vet care in {esc(name)}, {esc(sn)}</h1>
<p class="lede">{n_of(len(rs), 'low-cost or free program')} in {esc(name)}, checked on each organization's own website: {esc(', '.join(have))}.</p>
{art.tiles([("paw", len(rs), "low-cost programs in " + name)] + [("heart", f"{kinds[k]:,}", CAT[k]["label"].lower()) for k in ORDER if kinds[k]][:3])}
{chips(rs)}
<p>Vet bills are hard to plan for, and the cheapest good option is rarely the first search result. This page lists the clinics and programs in {esc(name)} that say on their own websites that they are low-cost, free or income-based, with who qualifies and what they charge where they publish it. {f"Below them {'is' if len(sw) == 1 else 'are'} {n_of(len(sw), 'program')} that {'serves' if len(sw) == 1 else 'serve'} all of {esc(sn)}, and " if sw else "Below them is "}a plain list of {n_of(len(cl), 'veterinary clinic')} in {esc(name)} for regular care.</p>
<h2>Low-cost and free programs in {esc(name)}</h2>
{''.join(f'<div class="prog" data-k="{" ".join(r["kinds"])}">{card(r)}</div>' for r in rs)}
{f'<h2>{esc(sn)} programs that also serve {esc(name)}</h2>' + ''.join(card(r, 0) for r in sw[:8]) if sw else ''}
{f'<h2>All veterinary clinics in {esc(name)}</h2><p>These are general clinics, listed A to Z. We have not confirmed any of them as low-cost. Many will quote an exam fee by phone, and it costs nothing to call two or three and compare.</p><table><tr><th>Clinic</th><th>Address</th><th>Phone</th><th>Website</th></tr>{cl_rows}</table>' + (f'<p class="src">{len(cl) - 60} more clinics are not shown.</p>' if len(cl) > 60 else '') + (f'<p class="src">Clinic list includes data from © <a href="https://www.openstreetmap.org/copyright" rel="noopener nofollow">OpenStreetMap contributors</a> (ODbL), read {esc(osm_date)}, and clinics confirmed on their own websites.</p>' if osm_used else '<p class="src">Clinics confirmed on their own websites.</p>') if cl_rows else ''}
{fq}
{f'<h2>Low-cost vet care near {esc(name)}</h2><ul>{near_html}</ul>' if near_html else ''}
<p><a href="/{sslug[st]}/">All low-cost vet care in {esc(sn)}</a></p>"""
        ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Low-cost vet care in {name}, {st}", "numberOfItems": len(rs), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r["name"], "url": U + f"/clinic/{r['slug']}/"} for i, r in enumerate(rs)]}
        path = city_url(st, ck)
        if site.gate(path, body, [1] * (len(rs) * 3 + len(cl))):
            CITY_INDEX.append([name, st, path, len(rs)])
            site.page(path, f"Low-Cost Vet Care in {name}, {st}", f"{n_of(len(rs), 'low-cost or free vet program')} in {name}, {sn}: {', '.join(have[:4])}. Who qualifies, published prices, hours and phone numbers.", body, [(f"/{sslug[st]}/", sn)], [ld, fld])
            c["page"] = True
    live_city = {k for k, c in cities.items() if c.get("page")}

    # ---------- state pages ----------
    for st, sn in STATES.items():
        rs = sorted([r for r in st_recs[st] if r.get("page")], key=lambda r: ((r.get("city") or "~"), r["name"]))
        if not rs: continue
        kinds = Counter(k for r in rs for k in r["kinds"])
        cl_n = sum(1 for c in clinics if c["state"] == st)
        cs = sorted([k for k in live_city if k[0] == st], key=lambda k: cities[k]["name"])
        city_links = "".join(f'<li><a href="{city_url(*k)}">{esc(cities[k]["name"])}</a> <span class="src">({n_of(len([r for r in cities[k]["recs"] if r.get("page")]), "program")})</span></li>' for k in cs)
        cat_links = "".join(f'<li><a href="/{CAT[k]["slug"]}/{sslug[st]}/">{esc(CAT[k]["label"])} in {esc(sn)}</a> <span class="src">({kinds[k]})</span></li>' for k in ORDER if (k, st) in built_cat_state)
        sw = statewide(st)
        cc = Counter(c["city"] for c in clinics if c["state"] == st)
        top_cl = "".join("<li>" + (f'<a href="{city_url(st, n.lower())}">{esc(n)}</a>' if (st, n.lower()) in live_city else esc(n)) + f' <span class="src">({n_of(v, "clinic")})</span></li>' for n, v in cc.most_common(24))
        pb, _ = price_block(rs, f"in {sn}")
        by_kind = ""
        for k in ORDER:
            ks = [r for r in rs if k in r["kinds"]]
            if ks:
                by_kind += f'<h3>{esc(CAT[k]["label"])} ({len(ks)})</h3><ul>' + "".join(f'<li><a href="/clinic/{r["slug"]}/">{esc(r["name"])}</a>' + (f", {rec_city_link(r)}" if r.get("city") else "") + "</li>" for r in ks) + "</ul>"
        qas = [(f"How do I find a low-cost vet in {sn}?", f"We list {n_of(len(rs), 'low-cost, free or emergency program')} in {sn}, each read from the organization's own website. Pick your city on this page, or look through the list by type of help. Every listing shows who qualifies and how to book."),
               (f"Does {sn} have a state spay and neuter program?", ("These programs reach all of " + sn + ": " + "; ".join(f'<a href="/clinic/{r["slug"]}/">{esc(r["name"])}</a>' for r in sw[:5]) + ".") if sw else f"We have not found a program that covers all of {sn}. County animal services departments and local humane societies are the usual source of vouchers, and the ones we have confirmed are listed on this page."),
               ("Do I have to prove my income?", "Often, yes. Programs with income limits usually ask for a benefits card, a tax return or a pay stub, and some ask for proof of address. Each listing here repeats what the organization says about who qualifies, so you can check before you go.")]
        fq, fld = faq(qas)
        body = f"""{MOTION}{strip("low_cost_vet")}<h1>Low-cost vet care in {esc(sn)}</h1>
<p class="lede">{n_of(len(rs), 'low-cost, free and emergency program')} in {esc(sn)}, each one checked on the organization's own website{f', across {n_of(len(cs), "city", "cities")}' if cs else ''}.</p>
{art.tiles([("paw", len(rs), "programs listed")] + [("heart", kinds[k], CAT[k]["label"].lower()) for k in ORDER if kinds[k]][:3])}
<p>This is the {esc(sn)} page of a free directory of low-cost veterinary care. It covers reduced-fee clinics, spay and neuter programs, vaccine clinics, pet food banks, help paying a vet bill and hospitals open around the clock. Nothing here is an ad and no organization pays to be listed. We also hold a general list of {cl_n:,} veterinary clinics in {esc(sn)}, shown on the city pages.</p>
{f'<h2>Programs that serve all of {esc(sn)}</h2>' + ''.join(card(r, 3) for r in sw[:6]) if sw else ''}
{f'<h2>Low-cost vet care by city</h2><ul class="cards">{city_links}</ul>' if city_links else ''}
{f'<h2>By type of help</h2><ul>{cat_links}</ul>' if cat_links else ''}
{pb}
<h2>Every {esc(sn)} program we list</h2>
<p>Listed by type of help. A program that does several things appears under each one. Follow a name for its full page: who qualifies, published prices, hours, how to book and the pages on its website the facts came from.</p>
{by_kind}
{fq}
<h2>Veterinary clinics in {esc(sn)}, by city</h2>
<p>For regular care, these are the {esc(sn)} cities with the most clinics in our general directory. We have not confirmed these clinics as low-cost. Where a city has its own page here, the page lists every clinic with its address and phone number.</p>
<ul class="cards">{top_cl}</ul>
<p>Help that works in every state: <a href="/help-with-vet-bills/">national programs that help with vet bills</a>.</p>"""
        ok = site.gate(f"/{sslug[st]}/", body, [1] * (len(rs) * 4))
        # a state with too little yet still gets its page (other pages link to it) but stays out of search until it has more
        site.page(f"/{sslug[st]}/", f"Low-Cost Vet Care in {sn}", f"{n_of(len(rs), 'low-cost, free and emergency vet program')} in {sn}: clinics, spay and neuter, vaccines, pet food banks and help with vet bills, by city.", body, [], [fld], index=ok)
        st_recs[st + "_page"] = True

    # ---------- type-of-help pages (national hub + one per state with 3 or more) ----------
    for k in ORDER:
        C = CAT[k]; ks = [r for r in live if k in r["kinds"]]
        if not ks: continue
        per = Counter(r["state"] for r in ks)
        st_links = "".join((f'<li><a href="/{C["slug"]}/{sslug[s]}/">{esc(STATES[s])}</a>' if (k, s) in built_cat_state else f'<li><a href="/{sslug[s]}/">{esc(STATES[s])}</a>') + f' <span class="src">({per[s]})</span></li>' for s in STATES if per[s])
        nat = [r for r in ks if r["state"] == "US"]
        pb, _ = price_block(ks, "across the country") if k in ("spay_neuter", "vaccines", "microchip", "low_cost_vet") else ("", 0)
        top = Counter((r["state"], r["city"].strip().lower()) for r in ks if r["state"] != "US" and r.get("city"))
        top_links = "".join(f'<li><a href="{city_url(*c)}">{esc(cities[c]["name"])}, {c[0]}</a></li>' for c, _ in top.most_common(60) if c in live_city)[:6000]
        qas = [(f"How do I find {C['plural']} near me?", f"Pick your state on this page. We list {len(ks)} {C['plural']} in {n_of(len([s for s in per if s != 'US']), 'state')}, and each listing shows the area it serves, who qualifies and how to book."),
               ("Who qualifies?", "It depends on the program. Some serve anyone. Others set an income limit, serve only residents of one city or county, or are meant for seniors, veterans or people on public assistance. Every listing on this site repeats what the organization itself says about who qualifies."),
               ("Are the prices on this site exact?", "Yes, where a price is shown it is the figure the organization published, copied exactly, with the month we read it. We never estimate. Prices change, so confirm when you book.")]
        fq, fld = faq(qas)
        body = f"""{MOTION}{strip(k)}<h1>{esc(C['title'])} near you</h1>
<p class="lede">{len(ks)} {esc(C['plural'])} in {n_of(len([s for s in per if s != 'US']), 'state')}, each checked on the organization's own website. Looking for {esc(C['want'])}? Start with your state.</p>
<p>{INTRO[k]}</p>
<h2>{esc(C['label'])} by state</h2><ul class="cards">{st_links}</ul>
{f'<h2>Programs that work nationwide</h2>' + ''.join(card(r, 0) for r in nat) if nat else ''}
{pb}
<h2>How to use these listings</h2>
<p>Each listing has its own page with the facts that matter before you call: the area it serves, who qualifies, what it charges where it publishes prices, its hours and how to book. Read the eligibility line first, because many programs serve only one city or county or set an income limit. Then call or use the organization's website to confirm the details, since dates and prices change during the year. If the nearest program is full, look at the next city on your state's page. Staff at one program can usually tell you who else to try.</p>
{f'<h2>Cities with {esc(C["plural"])}</h2><ul class="cards">{top_links}</ul>' if top_links else ''}
{fq}"""
        site.page(f"/{C['slug']}/", f"{C['title']} Near Me", f"{len(ks)} {C['plural']} across the US, by state and city: who qualifies, published prices and how to book. Free directory, no ads from clinics.", body, [], [fld], index=site.gate(f"/{C['slug']}/", body, [1] * len(ks)))
        for st, sn in STATES.items():
            if (k, st) not in built_cat_state: continue
            ss = sorted([r for r in ks if r["state"] == st], key=lambda r: ((r.get("city") or "~"), r["name"]))
            if len(ss) < 3: continue
            pbs, _ = price_block(ss, f"in {sn}")
            others = "".join(f'<li><a href="/{CAT[o]["slug"]}/{sslug[st]}/">{esc(CAT[o]["label"])} in {esc(sn)}</a></li>' for o in ORDER if o != k and (o, st) in built_cat_state)
            body = f"""{MOTION}{strip(k)}<h1>{esc(C['title'])} in {esc(sn)}</h1>
<p class="lede">{n_of(len(ss), 'program')} in {esc(sn)} for people looking for {esc(C['want'])}, each checked on the organization's own website.</p>
<p>{INTRO[k]}</p>
{pbs}
<h2>{esc(C['label'])} in {esc(sn)}, by city</h2>
{''.join(card(r) for r in ss)}
{f'<h2>More low-cost help in {esc(sn)}</h2><ul>{others}</ul>' if others else ''}
<p><a href="/{sslug[st]}/">All low-cost vet care in {esc(sn)}</a> · <a href="/{C['slug']}/">{esc(C['label'])} in every state</a></p>"""
            ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{C['title']} in {sn}", "numberOfItems": len(ss), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r["name"], "url": U + f"/clinic/{r['slug']}/"} for i, r in enumerate(ss)]}
            if site.gate(f"/{C['slug']}/{sslug[st]}/", body, [1] * len(ss) * 3):
                site.page(f"/{C['slug']}/{sslug[st]}/", f"{C['title']} in {sn}", f"{n_of(len(ss), 'program')} in {sn}: {C['plural']}, with who qualifies, published prices, hours and how to book.", body, [(f"/{sslug[st]}/", sn), (f"/{C['slug']}/", C["label"])], [ld])

    # ---------- home ----------
    st_cards = "".join(f'<li><a href="/{sslug[s]}/">{esc(n)}</a> <span class="src">({len([r for r in st_recs[s] if r.get("page")])})</span></li>' for s, n in STATES.items() if st_recs.get(s + "_page"))
    cat_cards = "".join(f'<li><a href="/{CAT[k]["slug"]}/">{esc(CAT[k]["label"])}</a><br><span class="src">{counts[k]:,} listed. For {esc(CAT[k]["want"])}.</span></li>' for k in ORDER if counts[k])
    pb, _ = price_block(live, "across the country")
    qas = [("How do I find a low-cost vet near me?", "Choose your state, then your city. Each city page lists the clinics and programs that say on their own websites that they are low-cost, free or income-based, with who qualifies, what they charge and how to book."),
           ("Is this site free?", "Yes. It is free to use, there is no sign-up, and no clinic or program pays to be listed or ranked."),
           ("Where does the information come from?", "From each organization's own website and from government pages, read one at a time and written up in our own words. Each listing shows the pages it came from and the month we read them."),
           ("My pet needs help right now and I have no money. What do I do?", 'Go to an emergency hospital and say so at the front desk. Ask for an estimate and a payment plan before treatment starts, and look at <a href="/help-with-vet-bills/">programs that help with vet bills</a>. Many hospitals will stabilize a pet and work out payment afterward if you ask.')]
    fq, fld = faq(qas)
    body = f"""{MOTION}<div class="hero"><div><h1>Find low-cost vet care near you</h1>
<p class="lede">{len(live):,} low-cost clinics, spay and neuter programs, vaccine clinics, pet food banks and 24-hour emergency hospitals in {n_states} states, each one checked on its own website.</p></div>{hero()}</div>
{art.tiles([("paw", f"{len(live):,}", "low-cost programs listed"), ("heart", f"{counts['spay_neuter']:,}", "spay and neuter programs"), ("shield", f"{counts['vaccines']:,}", "vaccine clinics"), ("map", f"{len(clinics):,}", "veterinary clinics in the directory")])}
{city_search(site)}
<h2>What do you need?</h2><ul class="cards">{cat_cards}</ul>
<h2 id="states">Low-cost vet care by state</h2><ul class="cards">{st_cards}</ul>
{pb}
<h2>How this directory works</h2>
<p>{esc(site.c['brand'])} lists only organizations that say on their own websites that they offer low-cost, reduced-fee, income-based or free care, plus hospitals whose own websites say they are open 24 hours every day. We read each site one page at a time and record what it says: who qualifies, what it charges, when it is open and how to book. We never guess, and we never round a price.</p>
<p>Behind the low-cost listings is a general directory of {len(clinics):,} veterinary clinics, shown on city pages so you can call around for regular care. We do not rate clinics, and we are not a clinic ourselves.</p>
{fq}
<p><a href="/guides/">Guides to paying less at the vet</a></p>"""
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": site.c["brand"], "url": U + "/", "description": "A free directory of low-cost, free and emergency veterinary care in the United States.",
          "publisher": {"@type": "Organization", "name": "AltMountain LLC", "url": U + "/about/", "email": site.c["contact"], "address": {"@type": "PostalAddress", "postOfficeBoxNumber": "2341", "addressLocality": "Vail", "addressRegion": "CO", "postalCode": "81658", "addressCountry": "US"}}}
    site.page("/", site.c["home_title"], f"Free directory of {len(live):,} low-cost vet clinics, spay and neuter programs, vaccine clinics, pet food banks and 24-hour emergency vets, by state and city.", body, [], [ld, fld])

    # ---------- guides ----------
    G = [("how-to-find-low-cost-vet-care", "How to Find Low-Cost Vet Care", "Where low-cost veterinary care actually comes from, who runs it, and how to get an appointment.",
          f"""<p class="lede">Low-cost vet care is real, but it is scattered. Here is where it comes from and how to get in.</p>
<h2>Who offers it</h2>
<p>Almost all low-cost care comes from five kinds of organization: humane societies and SPCAs, city and county animal services departments, nonprofit clinics set up for the purpose, veterinary schools, and mobile clinics that travel a set route. We list {len(live):,} of them across {n_states} states. Private practices rarely discount, though some offer payment plans.</p>
<h2>What it covers</h2>
<p>The most common low-cost services are spay and neuter surgery ({counts['spay_neuter']} programs on this site), vaccines ({counts['vaccines']}), microchips ({counts['microchip']}) and basic exams. Fewer clinics offer dental work ({counts['dental']}) or care for a sick or injured pet. Very few can keep a pet overnight, so a real emergency still means an emergency hospital.</p>
<h2>How to qualify</h2>
<p>Some clinics serve anyone who walks in. Others are limited to people under an income line, to residents of one city or county, or to seniors, veterans or people on public assistance. Have these ready: a photo ID, proof of address, and proof of income or benefits if the program asks for it. Each listing on this site repeats the organization's own rules.</p>
<h2>How to get an appointment</h2>
<ul><li>Book early. Low-cost surgery slots are often full for weeks.</li><li>Ask about walk-in vaccine days, which need no appointment.</li><li>Ask what the price includes. Pain medicine, an exam fee or a cone may be extra.</li><li>If one clinic is full, ask it who else to call. Staff usually know every program in the area.</li></ul>
<h2>Where to start</h2>
<p>Pick <a href="/#states">your state</a>, or go straight to <a href="/low-cost-vets/">low-cost vet clinics</a>, <a href="/spay-neuter/">spay and neuter programs</a> or <a href="/vaccine-clinics/">vaccine clinics</a>. If the problem is a bill you already have, see <a href="/help-with-vet-bills/">help with vet bills</a>.</p>
<h2>What it will not do</h2>
<p>A low-cost clinic keeps prices down by doing a narrow set of things many times a day. That means shorter visits, set clinic days and less choice of appointment times than a private practice. Complicated cases are often referred on. None of that makes the care worse for routine needs, but it helps to know before you go. For an ongoing illness, ask the clinic whether it can be your pet's regular vet or only handles one-off visits.</p>
<h2>If there is nothing near you</h2>
<p>Rural areas have the fewest options. Look at programs that serve your whole state, at mobile clinics that publish a route, and at the nearest larger city. A county animal services department can also tell you about voucher programs that are not widely advertised. When a general clinic is the only choice, call two or three and ask for the exam fee: prices differ more than most people expect.</p>"""),
         ("help-paying-vet-bills", "How to Get Help Paying a Vet Bill", "What to do when a vet bill is more than you can pay: payment plans, charities, and what each one needs from you.",
          f"""<p class="lede">A large vet bill does not have to end in debt or in giving up a pet. Work through these steps in order.</p>
<h2>1. Talk to the clinic before treatment starts</h2>
<p>Ask for a written estimate with a low and a high figure. Ask which items are essential today and which can wait. Ask whether the clinic offers a payment plan or accepts a financing card. Clinics have far more room to help before the work is done than after.</p>
<h2>2. Apply to assistance funds</h2>
<p>We list {counts['bill_help']} funds and charities that help pay vet bills. Most pay the clinic directly, want a vet's written estimate and diagnosis, and do not pay bills that are already settled. Each has limited money, so apply to several the same day. See <a href="/help-with-vet-bills/">help with vet bills</a> for the list and each one's rules.</p>
<h2>3. Look for a cheaper place to have the work done</h2>
<p>For care that is not an emergency, a nonprofit or humane society clinic may do the same procedure for much less. Check <a href="/low-cost-vets/">low-cost vet clinics</a> and the page for your city. Veterinary schools also run reduced-fee clinics in some states.</p>
<h2>4. Cut the other costs</h2>
<p>A <a href="/pet-food-banks/">pet food bank</a> can free up money for the bill. So can a <a href="/vaccine-clinics/">low-cost vaccine clinic</a> for routine shots.</p>
<h2>What to have ready</h2>
<ul><li>The written estimate and diagnosis from your vet</li><li>Proof of income or benefits</li><li>Photo ID and proof of address</li><li>Your pet's records, if another clinic will do the work</li></ul>
<p>This guide is general information, not financial advice. Each fund sets its own rules, and they change.</p>
<h2>What usually does not work</h2>
<p>Asking for help after the bill is paid rarely works, because most funds will not reimburse an owner. Applying to a single fund and waiting also wastes time when a pet is sick: funds run out of money partway through the month and may take days to answer. Crowdfunding can help, but it is slow and uncertain, so treat it as an extra, not the plan.</p>
<h2>If the answer is still no</h2>
<p>Ask the vet what the least costly safe option is. There is often more than one way to treat a problem, and vets can only offer the cheaper route if they know money is the limit. Ask whether medicine can be filled at an ordinary pharmacy, which sometimes costs less. Ask a local humane society whether it runs an emergency fund for residents, because small local funds are easier to get than national ones and are not always advertised.</p>"""),
         ("spay-neuter-vouchers", "How Low-Cost Spay and Neuter Programs Work", "Clinics, vouchers and state programs for low-cost or free spay and neuter: how each one works and how to apply.",
          f"""<p class="lede">Spay and neuter has more financial help behind it than any other vet service. It comes in three forms.</p>
<h2>High-volume clinics</h2>
<p>These clinics do little else, which is how they keep the price down. You book a date, drop your pet off in the morning and pick it up the same afternoon. Many serve anyone, with no income test. We list {counts['spay_neuter']} low-cost and free spay and neuter programs.</p>
<h2>Vouchers</h2>
<p>A voucher is a certificate from a city, county, state or charity that pays part or all of the surgery at a participating vet. You apply first, receive the voucher, then book with a clinic that accepts it. Vouchers usually expire, often within a few months, and most are for residents only.</p>
<h2>State programs</h2>
<p>Some states fund spay and neuter through license-plate sales or a tax check-off and pass the money to local programs. Where we have found one, it is on that state's page under programs that serve the whole state.</p>
<h2>What the price usually includes</h2>
<p>The surgery and anesthesia. Pain medicine to take home, a cone, vaccines given the same day and a fee for pets in heat, pregnant or overweight are often extra. Dog prices usually depend on weight. Where a clinic publishes its prices, its page here shows them exactly.</p>
<h2>Before the day</h2>
<ul><li>Ask the minimum age and weight. Many clinics set both.</li><li>Ask whether a rabies shot is required, and whether they can give it that day.</li><li>Follow the food and water instructions the clinic gives you.</li></ul>
<p>Find a program: <a href="/spay-neuter/">low-cost spay and neuter by state</a>.</p>
<h2>Cats that live outdoors</h2>
<p>Many clinics run a separate, cheaper service for community cats: unowned cats that live outdoors and are trapped, sterilized, vaccinated and returned. The price is often a flat package and may be free. Clinics usually ask that the cat arrive in a humane trap and may clip the tip of one ear so the cat can be recognized later. If you feed outdoor cats, ask your local program about its trap loans.</p>
<h2>If the wait is long</h2>
<p>Waits of several weeks are common in spring and summer. Put your name down anyway, then ask to be called if someone cancels. Check the next county's program, and ask whether a voucher can be used at a private vet who has an earlier date. Keep an unspayed female indoors and away from unneutered males while you wait.</p>"""),
         ("pet-emergency-cant-afford", "Pet Emergency and No Money: What to Do", "Steps to take when a pet needs emergency care and you cannot pay: where to go, what to ask and who may help.",
          f"""<p class="lede">If your pet cannot breathe, is bleeding heavily, has collapsed, is having seizures or may have eaten poison, go to an emergency hospital now. Sort out the money there.</p>
<h2>At the hospital</h2>
<ul><li>Say plainly at the front desk that money is tight. Staff hear it every day.</li><li>Ask for a written estimate before treatment, with the minimum needed to stabilize your pet listed separately.</li><li>Ask about a payment plan and which financing options the hospital accepts.</li><li>Ask whether your pet can be stabilized there and moved to a lower-cost clinic in the morning.</li></ul>
<h2>Finding a hospital that is open</h2>
<p>We list {counts['emergency_24h']} hospitals whose own websites say they are open 24 hours, every day: <a href="/emergency-vets/">24-hour emergency vets</a>. If none is near you, call your regular vet's number. Most play a recording that names the nearest emergency hospital.</p>
<h2>Help with the bill</h2>
<p>Some charities make emergency grants, usually paid straight to the hospital and usually needing the vet's estimate. Apply the same day, to more than one. See <a href="/help-with-vet-bills/">help with vet bills</a>.</p>
<h2>What low-cost clinics can and cannot do</h2>
<p>Most low-cost clinics are not set up for emergencies. They keep daytime hours and cannot hold a pet overnight. They are the right place for follow-up care once your pet is stable.</p>
<p>This page is general information, not veterinary advice. When in doubt, call an emergency hospital and describe what you are seeing.</p>
<h2>What to bring and say</h2>
<p>Bring any medicine your pet takes and, if poison is possible, the packaging of whatever was eaten. Tell staff when the problem started and what you have seen. If you call ahead, the hospital can be ready when you arrive and can tell you whether to come at all.</p>
<h2>Signs that cannot wait</h2>
<p>Trouble breathing, gums that are white, blue or grey, a swollen hard belly, repeated vomiting with nothing coming up, straining to urinate with no result (especially in male cats), seizures, collapse, heavy bleeding, a hard blow such as being hit by a car, and any suspected poisoning are treated as emergencies by animal hospitals. When you are unsure, phone a hospital and describe it. A phone call costs nothing.</p>
<h2>Afterward</h2>
<p>Ask for copies of the records and a written plan for follow-up care. A low-cost clinic can often handle rechecks, stitches out and repeat medicine for less than the emergency hospital.</p>""")]
    gl = ""
    for s, title, desc, html in G:
        body = f"{MOTION}{strip('emergency_24h' if 'emergency' in s else 'bill_help' if 'bills' in s else 'low_cost_vet')}<h1>{esc(title)}</h1>{html}"
        if site.gate(f"/guides/{s}/", body, [1] * 5):
            site.page(f"/guides/{s}/", title, desc, body, [("/guides/", "Guides")], [{"@context": "https://schema.org", "@type": "Article", "headline": title, "url": U + f"/guides/{s}/", "publisher": {"@type": "Organization", "name": site.c["brand"]}}])
            gl += f'<li><a href="/guides/{s}/">{esc(title)}</a><br><span class="src">{esc(desc)}</span></li>'
    about = f"""<h1>About {esc(site.c['brand'])}</h1>
<p class="lede">A free directory of low-cost, free and emergency veterinary care in the United States.</p>
<h2>Why it exists</h2>
<p>Good low-cost vet care is out there, but it is hard to find. It is run by thousands of separate humane societies, county departments, nonprofit clinics and charities, each with its own website, its own rules about who qualifies and its own prices. Someone with a sick pet and a tight budget does not have time to read them all. We read them so you do not have to, and put the facts side by side.</p>
<h2>What is listed</h2>
<p>{len(live):,} programs in {n_states} states: low-cost and nonprofit clinics, low-cost and free spay and neuter, vaccine clinics, free care for people who qualify, pet food banks, funds that help pay vet bills, low-cost mobile clinics and hospitals open 24 hours. Behind them is a general directory of {len(clinics):,} veterinary clinics for regular care.</p>
<h2>How a listing is made</h2>
<ul><li>We read the organization's own website, one page at a time. Government pages are used for government programs.</li>
<li>We record what it says: services, who qualifies, prices, hours, how to book. If the site does not say, we leave it blank. We do not guess.</li>
<li>Prices are copied exactly and shown with the month we read them. We never round or estimate.</li>
<li>Descriptions are written in our own words. We do not copy text, reviews, ratings, photos or logos.</li>
<li>We do not list the names of vets or staff.</li>
<li>Each listing shows the pages it came from, so you can check it yourself.</li></ul>
<h2>What we are not</h2>
<p>{site.c['what'].split('We are not')[0].strip()} We are not a veterinary clinic and nothing here is veterinary advice. In an emergency, call a veterinarian or an emergency animal hospital.</p>
<h2>Who publishes it</h2>
<p>{esc(site.c['brand'])} is published by AltMountain LLC. No clinic or program pays to be listed. See <a href="/disclosure/">how we make money</a> and <a href="/sources/">our sources</a>.</p>
<h2>Corrections and additions</h2>
<p>Run a low-cost program that is missing, or see something out of date? Email <a href="mailto:{site.c['contact']}">{site.c['contact']}</a> with a link to the page on your website that shows the details. Listings are free.</p>"""
    site.page("/about/", f"About {site.c['brand']}", f"What {site.c['brand']} is, how each listing is checked on the organization's own website, and who publishes it.", about)
    site.page("/guides/", "Guides to Paying Less at the Vet", "Plain guides to finding low-cost vet care, help with vet bills, spay and neuter programs and what to do in a pet emergency.", f'<h1>Guides to paying less at the vet</h1><p class="lede">Short, plain guides built on the programs in this directory.</p><ul class="cards">{gl}</ul>'
          f'<h2>Where to start</h2><p>If your pet is hurt or sick right now, start with the emergency guide and call ahead on the way, so the hospital is ready and can tell you what a first exam costs. If the problem can wait a day or two, the guide to finding low-cost care walks through who runs low-cost clinics, how to get an appointment and what to ask before you book. For planned care, the spay and neuter and vaccine guides explain how vouchers, clinic days and income rules usually work.</p>'
          f'<p>Each guide links straight to the matching programs in your state, and every program page shows who qualifies, what it charges where it publishes prices, and the pages we read it from. We list {len(live):,} programs in {n_states} states, and we update a listing whenever an organization changes its own website. If you spot something out of date, tell us at <a href="mailto:{site.c["contact"]}">{site.c["contact"]}</a> and we will check it against the source and fix it.</p>')
    return {"programs": len(live), "cities": len(live_city), "clinics": len(clinics)}
