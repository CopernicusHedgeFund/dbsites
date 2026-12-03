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
@keyframes a-drift{0%,100%{transform:translateX(0)}50%{transform:translateX(18px)}}
@keyframes a-pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes a-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes a-beat{0%,100%{transform:scale(1)}15%{transform:scale(1.2)}30%{transform:scale(1)}45%{transform:scale(1.12)}60%{transform:scale(1)}}
@keyframes a-sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(7deg)}}
@keyframes a-blink{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes a-road{from{stroke-dashoffset:0}to{stroke-dashoffset:80}}
.a-drift{animation:a-drift 9s ease-in-out infinite}.a-pulse{animation:a-pulse 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.a-bob{animation:a-bob 1.1s ease-in-out infinite}.a-beat{animation:a-beat 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.a-sway{animation:a-sway 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:0% 100%}.a-blink{animation:a-blink 3s ease-in-out infinite}
.a-road{stroke-dasharray:46 34;animation:a-road 1.1s linear infinite}
.cta{border:2px solid var(--a);border-radius:16px;padding:6px 20px 12px;margin:30px 0 18px;background:#fbfdff}.cta h2{margin-top:14px}.cta .btn{margin:4px 8px 4px 0}.lookup{margin:18px 0 6px}.lookup label{display:block;font-size:1.15rem;margin-bottom:6px}.lookup input{width:100%;box-sizing:border-box;font:inherit;font-size:1.05rem;padding:12px 14px;border:2px solid var(--a);border-radius:12px}.lookup ul{list-style:none;margin:6px 0 0;padding:0}.lookup li{padding:8px 4px;border-bottom:1px solid #e3e6ea}.lookup li span{color:#5b6570;font-size:.92rem}.lookup li.nh{border-bottom:0;padding-top:14px}.lookup li.nn{color:#5b6570;font-size:.88rem}.ctatop{padding:12px 16px;margin:16px 0 22px;border-width:2px;background:#fffdf5}.ctatop b{display:block;margin:0 0 6px;font-size:1.05rem}.ctatop .btn{padding:8px 14px;font-size:.95rem}.ctatop .src{display:block;margin-top:6px}
.tile svg{transition:transform .2s}.tile:hover svg{transform:scale(1.15) rotate(-6deg)}
@media(prefers-reduced-motion:reduce){.a-drift,.a-pulse,.a-bob,.a-beat,.a-sway,.a-blink,.a-road{animation:none}}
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
HERO_MOVE = f'''<svg viewBox="0 0 520 300" role="img" aria-label="Illustration of a moving truck by a house with stacked boxes under a smiling sun">
<g class="a-pulse"><circle cx="440" cy="62" r="34" fill="{YELLOW}"/><circle cx="428" cy="54" r="4" fill="#5b4a1e"/><circle cx="452" cy="54" r="4" fill="#5b4a1e"/><path d="M424 68c8 12 24 12 32 0" fill="none" stroke="#5b4a1e" stroke-width="4" stroke-linecap="round"/><circle cx="420" cy="66" r="4.500" fill="{ORANGE}" opacity=".45"/><circle cx="460" cy="66" r="4.500" fill="{ORANGE}" opacity=".45"/></g>
<g fill="#fff" class="a-drift"><ellipse cx="110" cy="52" rx="44" ry="15"/><ellipse cx="140" cy="42" rx="28" ry="15"/><ellipse cx="330" cy="88" rx="36" ry="12"/><ellipse cx="352" cy="80" rx="22" ry="12"/></g>
<path d="M0 262h520v38H0z" fill="#5b6570"/><path class="a-road" d="M0 281h520" stroke="{YELLOW}" stroke-width="4"/>
<path d="M0 252h520v12H0z" fill="#9bd3a7"/>
<g><path d="M24 150l66-52 66 52v104H24z" fill="#fff"/><path d="M12 154l78-62 78 62" fill="none" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="74" y="196" width="32" height="58" rx="3" fill="{NAVY}"/><circle cx="99" cy="227" r="2.600" fill="{YELLOW}"/><rect x="40" y="166" width="26" height="24" rx="2" fill="{SKY}" stroke="{NAVY}" stroke-width="3"/><rect x="114" y="166" width="26" height="24" rx="2" fill="{SKY}" stroke="{NAVY}" stroke-width="3"/>
<rect x="118" y="100" width="14" height="26" fill="#c96b4a"/></g>
<g><rect x="168" y="218" width="40" height="36" fill="#d9a066"/><path d="M168 228h40" stroke="#9c6b35" stroke-width="3"/><rect x="184" y="218" width="8" height="14" fill="#fff"/>
<rect x="176" y="188" width="30" height="30" fill="#e3b27c"/><path d="M176 197h30" stroke="#9c6b35" stroke-width="3"/><rect x="187" y="188" width="7" height="12" fill="#fff"/></g>
<g class="a-bob"><rect x="232" y="140" width="176" height="100" rx="10" fill="{NAVY}"/><rect x="246" y="156" width="148" height="46" rx="6" fill="#fff"/>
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


# ---------------- pet site artwork (original) ----------------
PG, PINKC = "#0b6e4f", "#ff7aa2"
ICON.update({
    "paw": f'<svg viewBox="0 0 40 40" aria-hidden="true"><ellipse cx="20" cy="26" rx="9" ry="7.500" fill="{ORANGE}"/><ellipse cx="9" cy="17" rx="3.600" ry="4.600" fill="{ORANGE}"/><ellipse cx="16" cy="10" rx="3.600" ry="4.800" fill="{ORANGE}"/><ellipse cx="24" cy="10" rx="3.600" ry="4.800" fill="{ORANGE}"/><ellipse cx="31" cy="17" rx="3.600" ry="4.600" fill="{ORANGE}"/></svg>',
    "calendar": f'<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="5" y="8" width="30" height="27" rx="4" fill="#fff" stroke="{PG}" stroke-width="2.400"/><rect x="5" y="8" width="30" height="9" rx="4" fill="{PG}"/><rect x="11" y="4" width="3" height="8" rx="1.500" fill="{ORANGE}"/><rect x="26" y="4" width="3" height="8" rx="1.500" fill="{ORANGE}"/><path d="M13 26l4 4 9-9" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "clock": f'<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="21" r="14" fill="#fff" stroke="{PG}" stroke-width="2.600"/><path d="M20 12v9l6 4" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/><rect x="17" y="2" width="6" height="4" rx="1.500" fill="{PG}"/></svg>',
    "heart": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 34S5 25 5 14.500C5 9 9 6 13 6c3 0 5.500 1.700 7 4 1.500-2.300 4-4 7-4 4 0 8 3 8 8.500C35 25 20 34 20 34z" fill="{PINKC}"/><path d="M11 19h5l2-4 3 8 2-4h6" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "scale": f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M20 6v26M12 34h16" stroke="{PG}" stroke-width="2.600" stroke-linecap="round"/><path d="M7 11h26" stroke="{PG}" stroke-width="2.600" stroke-linecap="round"/><path d="M7 11l-4 10a5 5 0 0010 0zM33 11l-4 10a5 5 0 0010 0z" fill="{YELLOW}" stroke="{PG}" stroke-width="1.600"/></svg>',
})
LOGO_PAW = f'<svg viewBox="0 0 40 30" aria-hidden="true"><ellipse cx="20" cy="20" rx="8" ry="6.500" fill="{ORANGE}"/><ellipse cx="9" cy="13" rx="3.200" ry="4" fill="{ORANGE}"/><ellipse cx="16" cy="6.500" rx="3.200" ry="4.200" fill="{ORANGE}"/><ellipse cx="24" cy="6.500" rx="3.200" ry="4.200" fill="{ORANGE}"/><ellipse cx="31" cy="13" rx="3.200" ry="4" fill="{ORANGE}"/></svg>'

# Home scene: a dog and a cat sitting side by side with a heart, a shield and a few paw prints. Drawn from basic shapes.
HERO_PET = f'''<svg viewBox="0 0 520 300" role="img" aria-label="Illustration of a happy dog and a cat sitting together">
<circle class="a-pulse" cx="452" cy="56" r="30" fill="{YELLOW}"/>
<g fill="#fff" class="a-drift"><ellipse cx="96" cy="50" rx="40" ry="14"/><ellipse cx="124" cy="40" rx="26" ry="14"/><ellipse cx="330" cy="70" rx="32" ry="11"/></g>
<path d="M0 262h520v38H0z" fill="#9bd3a7"/><ellipse cx="190" cy="264" rx="96" ry="10" fill="#7fc291"/><ellipse cx="372" cy="264" rx="74" ry="9" fill="#7fc291"/>
<g><path d="M132 262c-6-58 14-104 58-104s64 46 58 104z" fill="#d9a066"/><ellipse cx="190" cy="232" rx="30" ry="34" fill="#f3d9b5"/>
<path d="M138 96c-22 4-32 30-26 62 14 0 26-10 32-26z" fill="#9c6b35"/><path d="M242 96c22 4 32 30 26 62-14 0-26-10-32-26z" fill="#9c6b35"/>
<ellipse cx="190" cy="122" rx="56" ry="50" fill="#d9a066"/><ellipse cx="190" cy="142" rx="30" ry="24" fill="#f3d9b5"/>
<circle cx="170" cy="112" r="6.500" fill="#222"/><circle cx="210" cy="112" r="6.500" fill="#222"/><circle cx="172" cy="110" r="2" fill="#fff"/><circle cx="212" cy="110" r="2" fill="#fff"/>
<ellipse cx="190" cy="132" rx="9" ry="6.500" fill="#222"/><path d="M176 146c6 10 22 10 28 0" fill="none" stroke="#222" stroke-width="3" stroke-linecap="round"/><path class="a-bob" d="M184 152c0 12 12 12 12 0z" fill="{PINKC}"/>
<rect x="150" y="166" width="80" height="12" rx="6" fill="{PG}"/><circle cx="190" cy="184" r="8" fill="{YELLOW}"/>
<ellipse cx="160" cy="262" rx="18" ry="9" fill="#c98f52"/><ellipse cx="220" cy="262" rx="18" ry="9" fill="#c98f52"/></g>
<g><path class="a-sway" d="M420 262c22-10 40-36 30-66" fill="none" stroke="#8a8f98" stroke-width="13" stroke-linecap="round"/>
<path d="M326 262c-6-50 10-88 46-88s52 38 46 88z" fill="#8a8f98"/><ellipse cx="372" cy="236" rx="22" ry="28" fill="#eef0f2"/>
<path d="M334 110l6 34 26-16z" fill="#8a8f98"/><path d="M410 110l-6 34-26-16z" fill="#8a8f98"/><path d="M340 120l3 16 12-8z" fill="{PINKC}"/><path d="M404 120l-3 16-12-8z" fill="{PINKC}"/>
<ellipse cx="372" cy="152" rx="42" ry="36" fill="#8a8f98"/><ellipse cx="372" cy="166" rx="20" ry="14" fill="#eef0f2"/>
<ellipse cx="356" cy="146" rx="6" ry="7.500" fill="#2e9e6b"/><ellipse cx="388" cy="146" rx="6" ry="7.500" fill="#2e9e6b"/><ellipse cx="356" cy="146" rx="2" ry="6" fill="#222"/><ellipse cx="388" cy="146" rx="2" ry="6" fill="#222"/>
<path d="M368 160h8l-4 5z" fill="{PINKC}"/><path d="M372 165c-4 6-10 5-12 2M372 165c4 6 10 5 12 2" fill="none" stroke="#222" stroke-width="2" stroke-linecap="round"/>
<path d="M340 160l-22-4M340 166l-22 4M404 160l22-4M404 166l22 4" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
<ellipse cx="354" cy="262" rx="14" ry="7" fill="#777c85"/><ellipse cx="390" cy="262" rx="14" ry="7" fill="#777c85"/></g>
<path class="a-beat" d="M282 86s-22-13-22-28c0-8 6-13 12-13 4 0 8 2 10 6 2-4 6-6 10-6 6 0 12 5 12 13 0 15-22 28-22 28z" fill="{PINKC}"/>
<g transform="translate(456 150)"><path d="M0-34l26 10v18c0 18-12 30-26 36-14-6-26-18-26-36v-18z" fill="{PG}"/><path d="M-12 0l9 9 16-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>
<g fill="#cfe8d6" class="a-blink"><ellipse cx="52" cy="232" rx="7" ry="6"/><ellipse cx="44" cy="222" rx="3" ry="3.600"/><ellipse cx="52" cy="218" rx="3" ry="3.600"/><ellipse cx="60" cy="222" rx="3" ry="3.600"/>
<ellipse cx="84" cy="200" rx="6" ry="5"/><ellipse cx="77" cy="192" rx="2.600" ry="3"/><ellipse cx="84" cy="188" rx="2.600" ry="3"/><ellipse cx="91" cy="192" rx="2.600" ry="3"/></g>
</svg>'''


def _cat_only():
    a = HERO_PET.index('<g><path class="a-sway" d="M420 262'); b = HERO_PET.index('<path class="a-beat" d="M282 86')
    cat = HERO_PET[a:b]
    return (f'<svg viewBox="0 0 520 300" role="img" aria-label="Illustration of a cat sitting beside a ball of yarn">'
            f'<circle class="a-pulse" cx="452" cy="56" r="30" fill="{YELLOW}"/><g fill="#fff" class="a-drift"><ellipse cx="96" cy="50" rx="40" ry="14"/><ellipse cx="124" cy="40" rx="26" ry="14"/></g>'
            f'<path d="M0 262h520v38H0z" fill="#e3d4ee"/><ellipse cx="262" cy="264" rx="90" ry="10" fill="#cdb6df"/>'
            f'<g transform="translate(-110 0)">{cat}</g>'
            f'<g class="a-bob"><circle cx="410" cy="236" r="28" fill="{PINKC}"/><path d="M388 226c14-10 32-10 44 0M384 238c18-8 36-8 52 0M390 250c12-6 28-6 40 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M432 256c20 10 40 4 56 12" fill="none" stroke="{PINKC}" stroke-width="4" stroke-linecap="round"/></g>'
            f'<path class="a-beat" d="M150 100s-18-11-18-23c0-7 5-11 10-11 3 0 6 2 8 5 2-3 5-5 8-5 5 0 10 4 10 11 0 12-18 23-18 23z" fill="{PINKC}"/>'
            f'<g transform="translate(96 190) scale(.8)"><path d="M0-34l26 10v18c0 18-12 30-26 36-14-6-26-18-26-36v-18z" fill="#7a3e9d"/><path d="M-12 0l9 9 16-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')
HERO_CAT = _cat_only()
