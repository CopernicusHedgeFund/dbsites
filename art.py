"""Original inline SVG artwork and small data graphics. Drawn for these sites; nothing here is copied from elsewhere.
Every number shown in a graphic is the same exact figure that appears in the page's fact table."""
from html import escape as esc

ORANGE, YELLOW, SKY, NAVY, GREEN = "#ff8a3d", "#ffd166", "#dff0ff", "#1f4e8c", "#2e9e6b"

CSS = """
.hero{background:linear-gradient(135deg,#dff0ff 0%,#fff4dc 100%);border-radius:18px;margin-top:22px;padding:26px 28px 0;display:grid;grid-template-columns:1.1fr 1fr;gap:10px;align-items:end;overflow:hidden}
.hero h1{margin-top:6px}.hero .lede{margin-bottom:24px}.hero svg{width:100%;height:auto;display:block}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:18px 0;padding:0;list-style:none}
.tile{border-radius:14px;padding:14px 16px;background:#f3f8ff;display:flex;gap:12px;align-items:center}
.tile:nth-child(4n+2){background:#fff4e6}.tile:nth-child(4n+3){background:#eaf8f0}.tile:nth-child(4n+4){background:#fff9db}
.tile svg{width:40px;height:40px;flex:none}.tile b{display:block;font-size:24px;line-height:1.1}.tile span{display:block;font-size:13px;line-height:1.3;color:#4a5560;margin-top:3px}
.badge{display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:5px 12px;font-size:14px;font-weight:700;margin:0 8px 8px 0}
.badge svg{width:16px;height:16px}.b-blue{background:#dff0ff;color:#174a86}.b-green{background:#dcf5e7;color:#17663f}.b-amber{background:#fff0c9;color:#7a5200}.b-grey{background:#eef0f2;color:#48525c}.b-red{background:#fde2de;color:#8f2416}
.chart{margin:14px 0 6px;font-size:14px}.chart .row{display:grid;grid-template-columns:minmax(110px,38%) 1fr;gap:10px;align-items:center;margin:6px 0}
.chart .nm{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.chart .bar{height:20px;border-radius:6px;background:var(--a);min-width:4px;display:inline-block;vertical-align:middle}
.chart .row:nth-child(even) .bar{background:#ff8a3d}.chart .v{margin-left:8px;font-weight:700}.chart .me .bar{background:#2e9e6b}
.stabbr{display:flex;width:44px;height:44px;border-radius:12px;align-items:center;justify-content:center;font-weight:800;color:#fff;background:var(--a);margin-bottom:8px;font-size:16px}
.cards li:nth-child(3n+2) .stabbr{background:#ff8a3d}.cards li:nth-child(3n+3) .stabbr{background:#2e9e6b}
.cards li{transition:transform .12s,box-shadow .12s}.cards li:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(31,78,140,.12)}
.logo svg{width:30px;height:22px;vertical-align:-3px;margin-right:7px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:16px 0;padding:0;list-style:none}
.steps li{border:2px dashed #cfe0f5;border-radius:14px;padding:16px}.steps svg{width:54px;height:54px}.steps b{display:block;margin:6px 0 2px}
@media(max-width:700px){.hero{grid-template-columns:1fr;padding:20px 18px 0}}
"""

# ---------- icons (viewBox 0 0 40 40) ----------
ICON = {
    "truck": f'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="2" y="10" width="22" height="16" rx="3" fill="{NAVY}"/><path d="M24 15h7l6 6v5H24z" fill="{ORANGE}"/><rect x="27" y="17" width="5" height="4" rx="1" fill="#fff"/><circle cx="10" cy="29" r="4" fill="#222"/><circle cx="10" cy="29" r="1.6" fill="#fff"/><circle cx="30" cy="29" r="4" fill="#222"/><circle cx="30" cy="29" r="1.6" fill="#fff"/></svg>',
    "driver": f'<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="13" r="7" fill="{YELLOW}"/><path d="M12 11a8 8 0 0116 0z" fill="{ORANGE}"/><rect x="11" y="10" width="18" height="2.4" rx="1.2" fill="{ORANGE}"/><path d="M6 36c0-9 6-13 14-13s14 4 14 13z" fill="{NAVY}"/></svg>',
    "box": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M5 13l15-7 15 7v15l-15 7-15-7z" fill="#d9a066"/><path d="M5 13l15 7 15-7" fill="none" stroke="#9c6b35" stroke-width="2"/><path d="M20 20v15" stroke="#9c6b35" stroke-width="2"/><path d="M12 9.700l15 7v5" fill="none" stroke="#fff" stroke-width="2.5"/></svg>',
    "map": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M4 9l10-4 12 4 10-4v26l-10 4-12-4-10 4z" fill="#bfe3c9"/><path d="M14 5v26M26 9v26" stroke="#fff" stroke-width="2"/><path d="M20 10a5 5 0 015 5c0 4-5 9-5 9s-5-5-5-9a5 5 0 015-5z" fill="{ORANGE}"/><circle cx="20" cy="15" r="1.8" fill="#fff"/></svg>',
    "shield": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 4l13 5v9c0 9-6 15-13 18C13 33 7 27 7 18V9z" fill="{GREEN}"/><path d="M13 20l5 5 9-10" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "road": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M14 4h12l8 32H6z" fill="#5b6570"/><path d="M20 7v5M20 16v6M20 26v7" stroke="{YELLOW}" stroke-width="2.4"/></svg>',
    "doc": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M9 4h15l8 8v24H9z" fill="#fff" stroke="{NAVY}" stroke-width="2"/><path d="M24 4v8h8" fill="{SKY}" stroke="{NAVY}" stroke-width="2"/><path d="M14 19h13M14 24h13M14 29h8" stroke="{ORANGE}" stroke-width="2.4" stroke-linecap="round"/></svg>',
    "search": f'<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="17" cy="17" r="10" fill="{SKY}" stroke="{NAVY}" stroke-width="3"/><path d="M25 25l10 10" stroke="{ORANGE}" stroke-width="4.5" stroke-linecap="round"/></svg>',
}
SMALL = {
    "check": '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.500l3.200 3.200L13 4.800" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "dot": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="4" fill="currentColor"/></svg>',
}

LOGO_TRUCK = f'<svg viewBox="0 0 40 30" aria-hidden="true"><rect x="1" y="4" width="23" height="17" rx="3" fill="{NAVY}"/><path d="M24 9h7l7 7v5H24z" fill="{ORANGE}"/><rect x="27" y="11" width="5" height="4" rx="1" fill="#fff"/><circle cx="9" cy="24" r="4.500" fill="#222"/><circle cx="9" cy="24" r="1.700" fill="#fff"/><circle cx="31" cy="24" r="4.500" fill="#222"/><circle cx="31" cy="24" r="1.700" fill="#fff"/></svg>'

# Home-page scene: a moving truck on a road, a house, stacked boxes, a plant, sun and clouds.
HERO_MOVE = f'''<svg viewBox="0 0 520 300" role="img" aria-label="Illustration of a moving truck parked by a house with stacked boxes">
<circle cx="440" cy="62" r="34" fill="{YELLOW}"/>
<g fill="#fff"><ellipse cx="110" cy="52" rx="44" ry="15"/><ellipse cx="140" cy="42" rx="28" ry="15"/><ellipse cx="330" cy="88" rx="36" ry="12"/><ellipse cx="352" cy="80" rx="22" ry="12"/></g>
<path d="M0 262h520v38H0z" fill="#5b6570"/><path d="M10 281h46M90 281h46M170 281h46M250 281h46M330 281h46M410 281h46M490 281h30" stroke="{YELLOW}" stroke-width="4"/>
<path d="M0 252h520v12H0z" fill="#9bd3a7"/>
<g><path d="M24 150l66-52 66 52v104H24z" fill="#fff"/><path d="M12 154l78-62 78 62" fill="none" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="74" y="196" width="32" height="58" rx="3" fill="{NAVY}"/><circle cx="99" cy="227" r="2.600" fill="{YELLOW}"/><rect x="40" y="166" width="26" height="24" rx="2" fill="{SKY}" stroke="{NAVY}" stroke-width="3"/><rect x="114" y="166" width="26" height="24" rx="2" fill="{SKY}" stroke="{NAVY}" stroke-width="3"/>
<rect x="118" y="100" width="14" height="26" fill="#c96b4a"/></g>
<g><rect x="168" y="218" width="40" height="36" fill="#d9a066"/><path d="M168 228h40" stroke="#9c6b35" stroke-width="3"/><rect x="184" y="218" width="8" height="14" fill="#fff"/>
<rect x="176" y="188" width="30" height="30" fill="#e3b27c"/><path d="M176 197h30" stroke="#9c6b35" stroke-width="3"/><rect x="187" y="188" width="7" height="12" fill="#fff"/></g>
<g><rect x="232" y="140" width="176" height="100" rx="10" fill="{NAVY}"/><rect x="246" y="156" width="148" height="46" rx="6" fill="#fff"/>
<g fill="{ORANGE}"><rect x="258" y="170" width="26" height="20" rx="2"/><rect x="290" y="164" width="30" height="26" rx="2"/><rect x="326" y="172" width="22" height="18" rx="2"/></g><path d="M354 190c0-14 8-22 16-24-2 8 2 12 8 14-6 2-10 6-10 10z" fill="{GREEN}"/><rect x="360" y="188" width="18" height="8" rx="2" fill="#c96b4a"/>
<path d="M408 170h46l44 40v30h-90z" fill="{ORANGE}"/><path d="M420 180h30l28 26h-58z" fill="{SKY}" stroke="#fff" stroke-width="3"/><rect x="482" y="218" width="14" height="8" rx="3" fill="{YELLOW}"/>
<rect x="226" y="236" width="278" height="10" rx="5" fill="#16365f"/>
<g><circle cx="282" cy="250" r="22" fill="#222"/><circle cx="282" cy="250" r="9" fill="#fff"/><circle cx="446" cy="250" r="22" fill="#222"/><circle cx="446" cy="250" r="9" fill="#fff"/></g></g>
</svg>'''


def tile(icon, value, label):
    return f'<li class="tile">{ICON[icon]}<div><b>{esc(str(value))}</b><span>{esc(label)}</span></div></li>'


def tiles(items):
    return '<ul class="tiles">' + "".join(tile(*i) for i in items) + "</ul>"


def badge(kind, text, mark="check"):
    return f'<span class="badge b-{kind}">{SMALL[mark]}{esc(text)}</span>'


def bars(rows, unit):
    """rows: [(name, exact_number, is_highlight)]. Bar width is the number's share of the largest number."""
    top = max(v for _, v, _ in rows) or 1
    out = ""
    for name, v, me in rows:
        out += (f'<div class="row{" me" if me else ""}"><div class="nm">{esc(name)}</div><div><span class="bar" style="width:{max(1.0, v / top * 78):.1f}%"></span>'
                f'<span class="v">{v:g}</span></div></div>')
    return f'<div class="chart" role="img" aria-label="Bar chart of {esc(unit)}">{out}</div>'
