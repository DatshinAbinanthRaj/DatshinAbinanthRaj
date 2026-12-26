"""Generate Datshin's GitHub profile assets (original artwork, procedural SVG).

Outputs to ../datshinabinanthraj/assets/:
  banner-dark.svg, banner-light.svg   animated header (CSS keyframes, no JS)
  card-*.svg                          project cards (static)
  building.svg                        "currently building" strip
Design: Nordic navy + arctic cyan, engineering drawing that becomes an evaluation network.
"""
import os, base64

OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)
FONT = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": dict(bg1="#0A1222", bg2="#0F1D36", grid="#1C2D4A", major="#24395C", line="#7FA6D6",
                 bar="#5FD4E8", node="#5FD4E8", text="#EEF3FA", sub="#A9BBD3", accent="#5FD4E8",
                 dim="#5A7598", pulse="#B8F3FF", ok="#4FD1A5"),
    "light": dict(bg1="#F7FAFD", bg2="#EAF1F8", grid="#DCE6F1", major="#C9D7E7", line="#3E6A9E",
                  bar="#0B86A6", node="#0B86A6", text="#0B1F3A", sub="#41597A", accent="#0B86A6",
                  dim="#8AA1BD", pulse="#0B86A6", ok="#13946B"),
}


def banner(theme):
    t = THEMES[theme]
    W, H = 1600, 400
    s = []
    a = s.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
      f'aria-labelledby="ttl desc">')
    a('<title id="ttl">Datshin Abinanth Raj — AI Evaluation, Intelligent Systems, Engineering</title>')
    a('<desc id="desc">A reinforced concrete beam drawing is traced on an engineering grid; its bar '
      'intersections become data points that feed a small evaluation network ending in a validated output.</desc>')
    a(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<radialGradient id="glow" cx="0.78" cy="0.5" r="0.45"><stop offset="0" stop-color="{t['accent']}" stop-opacity="{0.10 if theme=='dark' else 0.07}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></radialGradient>
<pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t['grid']}" stroke-width="0.6"/></pattern>
<pattern id="g2" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="{t['major']}" stroke-width="0.9"/></pattern>
</defs>
<style>
.grid{{animation:fade 1.6s ease-out both}}
.draw{{stroke-dasharray:var(--l);stroke-dashoffset:0;animation:draw 1.4s cubic-bezier(.6,0,.3,1) both}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .5s cubic-bezier(.3,1.6,.5,1) both}}
.in{{animation:fade 1s ease-out both}}
.up{{animation:up 1.1s cubic-bezier(.2,.8,.2,1) both}}
.pulse{{stroke-dasharray:10 600;animation:travel 3.6s linear infinite}}
.breath{{transform-box:fill-box;transform-origin:center;animation:breath 3.6s ease-in-out infinite}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes draw{{from{{stroke-dashoffset:var(--l)}}to{{stroke-dashoffset:0}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:scale(1)}}}}
@keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes travel{{from{{stroke-dashoffset:610}}to{{stroke-dashoffset:0}}}}
@keyframes breath{{0%,100%{{opacity:.35;transform:scale(1)}}50%{{opacity:.9;transform:scale(1.25)}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.pulse{{display:none}}}}
</style>''')
    a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    a(f'<g class="grid"><rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/></g>')
    a(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

    # --- Scene 2: beam elevation (original drawing) ---
    x0, x1, yt, yb = 700, 1200, 120, 270
    top_bar, bot_bar = 142, 248
    st = [x0 + 30 + i * 55 for i in range(9)]  # stirrups
    d = 0.9  # base delay

    def path(dstr, length, delay, stroke, w, extra=""):
        a(f'<path class="draw" d="{dstr}" fill="none" stroke="{stroke}" stroke-width="{w}" '
          f'style="--l:{length};animation-delay:{delay:.2f}s" {extra}/>')

    # concrete outline
    path(f"M{x0} {yt}H{x1}V{yb}H{x0}Z", 2 * (x1 - x0) + 2 * (yb - yt), d, t['line'], 1.6)
    # supports (triangles)
    for sx in (x0 + 18, x1 - 18):
        path(f"M{sx} {yb}l-14 22h28z", 80, d + 0.6, t['line'], 1.2)
    # main bars with end hooks
    path(f"M{x0+14} {top_bar+16}V{top_bar}H{x1-14}V{top_bar+16}", (x1 - x0 - 28) + 32, d + 0.9, t['bar'], 2.4, 'stroke-linecap="round"')
    path(f"M{x0+14} {bot_bar-16}V{bot_bar}H{x1-14}V{bot_bar-16}", (x1 - x0 - 28) + 32, d + 1.1, t['bar'], 2.4, 'stroke-linecap="round"')
    # stirrups
    for i, x in enumerate(st):
        path(f"M{x} {top_bar-6}V{bot_bar+6}", bot_bar - top_bar + 12, d + 1.5 + i * 0.07, t['line'], 1.1)
    # dimension line
    yd = 320
    path(f"M{x0} {yd}H{x1}", x1 - x0, d + 1.9, t['dim'], 1)
    for xx in (x0, x1):
        path(f"M{xx-6} {yd+6}L{xx+6} {yd-6}M{xx} {yd-12}V{yd+8}", 40, d + 2.1, t['dim'], 1)
    a(f'<text class="in" x="{(x0+x1)//2}" y="{yd-8}" text-anchor="middle" font-family="{MONO}" font-size="12" '
      f'fill="{t["dim"]}" style="animation-delay:{d+2.2:.2f}s">BEAM ELEVATION · REINFORCEMENT CHECK</text>')
    # section marker
    a(f'<g class="in" style="animation-delay:{d+2.2:.2f}s"><circle cx="{x0-34}" cy="{(yt+yb)//2}" r="13" fill="none" stroke="{t["dim"]}"/>'
      f'<text x="{x0-34}" y="{(yt+yb)//2+4}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["dim"]}">A</text></g>')

    # --- Scene 3: intersections become data points ---
    pick = [st[6], st[7], st[8]]
    nodes_in = [(x, top_bar) for x in pick] + [(x, bot_bar) for x in pick]
    for i, (x, y) in enumerate(nodes_in):
        a(f'<circle class="pop" cx="{x}" cy="{y}" r="5" fill="{t["node"]}" style="animation-delay:{d+2.6+i*0.08:.2f}s"/>')
    # quieter dots on the other intersections
    for x in st[:6]:
        for y in (top_bar, bot_bar):
            a(f'<circle class="pop" cx="{x}" cy="{y}" r="2.2" fill="{t["node"]}" opacity=".55" style="animation-delay:{d+2.5:.2f}s"/>')

    # --- Scene 4: evaluation network ---
    L1 = [(1310, y) for y in (110, 165, 220, 275)]
    L2 = [(1415, y) for y in (135, 195, 255)]
    OUT_ = (1510, 195)
    edges = []
    for p in nodes_in:
        for q in L1:
            edges.append((p, q))
    for p in L1:
        for q in L2:
            edges.append((p, q))
    for p in L2:
        edges.append((p, OUT_))

    def curve(p, q):
        mx = (p[0] + q[0]) / 2
        return f"M{p[0]} {p[1]}C{mx:.0f} {p[1]} {mx:.0f} {q[1]} {q[0]} {q[1]}"

    import math
    def clen(p, q):
        return int(math.hypot(q[0] - p[0], q[1] - p[1]) * 1.12) + 4

    for i, (p, q) in enumerate(edges):
        stage = 0 if p in nodes_in else (1 if p in L1 else 2)
        path(curve(p, q), clen(p, q), d + 3.0 + stage * 0.45 + (i % 6) * 0.03, t['line'], 0.8, 'opacity=".55"')
    for i, (x, y) in enumerate(L1):
        a(f'<circle class="pop" cx="{x}" cy="{y}" r="6" fill="{t["bg2"]}" stroke="{t["node"]}" stroke-width="1.6" style="animation-delay:{d+3.4+i*0.06:.2f}s"/>')
    for i, (x, y) in enumerate(L2):
        a(f'<circle class="pop" cx="{x}" cy="{y}" r="6" fill="{t["bg2"]}" stroke="{t["node"]}" stroke-width="1.6" style="animation-delay:{d+3.85+i*0.06:.2f}s"/>')
    ox, oy = OUT_
    a(f'<circle class="breath" cx="{ox}" cy="{oy}" r="20" fill="none" stroke="{t["ok"]}" stroke-width="1" style="animation-delay:{d+5:.2f}s"/>')
    a(f'<g class="pop" style="animation-delay:{d+4.3:.2f}s"><circle cx="{ox}" cy="{oy}" r="12" fill="{t["ok"]}"/>'
      f'<path d="M{ox-5} {oy}l3.5 3.8 6.5-7.4" fill="none" stroke="{t["bg1"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    a(f'<text class="in" x="{ox}" y="{oy+38}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1.5" '
      f'fill="{t["sub"]}" style="animation-delay:{d+4.6:.2f}s">VALIDATED</text>')
    a(f'<text class="in" x="1360" y="330" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1.5" '
      f'fill="{t["dim"]}" style="animation-delay:{d+4.6:.2f}s">HUMAN + MODEL REVIEW</text>')

    # --- Scene 5: pulses (loop) ---
    routes = [
        (nodes_in[0], L1[0], L2[0]), (nodes_in[4], L1[2], L2[1]), (nodes_in[2], L1[1], L2[1]),
        (nodes_in[5], L1[3], L2[2]), (nodes_in[1], L1[2], L2[0]),
    ]
    for i, (p, q, r) in enumerate(routes):
        dstr = curve(p, q) + curve(q, r)[curve(q, r).index("C"):] + curve(r, OUT_)[curve(r, OUT_).index("C"):]
        a(f'<path class="pulse" d="{dstr}" fill="none" stroke="{t["pulse"]}" stroke-width="2.2" stroke-linecap="round" '
          f'style="animation-delay:{d+5.2+i*0.72:.2f}s"/>')

    # --- Scene 6: identity ---
    td = d + 4.8
    a(f'<g font-family="{FONT}">')
    a(f'<text class="up" x="80" y="128" font-size="14" letter-spacing="4" fill="{t["accent"]}" style="animation-delay:{td:.2f}s">HELSINKI · FINLAND</text>')
    a(f'<text class="up" x="78" y="196" font-size="54" font-weight="650" letter-spacing="1.5" fill="{t["text"]}" style="animation-delay:{td+0.15:.2f}s">DATSHIN</text>')
    a(f'<text class="up" x="78" y="252" font-size="54" font-weight="300" letter-spacing="1.5" fill="{t["text"]}" style="animation-delay:{td+0.3:.2f}s">ABINANTH RAJ</text>')
    a(f'<rect class="up" x="80" y="276" width="56" height="3" rx="1.5" fill="{t["accent"]}" style="animation-delay:{td+0.45:.2f}s"/>')
    a(f'<text class="up" x="80" y="312" font-size="19" fill="{t["sub"]}" style="animation-delay:{td+0.55:.2f}s">AI Evaluation  •  Intelligent Systems  •  Engineering</text>')
    a('</g></svg>')
    return "\n".join(s)


# ---------------- project cards (hand-drawn paper style) ----------------
C = dict(bg1="#FFFFFF", bg2="#FBF7EE", grid="#E9E2D2", major="#C9C1AE", line="#3A4048", node="#1A9E6B",
         text="#1F2328", sub="#5B6168", accent="#1A9E6B", dim="#8B8F94", ok="#1A9E6B", pulse="#1A9E6B")
FONT64 = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "caveat-sub.woff2"), "rb").read()).decode()
HANDSTYLE = ('<style>@font-face{font-family:Caveat;src:url(data:font/woff2;base64,' + FONT64 + ') format("woff2");font-weight:600}</style>'
             '<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/>'
             '<feDisplacementMap in="SourceGraphic" scale="2.4"/></filter>')
HAND = "Caveat, 'Comic Sans MS', cursive"


def card(slug, label, title, line1, line2, stack, status, art):
    W, H = 800, 380
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}: {line1} {line2}">',
         f'''<defs>{HANDSTYLE}<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{C['grid']}"/></pattern></defs>
<rect width="{W}" height="{H}" rx="18" fill="{C['bg2']}"/><rect width="{W}" height="{H}" rx="18" fill="url(#g)"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="16" fill="none" stroke="{C['text']}" stroke-width="2.5" filter="url(#rough)"/>''',
         f'<g font-family="{FONT}">',
         f'<text x="44" y="62" font-family="{MONO}" font-size="14" letter-spacing="2.5" fill="{C["accent"]}">{label}</text>',
         f'<text x="44" y="118" font-family="{HAND}" font-weight="600" font-size="46" fill="{C["text"]}">{title}</text>']
    words, cur, lines = (line1 + " " + line2).split(), "", []
    for w_ in words:
        if len(cur + " " + w_) > 38:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    for j, ln in enumerate(lines[:4]):
        s.append(f'<text x="44" y="{158 + j*25}" font-size="17" fill="{C["sub"]}">{ln}</text>')
    x = 44
    for chip in stack:
        w = 16 + len(chip) * 8.6
        s.append(f'<rect x="{x}" y="272" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{C["major"]}"/>'
                 f'<text x="{x + w/2:.0f}" y="292" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{C["sub"]}">{chip}</text>')
        x += w + 10
    s.append(f'<circle cx="52" cy="338" r="5" fill="{C["ok"]}"/><text x="66" y="343" font-size="15" fill="{C["sub"]}">{status}</text>')
    s.append('</g>')
    s.append(f'<g transform="translate(72 20) scale(0.92)">{art}</g>')
    s.append('</svg>')
    with open(os.path.join(OUT, f"card-{slug}.svg"), "w") as f:
        f.write("\n".join(s))


L, N, OK, D = C['line'], C['node'], C['ok'], C['dim']

art_eval = f'''<g transform="translate(470 70)" font-family="{MONO}" font-size="13">
<rect width="290" height="240" rx="12" fill="{C['bg1']}" stroke="{C['major']}"/>
<text x="20" y="34" fill="{D}">RUBRIC</text>
''' + "".join(
    f'<rect x="20" y="{54+i*42}" width="{w}" height="10" rx="5" fill="{L}" opacity=".45"/>'
    f'<circle cx="252" cy="{59+i*42}" r="11" fill="{OK if ok else "none"}" stroke="{OK if ok else "#E08A7A"}" stroke-width="1.6"/>'
    + (f'<path d="M246 {59+i*42}l4 4 7-8" fill="none" stroke="{C["bg1"]}" stroke-width="2.2" stroke-linecap="round"/>' if ok
       else f'<path d="M247 {54+i*42}l10 10M257 {54+i*42}l-10 10" stroke="#D0644F" stroke-width="1.6"/>')
    for i, (w, ok) in enumerate([(170, 1), (140, 1), (190, 0), (120, 1)])) + '</g>'

art_hd = f'''<g transform="translate(480 62)" font-family="{MONO}" font-size="12">
<text x="0" y="12" fill="{D}">ANNOTATOR AGREEMENT</text>
''' + "".join(
    f'<rect x="{c*52}" y="{28+r*52}" width="46" height="46" rx="6" fill="{N}" opacity="{op}"/>'
    for r in range(4) for c in range(4)
    for op in [[.9, .55, .35, .6, .55, .9, .45, .3, .35, .45, .9, .5, .6, .3, .5, .9][r*4+c]]) + \
    f'<path d="M232 60h40M232 112h40M232 164h40M232 216h40" stroke="{L}" opacity=".5"/>' \
    f'<circle cx="280" cy="60" r="5" fill="{OK}"/><circle cx="280" cy="112" r="5" fill="{OK}"/><circle cx="280" cy="164" r="5" fill="#C98A1B"/><circle cx="280" cy="216" r="5" fill="{OK}"/></g>'

art_rebar = f'''<g transform="translate(470 80)" fill="none" font-family="{MONO}" font-size="12">
<path d="M30 40V180H250V40" stroke="{N}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M30 205H250M30 198v14M250 198v14" stroke="{D}"/>
<text x="140" y="228" text-anchor="middle" fill="{D}" stroke="none">SHAPE CODE · BS 8666</text>
<path d="M10 40v140M3 40h14M3 180h14" stroke="{D}"/>
<circle cx="250" cy="40" r="22" fill="{C['bg1']}" stroke="{OK}" stroke-width="2"/>
<path d="M240 40l7 7 13-14" stroke="{OK}" stroke-width="3" stroke-linecap="round"/>
<path d="M60 70h160M60 100h120M60 130h140" stroke="{L}" opacity=".35" stroke-dasharray="4 6"/></g>'''

art_fair = f'''<g transform="translate(490 60)" font-family="{MONO}" font-size="12">
<text x="0" y="12" fill="{D}">DEMOGRAPHIC PARITY RATIO</text>
<path d="M0 230H270" stroke="{C['major']}"/>
<rect x="30" y="{230-0.30*190:.0f}" width="70" height="{0.30*190:.0f}" rx="4" fill="#D0644F" opacity=".85"/>
<rect x="160" y="{230-0.97*190:.0f}" width="70" height="{0.97*190:.0f}" rx="4" fill="{OK}" opacity=".9"/>
<text x="65" y="{222-0.30*190:.0f}" text-anchor="middle" fill="{C['text']}">0.30</text>
<text x="195" y="{222-0.97*190:.0f}" text-anchor="middle" fill="{C['text']}">0.97</text>
<text x="65" y="252" text-anchor="middle" fill="{D}">BASELINE</text>
<text x="195" y="252" text-anchor="middle" fill="{D}">MITIGATED</text>
<path d="M0 {230-0.8*190:.0f}H270" stroke="{N}" stroke-dasharray="5 5" opacity=".7"/>
<text x="0" y="{224-0.8*190:.0f}" fill="{N}">0.8 rule</text></g>'''

import math
wave1 = " ".join(f"{x},{140+18*math.sin(x/9)+ 0:.1f}" for x in range(0, 271, 3))
wave2 = " ".join(f"{x},{200+16*math.sin(x/9+0.3):.1f}" for x in range(0, 271, 3))
art_pulse = f'''<g transform="translate(490 70)" font-family="{MONO}" font-size="12" fill="none">
<text x="0" y="12" fill="{D}" stroke="none">rPPG · FOREHEAD vs CHEEK</text>
<polyline points="{wave1}" stroke="{N}" stroke-width="2"/>
<polyline points="{wave2}" stroke="{L}" stroke-width="2" opacity=".7"/>
<path d="M0 250H270" stroke="{C['major']}"/>
<text x="0" y="272" fill="{D}" stroke="none">consistent pulse → likely real</text></g>'''

CARDS = [
    ("eval", "AI EVALUATION", "AI Evaluation Toolkit", "12 small, tested tools for checking model output:",
     "evidence spans, numeric answers, agreement, regression gates.", ["Python", "pytest", "JSON"],
     "Public · all 12 projects pass tests", art_eval),
    ("humandata", "HUMAN DATA OPERATIONS", "Human Data Intelligence", "Annotation QC dashboard, operations KPIs and",
     "multi-annotator agreement analysis on synthetic data.", ["Python", "pandas", "Streamlit", "Plotly"],
     "Public · 72 tests pass (projects 002, 005, 006)", art_hd),
    ("rebarqa", "ENGINEERING QA", "Rebar QA", "Human-in-the-loop rebar checking and an automated",
     "bar bending schedule validator (BS 8666 shape codes).", ["Python", "SQLite", "openpyxl"],
     "Public · 105 tests pass (projects 001, 004)", art_rebar),
    ("fairness", "RESPONSIBLE AI", "EU AI Act Fairness Audit", "Haaga-Helia team project: per-group audit of an",
     "income model with Fairlearn and two mitigations.", ["scikit-learn", "Fairlearn", "Jupyter"],
     "Public · results reproduced in notebook", art_fair),
    ("pulsetrace", "APPLIED ML", "PulseTrace", "Deepfake screening aid that compares blood-flow",
     "signals (rPPG) across facial regions.", ["Python", "OpenCV", "Streamlit"],
     "Public · 42 tests pass · synthetic benchmark only", art_pulse),
]
for c in CARDS:
    card(*c)


def building():
    W, H = 1600, 300
    rows = [
        ("AgentProof", "AI agent evaluation and reliability", "PRIVATE · IN DEVELOPMENT"),
        ("StructReview AI", "Structural drawing review assistant", "TESTING"),
        ("Expert Discovery AI", "Exploration and fairness in expert selection", "NOT YET PUBLIC"),
        ("EvalBench", "LLM evaluation and benchmarking framework", "PLANNED"),
    ]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="Currently building: ' + "; ".join(f"{a} ({c.lower()}): {b}" for a, b, c in rows) + '">',
         f'''<defs>{HANDSTYLE}<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{C['grid']}"/></pattern></defs>
<rect width="{W}" height="{H}" rx="18" fill="{C['bg2']}"/><rect width="{W}" height="{H}" rx="18" fill="url(#g)"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="16" fill="none" stroke="{C['text']}" stroke-width="2.5" filter="url(#rough)"/>
<text x="48" y="60" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{C['accent']}">CURRENTLY BUILDING</text>''']
    colw = (W - 96) / 4
    for i, (name, desc, st) in enumerate(rows):
        x = 48 + i * colw
        col = {"PLANNED": D, "TESTING": "#C98A1B"}.get(st, C['accent'])
        s.append(f'<rect x="{x}" y="92" width="{colw-24:.0f}" height="168" rx="12" fill="{C["bg1"]}" stroke="{C["text"]}" stroke-width="2" filter="url(#rough)"/>')
        s.append(f'<circle cx="{x+28}" cy="126" r="5" fill="{col}"/>'
                 f'<text x="{x+42}" y="131" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{col}">{st}</text>')
        s.append(f'<text x="{x+24}" y="182" font-family="{HAND}" font-size="38" font-weight="600" fill="{C["text"]}">{name}</text>')
        words, line, lines = desc.split(), "", []
        for w in words:
            if len(line + " " + w) > 30:
                lines.append(line); line = w
            else:
                line = (line + " " + w).strip()
        lines.append(line)
        for j, ln in enumerate(lines):
            s.append(f'<text x="{x+24}" y="{214+j*24}" font-family="{FONT}" font-size="17" fill="{C["sub"]}">{ln}</text>')
    s.append('</svg>')
    with open(os.path.join(OUT, "building.svg"), "w") as f:
        f.write("\n".join(s))


building()
for th in THEMES:
    with open(os.path.join(OUT, f"banner-{th}.svg"), "w") as f:
        f.write(banner(th))
print(sorted(os.listdir(OUT)))
