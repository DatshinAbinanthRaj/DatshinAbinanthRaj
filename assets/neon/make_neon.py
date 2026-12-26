"""Neon 'system' assets for Datshin's GitHub profile. Original SVG, CSS animation only.
No beam / structural drawings anywhere (owner's rule)."""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "neon"
os.makedirs(OUT, exist_ok=True)

BG, BG2 = "#0B0F1A", "#141327"
CY, PK, VI, YE, GR = "#36BCF7", "#FE428E", "#A78BFA", "#F8D847", "#3FE0A0"
TX, SUB, LINE = "#E6EDF3", "#8B98AE", "#26304A"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"

BASE_CSS = f"""
.glow{{filter:url(#glow)}}
.blink{{animation:blink 1.2s steps(2) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.scan{{animation:scan 4s linear infinite}}
@keyframes scan{{from{{transform:translateY(-10px)}}to{{transform:translateY(var(--h))}}}}
.slide{{animation:slide 3s linear infinite}}
@keyframes slide{{from{{transform:translateX(-50%)}}to{{transform:translateX(0)}}}}
.dash{{stroke-dasharray:6 10;animation:dash 1.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-32}}}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 8s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def defs(extra=""):
    return f"""<defs>
<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG2}"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width=".6"/></pattern>
{extra}</defs><style>{BASE_CSS}</style>"""


def frame(w, h, r=16):
    return (f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="{r}" fill="url(#grid)" opacity=".55"/>'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="{r-1}" fill="none" stroke="url(#rim)" stroke-width="2" class="glow" opacity=".9"/>'
            + "".join(f'<path d="{d}" stroke="{c}" stroke-width="3" fill="none"/>' for d, c in [
                (f"M14 40V14H40", CY), (f"M{w-40} 14H{w-14}V40", PK), (f"M14 {h-40}V{h-14}H40", VI), (f"M{w-40} {h-14}H{w-14}V{h-40}", CY)]))


def svg(name, w, h, body, label, extra_defs=""):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
                + defs(extra_defs) + body + "</svg>")


def robot(x, y, s=1.0):
    """Neon robot head with scanning visor (original)."""
    return f'''<g transform="translate({x} {y}) scale({s})">
<path d="M60 8v18" stroke="{CY}" stroke-width="3"/><circle cx="60" cy="6" r="6" fill="{PK}" class="pulse glow"/>
<rect x="10" y="26" width="100" height="78" rx="20" fill="{BG}" stroke="{CY}" stroke-width="3" class="glow"/>
<rect x="0" y="54" width="10" height="24" rx="3" fill="{VI}"/><rect x="110" y="54" width="10" height="24" rx="3" fill="{VI}"/>
<rect x="24" y="44" width="72" height="34" rx="12" fill="#06111F" stroke="{LINE}"/>
<g><circle cx="44" cy="61" r="7" fill="{CY}" class="glow"><animate attributeName="r" values="7;7;1;7;7" keyTimes="0;.45;.5;.55;1" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="76" cy="61" r="7" fill="{CY}" class="glow"><animate attributeName="r" values="7;7;1;7;7" keyTimes="0;.45;.5;.55;1" dur="4s" repeatCount="indefinite"/></circle></g>
<rect x="24" y="44" width="72" height="3" fill="{PK}" opacity=".7"><animate attributeName="y" values="44;75;44" dur="2.6s" repeatCount="indefinite"/></rect>
<path d="M40 90h40" stroke="{GR}" stroke-width="3" stroke-linecap="round" class="dash"/>
</g>'''


# ---------- 1. HUD control surface ----------
W, H = 1200, 330
rows = [("ROLE", "AI evaluation · human feedback · AI quality", CY),
        ("BASE", "Helsinki, Finland", VI),
        ("BACKGROUND", "10+ years structural CAD / BIM · technical QA", PK),
        ("BUILDING", "eval tools · human-data analytics · QA", GR),
        ("STATUS", "open to AI evaluation &amp; human data roles", YE)]
body = frame(W, H)
body += f'<rect x="0" y="0" width="{W}" height="2" fill="{CY}" opacity=".12" class="scan" style="--h:{H}px"/>'
body += robot(70, 92, 1.25)
body += f'<text x="70" y="70" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{SUB}">// START HERE</text>'
body += f'<text x="270" y="78" font-family="{MONO}" font-size="30" font-weight="700" fill="{TX}">datshin<tspan fill="{PK}">.</tspan>system</text>'
body += f'<rect x="545" y="56" width="14" height="26" fill="{CY}" class="blink"/>'
for i, (k, v, c) in enumerate(rows):
    y = 128 + i * 38
    body += (f'<circle cx="280" cy="{y-6}" r="5" fill="{c}" class="pulse glow" style="animation-delay:{i*.35}s"/>'
             f'<text x="298" y="{y}" font-family="{MONO}" font-size="16" fill="{c}">{k}</text>'
             f'<text x="470" y="{y}" font-family="{MONO}" font-size="16" fill="{TX}">{v}</text>')
# right side: signal meter (decorative bars, animated, no numbers)
for i in range(14):
    x = 1010 + (i % 7) * 22
    y = 120 + (i // 7) * 90
    body += (f'<rect x="{x}" y="{y}" width="12" height="60" rx="3" fill="{[CY,VI,PK][i%3]}" opacity=".85" '
             f'transform-origin="{x+6} {y+60}" style="transform-box:fill-box;transform-origin:bottom;animation:eq {1.2+(i%5)*.23}s ease-in-out {i*.11}s infinite alternate"/>')
body += "<style>@keyframes eq{from{transform:scaleY(.25)}to{transform:scaleY(1)}}</style>"
body += f'<text x="1010" y="300" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{SUB}">EVAL SIGNAL</text>'
svg("hud.svg", W, H, body, "Start here: Datshin system panel. Role AI evaluation, human feedback and AI quality. Based in Helsinki. 10+ years structural CAD and BIM. Building evaluation tools, human-data analytics and engineering QA. Open to AI evaluation and human data roles.")

# ---------- 2. dividers ----------
def divider(name, colors, kind):
    w, h = 1200, 28
    stops = "".join(f'<stop offset="{i/(len(colors)*2-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(colors * 2))
    ex = f'<linearGradient id="dg" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient>'
    b = f'<rect x="0" y="12" width="{w*2}" height="4" rx="2" fill="url(#dg)" class="slide glow"/>'
    if kind == "nodes":
        for i in range(9):
            x = 60 + i * 135
            b += f'<circle cx="{x}" cy="14" r="5" fill="{BG}" stroke="{colors[i%len(colors)]}" stroke-width="2" class="pulse" style="animation-delay:{i*.2}s"/>'
    else:
        b += f'<path d="M0 6H{w}M0 22H{w}" stroke="{LINE}" stroke-width="1"/>'
        b += f'<circle cx="0" cy="14" r="6" fill="{colors[0]}" class="glow"><animate attributeName="cx" from="-20" to="{w+20}" dur="3.2s" repeatCount="indefinite"/></circle>'
    with open(os.path.join(OUT, name), "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="divider">'
                + defs(ex) + f'<svg width="{w}" height="{h}" overflow="hidden">{b}</svg></svg>')

divider("divider-nodes.svg", [CY, VI, PK], "nodes")
divider("divider-pulse.svg", [PK, VI, CY], "pulse")

# ---------- 3. section titles ----------
def title(name, text, sub):
    w, h = 1200, 90
    b = (f'<text x="600" y="50" text-anchor="middle" font-family="{MONO}" font-size="34" font-weight="700" letter-spacing="8" fill="url(#rim)" class="glow">{text}</text>'
         f'<text x="600" y="78" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="4" fill="{SUB}">{sub}</text>'
         f'<path d="M140 42H360M840 42H1060" stroke="url(#rim)" stroke-width="2" class="dash"/>')
    svg(name, w, h, b, text)

title("title-projects.svg", "PROJECT ACCESS", "PUBLIC REPOSITORIES · TESTED · HONEST STATUS")
title("title-core.svg", "SYSTEM CORE", "WHO · WHAT · WHERE")

# ---------- 4. project portals ----------
def portal(name, w, h, tag, ttl, lines, stack, status, color, icon, label):
    b = frame(w, h)
    b += f'<rect x="0" y="0" width="{w}" height="2" fill="{color}" opacity=".12" class="scan" style="--h:{h}px"/>'
    b += f'<text x="34" y="54" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{color}">{tag}</text>'
    b += f'<text x="34" y="96" font-family="{SANS}" font-size="{30 if w>700 else 24}" font-weight="700" fill="{TX}">{ttl}</text>'
    for i, ln in enumerate(lines):
        b += f'<text x="34" y="{130+i*24}" font-family="{SANS}" font-size="16" fill="{SUB}">{ln}</text>'
    x = 34
    for c in stack:
        cw = 14 + len(c) * 8.2
        b += (f'<rect x="{x}" y="{h-86}" width="{cw:.0f}" height="26" rx="13" fill="none" stroke="{color}" opacity=".7"/>'
              f'<text x="{x+cw/2:.0f}" y="{h-68}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{TX}">{c}</text>')
        x += cw + 8
    b += f'<circle cx="40" cy="{h-34}" r="5" fill="{GR}" class="pulse glow"/><text x="54" y="{h-29}" font-family="{MONO}" font-size="13" fill="{SUB}">{status}</text>'
    b += icon
    svg(name, w, h, b, label)


def ic_rubric(cx, cy):
    s = f'<g transform="translate({cx} {cy})">'
    for i, ok in enumerate([1, 1, 0, 1]):
        y = i * 34
        col = GR if ok else PK
        s += f'<rect x="0" y="{y}" width="{[150,120,170,100][i]}" height="10" rx="5" fill="{LINE}"/><rect x="0" y="{y}" width="{[150,120,170,100][i]}" height="10" rx="5" fill="{CY}" opacity=".5" class="pulse" style="animation-delay:{i*.3}s"/>'
        s += f'<circle cx="200" cy="{y+5}" r="11" fill="none" stroke="{col}" stroke-width="2.4" class="glow"/>'
        s += (f'<path d="M194 {y+5}l4 5 8-9" stroke="{col}" stroke-width="2.6" fill="none" stroke-linecap="round"/>' if ok
              else f'<path d="M195 {y}l10 10M205 {y}l-10 10" stroke="{col}" stroke-width="2.4"/>')
    return s + "</g>"


def ic_matrix(cx, cy):
    vals = [.95, .5, .3, .6, .55, .95, .4, .25, .3, .45, .95, .5, .6, .3, .5, .95]
    s = f'<g transform="translate({cx} {cy})">'
    for i, v in enumerate(vals):
        r, c = divmod(i, 4)
        s += f'<rect x="{c*34}" y="{r*34}" width="28" height="28" rx="5" fill="{VI if r!=c else CY}" opacity="{v}" class="{"pulse" if r==c else ""}" style="animation-delay:{r*.3}s"/>'
    return s + "</g>"


def ic_schedule(cx, cy):  # QA table with scanning row (no drawings)
    s = f'<g transform="translate({cx} {cy})" font-family="{MONO}" font-size="11">'
    s += f'<rect width="200" height="130" rx="8" fill="#06111F" stroke="{LINE}"/>'
    for i in range(5):
        y = 22 + i * 22
        s += f'<path d="M12 {y+6}H150" stroke="{LINE}"/><text x="14" y="{y}" fill="{SUB}">BAR-{i+1:02d}</text>'
        col = PK if i == 3 else GR
        s += f'<circle cx="178" cy="{y-4}" r="6" fill="{col}" class="glow"/>'
    s += f'<rect x="4" y="8" width="192" height="22" rx="4" fill="{CY}" opacity=".15"><animate attributeName="y" values="8;96;8" dur="4s" repeatCount="indefinite"/></rect>'
    return s + "</g>"


def ic_parity(cx, cy):
    s = f'<g transform="translate({cx} {cy})" font-family="{MONO}" font-size="12">'
    s += f'<path d="M0 140H180" stroke="{LINE}"/><path d="M0 {140-0.8*130:.0f}H180" stroke="{YE}" stroke-dasharray="4 5"/>'
    s += f'<rect x="20" y="{140-0.30*130:.0f}" width="50" height="{0.30*130:.0f}" rx="4" fill="{PK}" class="glow"/>'
    s += f'<rect x="110" y="{140-0.97*130:.0f}" width="50" height="{0.97*130:.0f}" rx="4" fill="{GR}" class="glow"/>'
    s += f'<text x="45" y="{132-0.30*130:.0f}" text-anchor="middle" fill="{TX}">0.30</text><text x="135" y="{132-0.97*130:.0f}" text-anchor="middle" fill="{TX}">0.97</text>'
    s += f'<text x="45" y="158" text-anchor="middle" fill="{SUB}">before</text><text x="135" y="158" text-anchor="middle" fill="{SUB}">after</text>'
    return s + "</g>"


def ic_wave(cx, cy):
    import math
    p1 = " ".join(f"{x},{40+20*math.sin(x/11):.1f}" for x in range(0, 200, 3))
    p2 = " ".join(f"{x},{100+18*math.sin(x/11+.4):.1f}" for x in range(0, 200, 3))
    return (f'<g transform="translate({cx} {cy})" fill="none"><polyline points="{p1}" stroke="{CY}" stroke-width="2.5" class="glow dash"/>'
            f'<polyline points="{p2}" stroke="{PK}" stroke-width="2.5" class="glow dash"/></g>')


portal("portal-eval.svg", 1000, 300, "AI EVALUATION · FLAGSHIP", "AI Evaluation Toolkit",
       ["12 small, tested Python tools for checking model output:", "evidence spans, unit-aware numeric answers, annotation", "agreement, agent traces and regression gates."],
       ["Python", "pytest", "JSON"], "public · all 12 projects pass tests", CY, ic_rubric(690, 92),
       "AI Evaluation Toolkit: 12 small, tested Python tools for checking model output. All 12 pass tests.")
small = [
    ("portal-humandata.svg", "HUMAN DATA OPS", "Human Data Intelligence", ["Annotation QC, ops KPIs and", "annotator agreement analysis."],
     ["pandas", "Streamlit"], "72 tests pass · synthetic data", VI, ic_matrix(378, 72)),
    ("portal-rebarqa.svg", "ENGINEERING QA", "Rebar QA", ["Human-in-the-loop checking and", "a bar bending schedule validator."],
     ["Python", "SQLite"], "105 tests pass · prototype", PK, ic_schedule(300, 60)),
    ("portal-fairness.svg", "RESPONSIBLE AI", "Fairness Audit", ["EU AI Act team project with", "Fairlearn and two mitigations."],
     ["sklearn", "Fairlearn"], "parity ratio 0.30 → 0.97", YE, ic_parity(330, 40)),
    ("portal-pulsetrace.svg", "APPLIED ML", "PulseTrace", ["Deepfake screening aid using", "rPPG blood-flow signals."],
     ["OpenCV", "Streamlit"], "42 tests · synthetic benchmark", GR, ic_wave(310, 60)),
]
for n, tag, ttl, lines, st, status, col, icon in small:
    portal(n, 540, 260, tag, ttl, lines, st, status, col, icon, f"{ttl}: {' '.join(lines)} {status}")

# ---------- 5. core panel ----------
W, H = 1200, 260
b = frame(W, H)
cols = [("WHO", CY, ["AI trainer at micro1 since", "March 2026: evaluation tasks,", "rubrics, answer verification."]),
        ("BEFORE", PK, ["10+ years structural CAD,", "rebar detailing and BIM in", "India, Germany and the UK."]),
        ("STUDY", VI, ["BBA Business IT, Haaga-Helia", "(in progress) · thesis on AI", "adoption in Finnish AEC."]),
        ("FOCUS", GR, ["human evaluation of LLMs,", "agent reliability, human", "data quality."])]
for i, (k, c, lines) in enumerate(cols):
    x = 46 + i * 285
    b += f'<rect x="{x}" y="46" width="262" height="170" rx="12" fill="#06111F" stroke="{c}" stroke-opacity=".6"/>'
    b += f'<circle cx="{x+24}" cy="76" r="6" fill="{c}" class="pulse glow" style="animation-delay:{i*.4}s"/><text x="{x+40}" y="82" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{c}">{k}</text>'
    for j, ln in enumerate(lines):
        b += f'<text x="{x+22}" y="{122+j*26}" font-family="{SANS}" font-size="16" fill="{TX}">{ln}</text>'
svg("core.svg", W, H, b, "System core. Who: AI trainer at micro1 since March 2026. Before: 10+ years structural CAD, rebar detailing and BIM. Study: BBA Business IT at Haaga-Helia, in progress. Focus: human evaluation of LLMs, agent reliability, human data quality.")

# ---------- 6. side panels ----------
def panel(name, ttl, items, color, label):
    w, h = 260, 330
    b = frame(w, h, 14)
    b += f'<text x="130" y="48" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{color}">{ttl}</text>'
    for i, (t, c) in enumerate(items):
        y = 84 + i * 40
        b += (f'<rect x="22" y="{y-22}" width="216" height="32" rx="8" fill="#06111F" stroke="{LINE}"/>'
              f'<circle cx="40" cy="{y-6}" r="5" fill="{c}" class="pulse" style="animation-delay:{i*.25}s"/>'
              f'<text x="54" y="{y-1}" font-family="{MONO}" font-size="13" fill="{TX}">{t}</text>')
    svg(name, w, h, b, label)

panel("panel-domains.svg", "AI DOMAINS", [("AI evaluation", CY), ("human feedback", VI), ("rubric design", PK), ("data quality", GR),
      ("responsible AI", YE), ("AI agents", CY)], CY, "AI domains: AI evaluation, human feedback, rubric design, data quality, responsible AI, AI agents")
panel("panel-building.svg", "BUILDING", [("AgentProof", PK), ("  private · dev", SUB), ("StructReview AI", YE), ("  testing", SUB),
      ("Expert Discovery", CY), ("  not yet public", SUB)], PK,
      "Currently building: AgentProof (private, in development), StructReview AI (testing), Expert Discovery AI (not yet public). EvalBench planned.")
panel("panel-collab.svg", "COLLAB", [("AI evaluation", CY), ("human data ops", VI), ("engineering + AI", PK), ("QA automation", GR),
      ("open to roles", YE), ("Helsinki / remote", CY)], VI, "Open to collaborate on AI evaluation, human data operations, engineering plus AI, QA automation. Open to roles in Helsinki or remote.")

print(sorted(os.listdir(OUT)))
