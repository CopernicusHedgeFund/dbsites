#!/usr/bin/env python3
"""Twice-monthly traffic email for Ward's database sites (movingcompanylookup.com, petinsurancedatabase.com, petinsuranceforcats.com).

Usage:  python3 tools/report_email.py <traffic_live.json> <out_dir>
Writes <out_dir>/email.html, chart PNGs, <out_dir>/Database-sites-report-YYYY-MM-DD.pdf and <out_dir>/manifest.json:
  {"subject", "text", "images": [png paths in cid:att0.. order], "pdf"}
Counts only (no visitor details). Exact numbers, never rounded. Real people and totals with bots are always shown separately.
"""
import json, os, re, sys, subprocess, shutil, datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

SRC, OUT = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True)
d = json.load(open(SRC))
ALL = [("movingcompanylookup.com", "Moving Company Lookup", "dist_move", "🚚"), ("petinsurancedatabase.com", "Pet Insurance Database", "dist_pet", "🐶"),
       ("petinsuranceforcats.com", "Pet Insurance for Cats", "dist_cat", "🐱"),
       ("lowcostvetnearme.com", "Low Cost Vet Near Me", "dist_vet", "🩺")]
LIVE = set(re.findall(r'"(dist_\w+)":', open(os.path.join(ROOT, "tools/indexnow.py")).read().split("LIVE")[1].split("}")[0]))
BLUE, ORANGE, PURPLE, GREEN, GOLD, GRAY, PINK = "#1f4e8c", "#ff8a3d", "#7b61ff", "#2e9e6b", "#e8b100", "#9aa5b1", "#e15779"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 13, "figure.dpi": 110})
today = dt.date.fromisoformat(d["generated"][:10]); period_start = today - dt.timedelta(days=15)
def D(x): return x if isinstance(x, dict) else {}   # PHP sends an empty array as [] not {}
def in_period(x): return dt.date.fromisoformat(x) > period_start
def pages_built(dist):
    p = os.path.join(ROOT, dist, "sitemap.xml")
    return open(p).read().count("<loc>") if os.path.exists(p) else 0

imgs = []
def save(fig, name):
    p = os.path.join(OUT, name); fig.tight_layout(); fig.savefig(p, facecolor="white"); plt.close(fig)
    imgs.append(p); return f"cid:att{len(imgs) - 1}"

def charts(tag, title, days):
    dates = sorted(days)
    if not dates: return "", dates
    labels = [dt.date.fromisoformat(x).strftime("%b %-d") for x in dates]
    def cum(k):
        t, o = 0, []
        for x in dates: t += days[x][k]; o.append(t)
        return o
    def ticks(ax):
        n = len(labels); step = max(1, n // 10); ax.set_xticks(range(0, n, step)); ax.set_xticklabels(labels[::step])
        ax.yaxis.set_major_locator(MaxNLocator(integer=True)); ax.grid(axis="y", alpha=.25); ax.legend(frameon=False, loc="upper left")
    def line(t, a, b, ca, cb, name):
        fig, ax = plt.subplots(figsize=(8, 3.1)); x = range(len(dates))
        ax.plot(x, a, color=ca, lw=3, marker="o", ms=4, label="Page views"); ax.fill_between(x, a, color=ca, alpha=.08)
        ax.plot(x, b, color=cb, lw=3, marker="o", ms=4, label="Visitors"); ax.set_title(t); ticks(ax); return save(fig, name)
    def bar(t, a, b, ca, cb, name):
        fig, ax = plt.subplots(figsize=(8, 2.6)); x = range(len(dates)); w = .4
        ax.bar([i - w / 2 for i in x], a, w, color=ca, label="Page views"); ax.bar([i + w / 2 for i in x], b, w, color=cb, label="Visitors")
        ax.set_title(t); ticks(ax); return save(fig, name)
    ids = [line(f"{title}: running total since launch (incl. bots)", cum("views"), cum("visitors"), GRAY, BLUE, f"{tag}_1.png"),
           bar(f"{title}: daily volume (incl. bots)", [days[x]["views"] for x in dates], [days[x]["visitors"] for x in dates], GRAY, BLUE, f"{tag}_2.png"),
           line(f"{title}: real people only, running total", cum("pv"), cum("pu"), ORANGE, PURPLE, f"{tag}_3.png"),
           bar(f"{title}: real people only, daily volume", [days[x]["pv"] for x in dates], [days[x]["pu"] for x in dates], ORANGE, PURPLE, f"{tag}_4.png")]
    return "".join(f'<img src="{c}" width="600" style="width:100%;max-width:600px;display:block;margin:10px 0">' for c in ids), dates


def card(num, label, color):
    return f"<td style='padding:6px'><div style='background:{color};color:#fff;border-radius:14px;padding:14px 10px;text-align:center'><div style='font-size:26px;font-weight:800'>{num:,}</div><div style='font-size:12px'>{label}</div></div></td>"
def img_tag(cid): return f'<img src="{cid}" width="600" style="width:100%;max-width:600px;display:block;margin:6px 0">'
def lst(m, empty, n=10):
    return "".join(f"<li>{k} <span style='color:#888'>({v:,})</span></li>" for k, v in list(m.items())[:n]) or f"<li>{empty}</li>"

# Laid out like the ShelterDayOut report (Ward, Dec 1, 2026): hero and cards, what happened, the money section first,
# then one set of traffic charts for all sites together, then where real visitors came from, site by site.
combined, per_site, text, notlive = {}, [], [], []
TOT = dict.fromkeys(("pu15", "pu", "v15", "v", "u15", "u", "pv15", "pv", "out15", "out", "paid15", "paid", "forms15", "forms", "s15", "g15", "b15", "g", "b"), 0)
best = None; partners, spots, pages_paid, forms_by, hosts_out = {}, {"Top menu buttons": 0, "Top quote bar": 0, "Menu pages": 0, "Bottom quote box": 0}, {}, {}, {}
src_html, src_text, site_rows, paid_daily, gb_daily = "", "", "", {}, {}
for host, nice, dist, emoji in ALL:
    n_pages = pages_built(dist)
    if dist not in LIVE:
        notlive.append(f"{emoji} <b>{nice}</b> ({host}): not launched yet, {n_pages:,} pages built."); continue
    s = D(d["sites"].get(host)); days = {}
    for x in s.get("daily", []):
        days[x["date"]] = {"views": x["views"], "visitors": x["visitors"], "pv": x["people_views"], "pu": x["people_visitors"],
                           "out": x.get("clicks_out", 0), "paid": x.get("clicks_paid", 0), "forms": x.get("forms", 0), "ps": x.get("people_search_visits", 0)}
        c = combined.setdefault(x["date"], {"views": 0, "visitors": 0, "pv": 0, "pu": 0, "out": 0, "paid": 0, "forms": 0})
        for k in c: c[k] += days[x["date"]][k]
        paid_daily.setdefault(x["date"], {})[nice] = days[x["date"]]["paid"]
    def S(k, per=False): return sum(v[k] for x, v in days.items() if not per or in_period(x))
    for a, k in (("pu", "pu"), ("v", "views"), ("u", "visitors"), ("pv", "pv"), ("out", "out"), ("paid", "paid"), ("forms", "forms")):
        TOT[a] += S(k); TOT[a + "15"] += S(k, True)
    TOT["s15"] += S("ps", True)
    for x, v in days.items():
        if v["pu"] and (best is None or v["pu"] > best[1]): best = (x, v["pu"], nice)
    # ---- sources: Google and Bing always side by side, even at 0; the rest by size
    ps = D(s.get("people_sources")); per = {}
    for day, m in D(ps.get("daily")).items():
        g = gb_daily.setdefault(day, {"google": 0, "bing": 0}); g["google"] += D(m).get("google", 0); g["bing"] += D(m).get("bing", 0)
        if in_period(day):
            for k, v in D(m).items(): per[k] = per.get(k, 0) + v
    tot = D(ps.get("since_launch"))
    keys = ["google", "bing"] + sorted((set(per) | set(tot)) - {"google", "bing"}, key=lambda k: -(per.get(k, 0) * 100000 + tot.get(k, 0)))
    g15, b15, gT, bT = per.get("google", 0), per.get("bing", 0), tot.get("google", 0), tot.get("bing", 0)
    TOT["g15"] += g15; TOT["b15"] += b15; TOT["g"] += gT; TOT["b"] += bT
    fig, ax = plt.subplots(figsize=(8, 0.45 * len(keys) + 1)); ks = keys[::-1]; vals = [per.get(k, 0) for k in ks]
    ax.barh(ks, vals, color=[{"google": "#4285f4", "bing": "#008373", "facebook": "#1877f2", "instagram": "#c13584", "direct": GOLD}.get(k, GREEN) for k in ks])
    for i, v in enumerate(vals): ax.text(v, i, f" {v:,}", va="center")
    ax.set_title(f"{nice}: where real visitors came from (last 15 days)"); ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    rows = "".join(f"<tr><td style='padding:4px 10px'>{k}</td><td style='padding:4px 10px;text-align:right'><b>{per.get(k, 0):,}</b></td><td style='padding:4px 10px;text-align:right;color:#666'>{tot.get(k, 0):,}</td></tr>" for k in keys)
    others = D(ps.get("other_sites")); other_line = ("<p style='font-size:14px;margin:0 0 14px'>Other sites sending people: " + ", ".join(f"{k} ({v:,})" for k, v in list(others.items())[:8]) + ".</p>") if others else ""
    src_html += (img_tag(save(fig, f"{dist}_src.png")) + "<table style='border-collapse:collapse;font-size:14px;margin:0 0 8px'><tr style='color:#666'><td style='padding:4px 10px'>Source (real visitors)</td>"
                 f"<td style='padding:4px 10px'>Last 15 days</td><td style='padding:4px 10px'>Since launch</td></tr>{rows}</table>{other_line}")
    src_text += f"\n{nice} sources (last 15 days / since launch): " + ", ".join(f"{k} {per.get(k, 0)}/{tot.get(k, 0)}" for k in keys)
    # ---- money: roll link names up to one total per partner, and by spot on the page
    ck = D(s.get("clicks"))
    for k, v in D(ck.get("paid_by_partner")).items():
        if k.startswith("menu") and k.endswith("-interest"): spots["Top menu buttons"] += v; continue
        where = "Top quote bar" if "-top-" in k else "Menu pages" if "-menu-" in k else "Bottom quote box"
        name = k.replace("-top-", "-").replace("-menu-", "-").replace("-unpaid", "").replace("quotes-interest", "moving quotes guide")
        partners[name] = partners.get(name, 0) + v; spots[where] += v
    for k, v in D(ck.get("paid_by_page")).items(): pages_paid[f"{nice}: {k}"] = v
    for k, v in D(ck.get("forms_by_partner")).items(): forms_by[k] = forms_by.get(k, 0) + v
    for k, v in D(ck.get("top_hosts")).items():
        if k != host: hosts_out[k] = hosts_out.get(k, 0) + v
    top = list(D(s.get("top_pages_7d")).items())[:5]
    site_rows += (f"<tr><td style='padding:6px 8px'>{emoji} <b>{nice}</b><br><span style='color:#888;font-size:12px'>{n_pages:,} pages live</span></td>"
                  f"<td style='padding:6px 8px;text-align:right'><b>{S('pu', True):,}</b> / {S('visitors', True):,}</td><td style='padding:6px 8px;text-align:right'><b>{S('pv', True):,}</b> / {S('views', True):,}</td>"
                  f"<td style='padding:6px 8px;text-align:right'><b>{S('pu'):,}</b> / {S('visitors'):,}</td><td style='padding:6px 8px;text-align:right'>{S('paid', True):,}</td></tr>")
    per_site.append((emoji, nice, top))
    text.append(f"{nice}: {S('pu', True)} real visitors / {S('pv', True)} real page views in 15 days (with bots {S('visitors', True)} / {S('views', True)}); since launch {S('pu')} real visitors (with bots {S('visitors')}); "
                f"income-link clicks {S('paid', True)}, income forms sent {S('forms', True)}, all clicks out {S('out', True)}; real visitors from Google {g15} and Bing {b15} in 15 days.")

dates = sorted(combined); labels = [dt.date.fromisoformat(x).strftime("%b %-d") for x in dates]
def xt(ax, legend=True):
    n = len(dates); step = max(1, n // 10); ax.set_xticks(range(0, n, step)); ax.set_xticklabels(labels[::step])
    ax.yaxis.set_major_locator(MaxNLocator(integer=True)); ax.grid(axis="y", alpha=.25)
    if legend: ax.legend(frameon=False, loc="upper left", fontsize=9)
money_imgs = ""
if dates:
    # money daily volume: what visitors did that can earn money (the shelter report's "impact daily volume")
    # Both money charts go in ONE image: Gmail refuses a message with more than 10 attached files, and the email
    # carries every chart plus the PDF (11 files made the Dec 15, 2026 report fail to send). Keep the total at 10 or fewer.
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(8, 6.0), gridspec_kw={"height_ratios": [3.2, 2.6]}); x = range(len(dates)); w = .27
    series = [("paid", "Clicks on income links", GREEN), ("forms", "Income forms sent", PINK), ("out", "All clicks out to other sites", GRAY)]
    for j, (k, lab, col) in enumerate(series): ax.bar([i - w + j * w for i in x], [combined[q][k] for q in dates], w, color=col, label=lab)
    ax.set_ylim(0, max(1, max(max(combined[q][k] for q in dates) for k, _, _ in series)) * 1.2); ax.set_title("Money watch daily volume: clicks and forms that can earn"); xt(ax)
    ax = ax2; live = [n for _, n, ds, _ in ALL if ds in LIVE]; w = .8 / max(1, len(live))
    for j, (n, col) in enumerate(zip(live, (BLUE, GREEN, PURPLE))): ax.bar([i - .4 + w / 2 + j * w for i in x], [paid_daily.get(q, {}).get(n, 0) for q in dates], w, color=col, label=n)
    ax.set_ylim(0, max(1, max(max(paid_daily.get(q, {}).values() or [0]) for q in dates)) * 1.2); ax.set_title("Income-link clicks, by site"); xt(ax)
    fig.tight_layout(); money_imgs += img_tag(save(fig, "money.png"))
    fig, ax = plt.subplots(figsize=(8, 2.6)); w = .4
    ga = [gb_daily.get(q, {}).get("google", 0) for q in dates]; ba = [gb_daily.get(q, {}).get("bing", 0) for q in dates]
    ax.bar([i - w / 2 for i in x], ga, w, color="#4285f4", label="Google"); ax.bar([i + w / 2 for i in x], ba, w, color="#008373", label="Bing")
    ax.set_ylim(0, max(1, max(ga + ba)) * 1.2); ax.set_title("Real visitors from Google and Bing, by day (all sites)"); xt(ax)
    gb_img = img_tag(save(fig, "google_bing.png"))
else: gb_img = ""
traffic_imgs, _ = charts("all", "All sites", combined)
partners = dict(sorted(partners.items(), key=lambda kv: -kv[1])); pages_paid = dict(sorted(pages_paid.items(), key=lambda kv: -kv[1])); hosts_out = dict(sorted(hosts_out.items(), key=lambda kv: -kv[1]))
spots = {k: v for k, v in spots.items() if any(spots.values())}
rate15 = f"{TOT['paid15'] / TOT['pv15'] * 100:.2f}" if TOT["pv15"] else "0.00"
live_pages = sum(pages_built(ds) for _, _, ds, _ in ALL if ds in LIVE)

cheer = []
if TOT["pu15"]: cheer.append(f"<b>{TOT['pu15']:,}</b> real people used your sites in the last 15 days, and <b>{TOT['s15']:,}</b> of their visits came from a search engine.")
else: cheer.append("No real visitors were recorded in the last 15 days. That is normal for brand-new sites: search engines take weeks to start sending people.")
if TOT["paid15"] or TOT["forms15"]: cheer.append(f"Visitors clicked an income link <b>{TOT['paid15']:,}</b> times and sent <b>{TOT['forms15']:,}</b> income forms. Clicks before December 4, 2026 include our own testing of the buttons, so treat those as a check that tracking works, not as shoppers.")
else: cheer.append("Nobody has clicked an income link in the last 15 days. Every click will be counted in the money section below the moment it happens.")
if best: cheer.append(f"Your busiest day so far was <b>{dt.date.fromisoformat(best[0]).strftime('%B %-d')}</b> on {best[2]}, with <b>{best[1]:,}</b> real visitors.")
cheer.append(f"Right now <b>{live_pages:,}</b> pages are live across the three sites, every fact tied to a public record, kept fresh twice a month without you lifting a finger.")
cheer.append("The partner links are unpaid test links for now. The counts here are what an affiliate program will ask about when you apply.")

period_label = f"{(period_start + dt.timedelta(days=1)).strftime('%B %-d')} to {today.strftime('%B %-d, %Y')}"
tops_html = "".join(f"<p style='font-size:14px;margin:10px 0 2px'><b>{e} {n}</b></p><ul style='font-size:14px;line-height:1.5;margin:2px 0'>" + (lst(dict(t), "", 5) or "<li>No page views in the last 7 days yet.</li>") + "</ul>" for e, n, t in per_site)
html = f"""<!DOCTYPE html><html><body style="margin:0;background:#eef5ff;font-family:Helvetica,Arial,sans-serif;color:#222">
<div style="max-width:640px;margin:0 auto;background:#ffffff">
<div style="background:linear-gradient(135deg,#1f4e8c,#ff8a3d);background-color:#1f4e8c;color:#fff;padding:28px 24px;text-align:center">
<div style="font-size:40px">🚚 🐶 🐱</div>
<h1 style="margin:8px 0 4px;font-size:26px">You're helping people move and insure their pets</h1>
<div style="font-size:15px;opacity:.95">Moving Company Lookup + Pet Insurance Database + Pet Insurance for Cats · {period_label}</div></div>
<div style="padding:18px 20px">
<table width="100%" style="border-collapse:collapse"><tr>
{card(TOT['paid15'] + TOT['forms15'], "income-link clicks and forms (15 days)", GREEN)}{card(TOT['pu15'], "real visitors (15 days)", PURPLE)}{card(TOT['pu'], "real visitors since launch", BLUE)}
</tr><tr>
{card(TOT['g15'], "real visitors from Google (15 days)", "#4285f4")}{card(TOT['b15'], "real visitors from Bing (15 days)", "#008373")}{card(TOT['u15'], "visitors including bots (15 days)", GRAY)}
</tr></table>
<h2 style="color:#e15779;margin:22px 0 6px">💛 What you did this half-month</h2>
<ul style="font-size:15px;line-height:1.55;padding-left:20px">{''.join(f'<li>{c}</li>' for c in cheer)}</ul>

<h2 style="color:{GREEN};margin:22px 0 6px">💰 Money watch: clicks that can earn</h2>
<p style="font-size:15px">Last 15 days: <b>{TOT['paid15']:,}</b> clicks on income links and <b>{TOT['forms15']:,}</b> income forms sent. Since launch: <b>{TOT['paid']:,}</b> clicks and <b>{TOT['forms']:,}</b> forms.
That is {rate15} income-link clicks per 100 real page views in the last 15 days. All clicks out to other sites: {TOT['out15']:,} in 15 days, {TOT['out']:,} since launch.</p>
<p style="font-size:14px;color:#666">Nobody pays for these links yet. They are plain links to companies you may apply to as a partner, counted so you can see what works. Clicks on a menu button count as interest; clicks on a company's name are the ones a partner would pay for.</p>
{money_imgs}
<table width="100%" style="border-collapse:collapse;font-size:14px"><tr valign="top">
<td width="50%" style="padding-right:8px"><b>Partners people clicked most</b><ol style="margin:4px 0;padding-left:20px">{lst(partners, 'No partner clicks yet. The first ones will show here.')}</ol>
<b>Which spot on the page got the clicks</b><ul style="margin:4px 0;padding-left:18px">{lst(spots, 'none yet')}</ul></td>
<td width="50%"><b>Pages that earned the most clicks</b><ol style="margin:4px 0;padding-left:20px">{lst(pages_paid, 'none yet')}</ol>
<b>Forms sent, by partner</b><ul style="margin:4px 0;padding-left:18px">{lst(forms_by, 'none yet (there are no forms on the sites)')}</ul>
<b>Where other clicks out went</b><ul style="margin:4px 0;padding-left:18px">{lst(hosts_out, 'none yet')}</ul></td></tr></table>

<h2 style="color:#1f9e89;margin:26px 0 6px">📈 Traffic, all three sites</h2>
<p style="font-size:15px">Last 15 days: <b>{TOT['pu15']:,}</b> real people viewed <b>{TOT['pv15']:,}</b> pages (including bots: <b>{TOT['u15']:,}</b> visitors, <b>{TOT['v15']:,}</b> page views).<br>
Since launch: <b>{TOT['pu']:,}</b> real people, <b>{TOT['pv']:,}</b> real page views (including bots: <b>{TOT['u']:,}</b> visitors, <b>{TOT['v']:,}</b> page views).</p>
{traffic_imgs or '<p style="font-size:15px;color:#666">No visits recorded yet.</p>'}
<table width="100%" style="border-collapse:collapse;font-size:13px;margin:10px 0"><tr style="color:#666;border-bottom:1px solid #ddd"><td style='padding:6px 8px'>Site</td><td style='padding:6px 8px;text-align:right'>Visitors, 15 days<br><b>real</b> / with bots</td>
<td style='padding:6px 8px;text-align:right'>Page views, 15 days<br><b>real</b> / with bots</td><td style='padding:6px 8px;text-align:right'>Visitors since launch<br><b>real</b> / with bots</td><td style='padding:6px 8px;text-align:right'>Income-link clicks<br>15 days</td></tr>{site_rows}</table>

<h2 style="color:#1f9e89;margin:26px 0 6px">🔎 Where real visitors came from</h2>
<p style="font-size:15px"><b>Search engines:</b> Google sent <b>{TOT['g15']:,}</b> real visitors and Bing sent <b>{TOT['b15']:,}</b> in the last 15 days (since launch: Google {TOT['g']:,}, Bing {TOT['b']:,}).</p>
{gb_img}
{src_html}
<h2 style="color:#1f9e89;margin:26px 0 6px">📄 Most-viewed pages, last 7 days (including bots)</h2>
{tops_html}
{('<h2 style="color:' + BLUE + ';margin:26px 0 6px">🛠️ Still in the workshop</h2><ul style="font-size:15px;line-height:1.55;padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in notlive) + '</ul>') if notlive else ''}
<div style="background:#eaf3ff;border-radius:14px;padding:16px 18px;margin:24px 0;font-size:15px;line-height:1.5">
🚚 <b>Thank you, Ward.</b> Behind every number here is someone about to hand their belongings to a mover, or deciding how to protect a pet, who got a straight answer because of what you built. That matters.</div>
<p style="font-size:12px;color:#888;text-align:center">Counts only, no visitor details. Real people = bot visits removed. Numbers are exact. Days are Denver time. Data as of {d['generated'][:16].replace('T', ' ')} UTC.<br>The three sites are published by AltMountain LLC.</p>
</div></div></body></html>"""
open(os.path.join(OUT, "email.html"), "w").write(html)
# ---- PDF to keep: same page with the charts as local files, printed by headless Chrome
page = html
for i, p in enumerate(imgs): page = page.replace(f'"cid:att{i}"', f'"{os.path.basename(p)}"')
page = page.replace("<body ", "<body data-x ", 1).replace('style="margin:0;background:#eef5ff;', 'style="-webkit-print-color-adjust:exact;print-color-adjust:exact;margin:0;background:#eef5ff;', 1)
ph = os.path.abspath(os.path.join(OUT, "report_print.html")); open(ph, "w").write(page)
pdf = os.path.abspath(os.path.join(OUT, f"Database-sites-report-{today.isoformat()}.pdf"))
for exe in ("google-chrome", "chromium", "chromium-browser"):
    if shutil.which(exe):
        subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", "file://" + ph], capture_output=True, timeout=180); break
helped = TOT["paid15"] + TOT["forms15"]
subject = f"🚚🐾 Your database sites: {TOT['pu15']:,} real visitors and {helped:,} income clicks in the last 15 days ({today.strftime('%b %-d')})"
json.dump({"subject": subject, "text": "Database sites report, " + period_label + "\n" + f"Income-link clicks and forms (15 days): {helped} ({TOT['paid15']} clicks, {TOT['forms15']} forms)\n"
           + f"Real visitors: {TOT['pu15']} (15 days), {TOT['pu']} since launch. Incl. bots: {TOT['u15']} / {TOT['u']}. From Google {TOT['g15']}, from Bing {TOT['b15']} (15 days).\n" + "\n".join(text) + src_text
           + ("\nNot launched yet: " + "; ".join(re.sub('<[^>]+>', '', x) for x in notlive) if notlive else ""),
           "images": imgs, "pdf": pdf if os.path.exists(pdf) else None}, open(os.path.join(OUT, "manifest.json"), "w"), indent=1, ensure_ascii=False)
assert len(imgs) + 1 <= 10, f"{len(imgs)} images + PDF is more than the 10 files one email can carry"
print(subject); print("images:", len(imgs), "pdf:", os.path.exists(pdf))
