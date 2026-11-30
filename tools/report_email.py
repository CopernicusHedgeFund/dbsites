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
       ("petinsuranceforcats.com", "Pet Insurance for Cats", "dist_cat", "🐱")]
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

combined, sections, text, notlive = {}, "", [], []
TOT = {"pu15": 0, "pu": 0, "v15": 0, "v": 0, "u15": 0, "u": 0, "pv15": 0, "pv": 0, "out15": 0, "out": 0, "paid15": 0, "paid": 0, "forms15": 0, "forms": 0, "s15": 0}
best = None
for host, nice, dist, emoji in ALL:
    n_pages = pages_built(dist)
    if dist not in LIVE:
        notlive.append(f"{emoji} <b>{nice}</b> ({host}): not launched yet, {n_pages:,} pages built."); continue
    s = D(d["sites"].get(host)); days = {}
    for x in s.get("daily", []):
        days[x["date"]] = {"views": x["views"], "visitors": x["visitors"], "pv": x["people_views"], "pu": x["people_visitors"],
                           "out": x.get("clicks_out", 0), "paid": x.get("clicks_paid", 0), "forms": x.get("forms", 0), "ps": x.get("people_search_visits", 0)}
        c = combined.setdefault(x["date"], {"views": 0, "visitors": 0, "pv": 0, "pu": 0})
        for k in c: c[k] += days[x["date"]][k]
    def S(k, per=False): return sum(v[k] for x, v in days.items() if not per or in_period(x))
    for a, k in (("pu", "pu"), ("v", "views"), ("u", "visitors"), ("pv", "pv"), ("out", "out"), ("paid", "paid"), ("forms", "forms")):
        TOT[a] += S(k); TOT[a + "15"] += S(k, True)
    TOT["s15"] += S("ps", True)
    for x, v in days.items():
        if v["pu"] and (best is None or v["pu"] > best[1]): best = (x, v["pu"], nice)
    img, dates = charts(dist, nice, days)
    ps = D(s.get("people_sources")); per = {}
    for day, m in D(ps.get("daily")).items():
        if in_period(day):
            for k, v in m.items(): per[k] = per.get(k, 0) + v
    tot = D(ps.get("since_launch"))
    # Google and Bing are always shown side by side, even at 0; other sources follow by size
    rest = sorted((set(per) | set(tot)) - {"google", "bing"}, key=lambda k: -(per.get(k, 0) * 100000 + tot.get(k, 0)))
    keys = ["google", "bing"] + rest
    g15, b15, gT, bT = per.get("google", 0), per.get("bing", 0), tot.get("google", 0), tot.get("bing", 0)
    TOT["g15"] = TOT.get("g15", 0) + g15; TOT["b15"] = TOT.get("b15", 0) + b15; TOT["g"] = TOT.get("g", 0) + gT; TOT["b"] = TOT.get("b", 0) + bT
    src = ""
    if dates:
        sd = D(ps.get("daily")); fig, ax = plt.subplots(figsize=(8, 2.6)); x = range(len(dates)); w = .4
        ax.bar([i - w / 2 for i in x], [D(sd.get(k)).get("google", 0) for k in dates], w, color="#4285f4", label="Google")
        ax.bar([i + w / 2 for i in x], [D(sd.get(k)).get("bing", 0) for k in dates], w, color="#008373", label="Bing")
        ax.set_ylim(0, max(1, max([D(sd.get(k)).get("google", 0) for k in dates] + [D(sd.get(k)).get("bing", 0) for k in dates])) * 1.15)
        ax.set_title(f"{nice}: real visitors from Google and Bing, by day"); n = len(dates); step = max(1, n // 10)
        ax.set_xticks(range(0, n, step)); ax.set_xticklabels([dt.date.fromisoformat(k).strftime("%b %-d") for k in dates][::step])
        ax.yaxis.set_major_locator(MaxNLocator(integer=True)); ax.grid(axis="y", alpha=.25); ax.legend(frameon=False, loc="upper left")
        cid = save(fig, f"{dist}_gb.png")
        src += (f'<p style="font-size:15px"><b>Search engines:</b> Google sent <b>{g15:,}</b> real visitors and Bing sent <b>{b15:,}</b> in the last 15 days (since launch: Google {gT:,}, Bing {bT:,}).</p>'
                f'<img src="{cid}" width="600" style="width:100%;max-width:600px;display:block;margin:10px 0">')
    if keys:
        fig, ax = plt.subplots(figsize=(8, 0.45 * len(keys) + 1)); ks = keys[::-1]; vals = [per.get(k, 0) for k in ks]
        ax.barh(ks, vals, color=[{"google": "#4285f4", "bing": "#008373", "facebook": "#1877f2", "instagram": "#c13584", "direct": GOLD}.get(k, GREEN) for k in ks])
        for i, v in enumerate(vals): ax.text(v, i, f" {v:,}", va="center")
        ax.set_title(f"{nice}: where real visitors came from (last 15 days)"); ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        cid = save(fig, f"{dist}_src.png")
        rows = "".join(f"<tr><td style='padding:4px 10px'>{k}</td><td style='padding:4px 10px;text-align:right'><b>{per.get(k, 0):,}</b></td><td style='padding:4px 10px;text-align:right;color:#666'>{tot.get(k, 0):,}</td></tr>" for k in keys)
        src += (f'<img src="{cid}" width="600" style="width:100%;max-width:600px;display:block;margin:10px 0"><table style="border-collapse:collapse;font-size:14px;margin:0 0 14px">'
               f"<tr style='color:#666'><td style='padding:4px 10px'>Source (real visitors)</td><td style='padding:4px 10px'>Last 15 days</td><td style='padding:4px 10px'>Since launch</td></tr>{rows}</table>")
    top = list(D(s.get("top_pages_7d")).items())[:8]
    top_html = "".join(f"<li>{p} <span style='color:#888'>({c:,})</span></li>" for p, c in top) or "<li>No page views in the last 7 days yet.</li>"
    # ---- money watch: clicks on income links, income-form submits, and all clicks out
    ck = D(s.get("clicks")); money = ""
    if dates:
        fig, ax = plt.subplots(figsize=(8, 2.8)); x = range(len(dates)); w = .27
        ax.bar([i - w for i in x], [days[k]["paid"] for k in dates], w, color=GREEN, label="Income-link clicks")
        ax.bar([i for i in x], [days[k]["forms"] for k in dates], w, color=PINK, label="Income forms sent")
        ax.bar([i + w for i in x], [days[k]["out"] for k in dates], w, color=GRAY, label="All clicks out")
        ax.set_ylim(0, max(1, max(days[k]["out"] for k in dates), max(days[k]["paid"] for k in dates), max(days[k]["forms"] for k in dates)) * 1.15)
        ax.set_title(f"{nice}: money watch, by day"); n = len(dates); step = max(1, n // 10)
        ax.set_xticks(range(0, n, step)); ax.set_xticklabels([dt.date.fromisoformat(k).strftime("%b %-d") for k in dates][::step])
        ax.yaxis.set_major_locator(MaxNLocator(integer=True)); ax.grid(axis="y", alpha=.25); ax.legend(frameon=False, loc="upper left", fontsize=9)
        money = f'<img src="{save(fig, f"{dist}_money.png")}" width="600" style="width:100%;max-width:600px;display:block;margin:10px 0">'
    def lst(m, empty):
        return "".join(f"<li>{k} <span style='color:#888'>({v:,})</span></li>" for k, v in list(D(m).items())[:8]) or f"<li>{empty}</li>"
    def lst2(m, empty):
        return "".join(f"<li>{k} <span style='color:#888'>({v:,})</span></li>" for k, v in list(m.items())[:14]) or f"<li>{empty}</li>"
    pv15, pvT = S("pv", True), S("pv")
    rate15 = f"{S('paid', True) / pv15 * 100:.2f}" if pv15 else "0.00"; rateT = f"{S('paid') / pvT * 100:.2f}" if pvT else "0.00"
    # Roll the raw link names up: one total per partner, and top quote bar vs bottom quote box.
    raw = D(ck.get("paid_by_partner")); merged, pos = {}, {"Top quote bar": 0, "Bottom quote box": 0}
    pos["Menu pages"] = 0; pos["Top menu buttons"] = 0
    for k, v in raw.items():
        if k.startswith("menu") and k.endswith("-interest"):
            pos["Top menu buttons"] += v; continue
        where = "Top quote bar" if "-top-" in k else "Menu pages" if "-menu-" in k else "Bottom quote box"
        name = k.replace("-top-", "-").replace("-menu-", "-").replace("-unpaid", "").replace("quotes-interest", "moving quotes guide")
        merged[name] = merged.get(name, 0) + v; pos[where] += v
    merged = dict(sorted(merged.items(), key=lambda kv: -kv[1])); pos = {k: v for k, v in pos.items() if raw}
    has_income = bool(D(ck.get("paid_by_partner")) or D(ck.get("forms_by_partner")))
    keys = list(D(ck.get("paid_by_partner"))) + list(D(ck.get("forms_by_partner")))
    all_test = bool(keys) and all(k.endswith("-unpaid") or k.endswith("-interest") for k in keys)
    test_note = ('<p style="font-size:14px;color:#666">These are test links: nobody pays for them yet. They are plain links to companies we may apply to as partners; "moving quotes guide" counts people who clicked through to our how-to-get-quotes guide. They show how many visitors want a quote, which is what a partner will ask about.</p>' if all_test else "")
    money_html = f"""<h3 style="color:{GREEN};margin:20px 0 4px">💰 Money watch</h3>
<p style="font-size:15px">Last 15 days: <b>{S('paid', True):,}</b> clicks on income links and <b>{S('forms', True):,}</b> income forms sent. Since launch: <b>{S('paid'):,}</b> clicks and <b>{S('forms'):,}</b> forms.
That is {rate15} income-link clicks per 100 real page views in the last 15 days ({rateT} since launch). All clicks out to other sites: {S('out', True):,} in 15 days, {S('out'):,} since launch.</p>
{'' if has_income else '<p style="font-size:14px;color:#666">No clicks on the quote links yet. They went on the site on November 30, 2026 as unpaid test links; clicks land here, split by link and by page.</p>'}
{test_note}
{money}
<table width="100%" style="border-collapse:collapse;font-size:14px"><tr valign="top">
<td width="50%" style="padding-right:8px"><b>Income-link clicks by partner</b><ul style="margin:4px 0;padding-left:18px">{lst2(merged, 'none yet')}</ul><b>Which spot on the page gets the clicks</b><ul style="margin:4px 0;padding-left:18px">{lst(pos, 'none yet')}</ul><b>Forms sent by partner</b><ul style="margin:4px 0;padding-left:18px">{lst(ck.get('forms_by_partner'), 'none yet')}</ul></td>
<td width="50%"><b>Pages earning the most income clicks</b><ul style="margin:4px 0;padding-left:18px">{lst(ck.get('paid_by_page'), 'none yet')}</ul><b>Where other clicks out go</b><ul style="margin:4px 0;padding-left:18px">{lst(ck.get('top_hosts'), 'none yet')}</ul></td></tr></table>"""
    sections += f"""<h2 style="color:{BLUE};margin:26px 0 6px">{emoji} {nice}</h2>
<p style="font-size:15px">{n_pages:,} pages live. Last 15 days: <b>{S('pu', True):,}</b> real visitors and <b>{S('pv', True):,}</b> real page views (with bots: {S('visitors', True):,} visitors, {S('views', True):,} page views).
Since launch: <b>{S('pu'):,}</b> real visitors and <b>{S('pv'):,}</b> real page views (with bots: {S('visitors'):,} and {S('views'):,}).</p>
{img or '<p style="font-size:15px;color:#666">No visits recorded yet.</p>'}{src}
{money_html}
<p style="font-size:15px;margin-bottom:2px"><b>Most-viewed pages, last 7 days (incl. bots):</b></p><ul style="font-size:14px;line-height:1.5;margin-top:4px">{top_html}</ul>"""
    text.append(f"{nice}: {S('pu', True)} real visitors / {S('pv', True)} real page views in 15 days (with bots {S('visitors', True)} / {S('views', True)}); since launch {S('pu')} real visitors (with bots {S('visitors')}); clicks out {S('out', True)}, income-link clicks {S('paid', True)}, income forms sent {S('forms', True)}; real visitors from Google {g15} and Bing {b15} in 15 days.")

comb_html, _ = charts("all", "All live sites", combined) if len([1 for _, _, ds, _ in ALL if ds in LIVE]) > 1 else ("", [])
cheer = []
if TOT["pu15"]: cheer.append(f"<b>{TOT['pu15']:,}</b> real people used your sites in the last 15 days, and <b>{TOT['s15']:,}</b> of their visits came from a search engine.")
else: cheer.append("No real visitors were recorded in the last 15 days. That is normal for brand-new sites: search engines take weeks to start sending people.")
if best: cheer.append(f"Busiest day so far: <b>{dt.date.fromisoformat(best[0]).strftime('%B %-d')}</b> on {best[2]}, with <b>{best[1]:,}</b> real visitors.")
cheer.append(f"<b>{sum(pages_built(ds) for _, _, ds, _ in ALL if ds in LIVE):,}</b> pages are live, every fact tied to a public record, and the data refreshes itself with your laptop off.")
if not (TOT["paid"] or TOT["forms"]): cheer.append("No income yet: the quote links on the sites are unpaid test links, and nobody has clicked one so far. Money watch below counts every click.")
else: cheer.append(f"Money watch: <b>{TOT['paid15']:,}</b> clicks on income links and <b>{TOT['forms15']:,}</b> income forms sent in the last 15 days ({TOT['paid']:,} and {TOT['forms']:,} since launch).")
period_label = f"{(period_start + dt.timedelta(days=1)).strftime('%B %-d')} to {today.strftime('%B %-d, %Y')}"
html = f"""<!DOCTYPE html><html><body style="margin:0;background:#eef5ff;font-family:Helvetica,Arial,sans-serif;color:#222">
<div style="max-width:640px;margin:0 auto;background:#ffffff">
<div style="background:linear-gradient(135deg,#1f4e8c,#ff8a3d);background-color:#1f4e8c;color:#fff;padding:28px 24px;text-align:center">
<div style="font-size:40px">🚚 📦 🐶 🐱</div>
<h1 style="margin:8px 0 4px;font-size:26px">Your database sites: the scoreboard</h1>
<div style="font-size:15px;opacity:.95">Traffic report · {period_label}</div></div>
<div style="padding:18px 20px">
<table width="100%" style="border-collapse:collapse"><tr>{card(TOT['pu15'], "real visitors (15 days)", PURPLE)}{card(TOT['pv15'], "real page views (15 days)", ORANGE)}{card(TOT['pu'], "real visitors since launch", BLUE)}</tr>
<tr>{card(TOT.get('g15', 0), "real visitors from Google (15 days)", "#4285f4")}{card(TOT.get('b15', 0), "real visitors from Bing (15 days)", "#008373")}{card(TOT['s15'], "real visits from all search (15 days)", GOLD)}</tr>
<tr>{card(TOT['u15'], "visitors incl. bots (15 days)", GRAY)}{card(TOT['paid15'], "income-link clicks (15 days)", GREEN)}{card(TOT['forms15'], "income forms sent (15 days)", PINK)}</tr></table>
<h2 style="color:{BLUE};margin:22px 0 6px">🎉 The short version</h2>
<ul style="font-size:15px;line-height:1.55;padding-left:20px">{''.join(f'<li>{c}</li>' for c in cheer)}</ul>
{('<h2 style="color:' + BLUE + ';margin:26px 0 6px">📈 All live sites together</h2>' + comb_html) if comb_html else ''}
{sections}
{('<h2 style="color:' + BLUE + ';margin:26px 0 6px">🛠️ Still in the workshop</h2><ul style="font-size:15px;line-height:1.55;padding-left:20px">' + ''.join(f'<li>{x}</li>' for x in notlive) + '</ul>') if notlive else ''}
<p style="font-size:12px;color:#888;margin-top:26px">Real people = visitors who scrolled, clicked, tapped or typed. Totals with bots include automated programs. Counts come from the sites' own cookie-free counter; no personal details are stored. Numbers are exact. Days are Denver time.</p>
</div></div></body></html>"""
open(os.path.join(OUT, "email.html"), "w").write(html)
# ---- PDF to keep: same page with the charts as local files, printed by headless Chrome
page = html
for i, p in enumerate(imgs): page = page.replace(f'"cid:att{i}"', f'"{os.path.basename(p)}"')
ph = os.path.abspath(os.path.join(OUT, "report_print.html")); open(ph, "w").write(page)
pdf = os.path.abspath(os.path.join(OUT, f"Database-sites-report-{today.isoformat()}.pdf"))
for exe in ("google-chrome", "chromium", "chromium-browser"):
    if shutil.which(exe):
        subprocess.run([exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", "file://" + ph], capture_output=True, timeout=180); break
subject = f"🚚🐾 Database sites report: {TOT['pu15']:,} real visitors in 15 days ({period_label})"
json.dump({"subject": subject, "text": "Database sites traffic report, " + period_label + "\n" + "\n".join(text) + ("\nNot launched yet: " + "; ".join(re.sub('<[^>]+>', '', x) for x in notlive) if notlive else ""),
           "images": imgs, "pdf": pdf if os.path.exists(pdf) else None}, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print(subject); print("images:", len(imgs), "pdf:", os.path.exists(pdf))
