"""Datshin 'system' profile panels, laid out like HiradEmami's profile but drawn from scratch.
Original SVG code and content; animated with CSS only. No beam drawings."""
import os, sys, math
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
CY, VI, PK, GR, TX, SUB, LINE = "#22D3EE", "#A78BFA", "#F472B6", "#22C55E", "#F1F5F9", "#94A3B8", "#1E293B"
SANS = "'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono',Consolas,'Liberation Mono',monospace"

CSS = """
.pulse{animation:pulse 2.6s ease-in-out infinite}@keyframes pulse{0%,100%{opacity:.55}50%{opacity:1}}
.breathe{transform-box:fill-box;transform-origin:center;animation:br 4s ease-in-out infinite}@keyframes br{0%,100%{transform:scale(.92)}50%{transform:scale(1.06)}}
.run{animation:run 5s linear infinite}@keyframes run{from{stroke-dashoffset:0}to{stroke-dashoffset:-1000}}
.orbit{transform-box:view-box;animation:spin 30s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.blink{animation:bl 1.1s steps(2) infinite}@keyframes bl{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def head(w, h, label, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A0F1F"/><stop offset="1" stop-color="#0E1530"/></linearGradient>'
            f'<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{CY}" stop-opacity=".22"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
            f'<pattern id="gr" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{LINE}" stroke-width=".6"/></pattern>'
            f'<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            f'<filter id="soft" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="18"/></filter>{extra}</defs><style>{CSS}</style>')


def shell(w, h, r=22, inset=10):
    s = f'<rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="{r}" fill="url(#gr)" opacity=".5"/>'
    s += f'<rect x="{inset}" y="{inset}" width="{w-2*inset}" height="{h-2*inset}" rx="{r-4}" fill="none" stroke="{CY}" stroke-opacity=".45" stroke-width="1.6"/>'
    # running light segments on the frame
    s += f'<rect x="{inset}" y="{inset}" width="{w-2*inset}" height="{h-2*inset}" rx="{r-4}" fill="none" stroke="{VI}" stroke-width="2.2" stroke-dasharray="140 860" class="run" filter="url(#gl)"/>'
    for x0, x1, y, c in [(.08, .38, inset + 2, CY), (.6, .92, inset + 2, GR), (.18, .48, h - inset - 2, CY), (.66, .86, h - inset - 2, VI)]:
        s += f'<path d="M{w*x0:.0f} {y}H{w*x1:.0f}" stroke="{c}" stroke-width="2" opacity=".75"/>'
    return s


def tag(x, y, text, color, size=12, anchor="start"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" font-size="{size}" font-weight="700" letter-spacing="3" fill="{color}">{text}</text>'


def write(name, body):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(body + "</svg>")


# 1. control surface (1100x320)
W, H = 1100, 320
b = head(W, H, "Start here. README control surface: first route into the profile system: website, projects and collaboration path.")
b += shell(W, H)
b += tag(56, 76, "START HERE", CY)
b += f'<text x="56" y="128" font-family="{SANS}" font-size="44" font-weight="800" fill="{TX}">README CONTROL SURFACE</text>'
b += f'<text x="56" y="162" font-family="{SANS}" font-size="16" font-weight="600" fill="{SUB}">First route into the profile system: public website, tested projects and collaboration path.</text>'
b += f'<rect x="760" y="50" width="290" height="80" rx="12" fill="#060B18" stroke="{LINE}"/>'
b += f'<text x="784" y="84" font-family="{MONO}" font-size="14" font-weight="700" fill="{GR}">&gt; DATSHIN SYSTEM ONLINE</text>'
b += f'<text x="784" y="110" font-family="{MONO}" font-size="14" font-weight="700" fill="{GR}">&gt; ROUTES: 03 ACTIVE<tspan class="blink">_</tspan></text>'
for i, (t1, t2, t3, c) in enumerate([("PUBLIC PORTAL", "Website", "portfolio", CY), ("TESTED SYSTEMS", "Projects", "AI evaluation", VI),
                                     ("CONTACT VECTOR", "Collaboration", "fit", GR)]):
    x = 72 + i * 330
    b += f'<rect x="{x}" y="196" width="290" height="88" rx="16" fill="#0B1226" stroke="{c}" stroke-width="2" stroke-opacity=".8"/>'
    b += f'<circle cx="{x+40}" cy="240" r="14" fill="{c}" class="pulse" filter="url(#gl)" style="animation-delay:{i*.5}s"/>'
    b += tag(x + 72, 228, t1, c, 10)
    b += f'<text x="{x+72}" y="256" font-family="{SANS}" font-size="20" font-weight="800" fill="{TX}">{t2}</text>'
    b += f'<text x="{x+72+len(t2)*12+24}" y="255" font-family="{SANS}" font-size="12" font-weight="600" fill="{SUB}">{t3}</text>'
write("start_here_control_surface.svg", b)

# 2. system access title (transparent, 1000x120)
W, H = 1000, 120
b = head(W, H, "System access: entry points, public repositories, interfaces")
b += f'<path d="M0 64H1000" stroke="{LINE}" stroke-width="2"/><path d="M0 64H1000" stroke="{CY}" stroke-width="2" stroke-dasharray="90 910" class="run"/>'
b += f'<rect x="330" y="30" width="340" height="50" fill="#0D1117"/>'
b += f'<text x="500" y="64" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="700" letter-spacing="6" fill="{TX}">SYSTEM ACCESS</text>'
b += f'<text x="500" y="104" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{SUB}">entry points • public repositories • interfaces</text>'
write("system_access_title.svg", b)

# 3. main portal (1200x330)
W, H = 1200, 330
b = head(W, H, "Primary system portal: Datshin main system. Projects, AI evaluation, human data, engineering QA.")
b += shell(W, H, 28, 12)
b += f'<ellipse cx="600" cy="150" rx="330" ry="130" fill="url(#halo)" class="breathe"/>'
b += f'<path d="M110 70H390M810 70H1090" stroke="{CY}" stroke-width="3" filter="url(#gl)"/><path d="M810 70H1090" stroke="{VI}" stroke-width="3"/>'
b += tag(600, 84, "PRIMARY SYSTEM PORTAL", CY, 15, "middle")
b += f'<text x="600" y="160" text-anchor="middle" font-family="{SANS}" font-size="68" font-weight="900" letter-spacing="2" fill="{TX}">DATSHIN MAIN SYSTEM</text>'
b += f'<text x="600" y="210" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="600" fill="{SUB}">Projects | AI Evaluation | Human Data | Engineering QA</text>'
b += f'<path d="M120 252H560M640 252H1080" stroke="{CY}" stroke-opacity=".5" stroke-width="2"/>'
x = 330
for t in ["PROJECTS", "EVALUATION", "HUMAN DATA", "ABOUT ME"]:
    w = 34 + len(t) * 11
    b += f'<rect x="{x}" y="268" width="{w}" height="30" rx="15" fill="#0A0F1F" stroke="{SUB}" stroke-opacity=".6"/>'
    b += tag(x + w / 2, 288, t, TX, 13, "middle")
    x += w + 22
write("portal_main.svg", b)

# 4. lab cards (760x250)
def icon_eval(cx, cy):
    s = f'<g transform="translate({cx} {cy})" fill="none" filter="url(#gl)">'
    s += f'<rect x="-46" y="-50" width="92" height="100" rx="10" stroke="{CY}" stroke-width="3"/>'
    for i, ok in enumerate([1, 1, 0]):
        y = -26 + i * 26
        s += f'<path d="M-30 {y}h34" stroke="{SUB}" stroke-width="3"/>'
        s += (f'<path d="M14 {y}l6 6 12-14" stroke="{GR}" stroke-width="3.5" stroke-linecap="round"/>' if ok
              else f'<path d="M16 {y-6}l12 12M28 {y-6}l-12 12" stroke="{PK}" stroke-width="3"/>')
    return s + "</g>"


def icon_nodes(cx, cy):
    pts = [(-40, -10), (0, -40), (38, -14), (-18, 34), (30, 32)]
    s = f'<g transform="translate({cx} {cy})" filter="url(#gl)">'
    for a, c in [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 3)]:
        s += f'<path d="M{pts[a][0]} {pts[a][1]}L{pts[c][0]} {pts[c][1]}" stroke="{GR}" stroke-width="2.5"/>'
    for i, (x, y) in enumerate(pts):
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="#0A0F1F" stroke="{GR}" stroke-width="3" class="pulse" style="animation-delay:{i*.3}s"/>'
    return s + "</g>"


def icon_shield(cx, cy):
    return (f'<g transform="translate({cx} {cy})" fill="none" filter="url(#gl)"><path d="M0 -50L42 -34V2c0 26-18 42-42 52C-24 44-42 28-42 2V-34z" stroke="#F59E0B" stroke-width="3.5"/>'
            f'<path d="M-18 2l12 12 26-28" stroke="#F59E0B" stroke-width="4" stroke-linecap="round"/></g>')


for name, kicker, title, desc, pills, col, icon in [
    ("eval_lab.svg", "EVALUATION ENVIRONMENT", "EVAL LAB", "12 tested tools for checking model output.", ["RUBRICS", "TESTS"], CY, icon_eval(110, 125)),
    ("human_data_lab.svg", "HUMAN DATA OPERATIONS", "HUMAN DATA LAB", "Annotation QC, KPIs and agreement analytics.", ["QUALITY", "KPIS"], GR, icon_nodes(110, 125)),
    ("qa_forge.svg", "ENGINEERING QA WORKSHOP", "QA FORGE", "Rebar QA and schedule validation, human-in-the-loop.", ["QA", "VALIDATION"], "#F59E0B", icon_shield(110, 125)),
]:
    W, H = 760, 250
    b = head(W, H, f"{title}: {desc}")
    b += f'<rect width="{W}" height="{H}" rx="20" fill="#060A16"/><rect x="6" y="6" width="{W-12}" height="{H-12}" rx="16" fill="none" stroke="{col}" stroke-opacity=".5" stroke-width="1.6"/>'
    b += f'<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="16" fill="none" stroke="{PK}" stroke-width="2" stroke-dasharray="120 880" class="run"/>'
    b += icon
    b += tag(230, 82, kicker, col, 13)
    b += f'<text x="230" y="132" font-family="{SANS}" font-size="44" font-weight="900" fill="{TX}">{title}</text>'
    b += f'<text x="230" y="166" font-family="{SANS}" font-size="17" font-weight="600" fill="{SUB}">{desc}</text>'
    x = 230
    for p in pills:
        w = 30 + len(p) * 10
        b += f'<rect x="{x}" y="186" width="{w}" height="28" rx="14" fill="#0A0F1F" stroke="{SUB}" stroke-opacity=".6"/>' + tag(x + w / 2, 205, p, TX, 11, "middle")
        x += w + 14
    write(name, b)

# 5. explore button (420x86)
W, H = 420, 86
b = head(W, H, "Explore projects")
b += f'<rect width="{W}" height="{H}" rx="20" fill="#0A0F1F"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="18" fill="none" stroke="{GR}" stroke-opacity=".7" stroke-width="2"/>'
b += f'<circle cx="46" cy="43" r="9" fill="{CY}" class="pulse" filter="url(#gl)"/><circle cx="96" cy="43" r="9" fill="{GR}" class="pulse" filter="url(#gl)" style="animation-delay:.6s"/>'
b += tag(140, 32, "OPEN PROJECT NETWORK", CY, 10)
b += f'<text x="140" y="62" font-family="{SANS}" font-size="26" font-weight="800" fill="{TX}">Explore Projects</text>'
b += f'<text x="352" y="58" font-family="{MONO}" font-size="24" font-weight="700" fill="{TX}">-&gt;</text>'
write("explore_projects_button.svg", b)

# 6. system core (1200x430)
W, H = 1200, 430
b = head(W, H, "System core. Evaluation work: rubric design, answer verification, engineering and STEM tasks, annotation QA. Interests: human evaluation of LLMs, AI agent reliability, human data quality, AI in BIM workflows. Philosophy: measure before you trust, every number checked, humans stay in the loop.")
b += f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#gr)" opacity=".5"/>'
b += f'<path d="M70 60H470M730 60H1130" stroke="{CY}" stroke-opacity=".45" stroke-width="2"/>'
b += f'<g transform="translate(600 58)" fill="none" stroke="{CY}" stroke-width="3" filter="url(#gl)"><circle r="20"/><circle r="9" fill="{CY}" class="pulse"/><path d="M0 -30V-22M0 22V30M-30 0H-22M22 0H30"/></g>'
b += f'<text x="600" y="120" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="800" letter-spacing="1" fill="{TX}">SYSTEM CORE</text>'
b += f'<text x="600" y="146" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{SUB}">evaluation work • human data • engineering doctrine</text>'
cols = [("EVALUATION WORK", "AI evaluation • Human feedback", ["Rubric design and scoring", "Answer verification", "Engineering and STEM tasks", "Annotation QA"]),
        ("INTERESTS", "LLMs • Agents • Data", ["Human evaluation of LLMs", "AI agent reliability", "Human data quality", "AI in BIM workflows"]),
        ("PHILOSOPHY", "Principles &amp; mindset", ["Measure before you trust", "Every number gets checked", "Humans stay in the loop"])]
for i, (t, s2, items) in enumerate(cols):
    x = 60 + i * 370
    b += f'<rect x="{x}" y="166" width="340" height="222" rx="16" fill="#0A0F24" stroke="{VI}" stroke-opacity=".55" stroke-width="2"/>'
    b += f'<text x="{x+34}" y="218" font-family="{SANS}" font-size="26" font-weight="800" fill="{TX}">{t}</text>'
    b += f'<text x="{x+34}" y="244" font-family="{SANS}" font-size="14" fill="{SUB}">{s2}</text>'
    gap = 30 if len(items) == 4 else 40
    for j, it in enumerate(items):
        y = 284 + j * gap
        b += f'<circle cx="{x+40}" cy="{y-5}" r="4" fill="{CY}"/><text x="{x+56}" y="{y}" font-family="{SANS}" font-size="16" fill="{TX}">{it}</text>'
write("datshin_core.svg", b)

# 7. tall orb panels (500x650)
def orb_panel(name, title, sub, cta, scene, label):
    W, H = 500, 650
    b = head(W, H, label)
    b += f'<rect width="{W}" height="{H}" fill="#070B1A"/>'
    b += scene
    b += f'<text x="250" y="560" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="800" letter-spacing="3" fill="{TX}">{title}</text>'
    b += f'<text x="250" y="596" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{SUB}">{sub}</text>'
    if cta:
        b += tag(250, 634, cta, CY, 13, "middle")
    write(name, b)

orb = (f'<path d="M40 260H140M360 260H460" stroke="{SUB}" stroke-opacity=".4" stroke-width="2"/>'
       f'<circle cx="250" cy="260" r="120" fill="{VI}" opacity=".55" filter="url(#soft)" class="breathe"/>'
       f'<circle cx="250" cy="260" r="80" fill="{VI}" opacity=".8" filter="url(#soft)"/>'
       f'<circle cx="250" cy="260" r="46" fill="#F8FAFF" class="breathe"/>')
orb_panel("projects_panel.svg", "PROJECTS", "evaluation • human data • engineering QA", "ENTER →", orb,
          "Projects: evaluation, human data, engineering QA. Enter.")

labels = [("AI Eval", 0), ("Human Data", 60), ("Responsible AI", 120), ("Engineering QA", 180), ("Automation", 240), ("Agents", 300)]
radar = f'<text x="250" y="52" text-anchor="middle" font-family="{SANS}" font-size="28" font-weight="800" letter-spacing="2" fill="{TX}">AI DOMAINS</text>'
radar += f'<circle cx="250" cy="300" r="190" fill="none" stroke="{LINE}"/><circle cx="250" cy="300" r="120" fill="none" stroke="{LINE}"/>'
radar += f'<circle cx="250" cy="300" r="70" fill="{VI}" opacity=".7" filter="url(#soft)" class="breathe"/><circle cx="250" cy="300" r="34" fill="#F8FAFF" class="breathe"/>'
radar += '<g>'
for i, (t, a) in enumerate(labels):
    r = 170
    x, y = 250 + r * math.sin(math.radians(a)), 300 - r * math.cos(math.radians(a))
    c = [CY, VI, PK, GR, CY, VI][i]
    radar += f'<path d="M250 300L{x:.0f} {y:.0f}" stroke="{c}" stroke-opacity=".35"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{c}" filter="url(#gl)" class="pulse" style="animation-delay:{i*.4}s"/>'
radar += '</g>'
for i, (t, a) in enumerate(labels):
    r = 214
    x, y = 250 + r * math.sin(math.radians(a)), 300 - r * math.cos(math.radians(a))
    radar += f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="700" fill="{TX}">{t}</text>'
orb_panel("ai_domains_panel.svg", "", "", "", radar,
          "AI domains: AI evaluation, human data, responsible AI, engineering QA, automation, agents")

collab = (f'<circle cx="250" cy="260" r="90" fill="{VI}" opacity=".35" filter="url(#soft)" class="breathe"/>'
          f'<circle cx="250" cy="260" r="110" fill="none" stroke="{SUB}" stroke-opacity=".25"/>'
          f'<path d="M150 250C200 210 300 300 350 250" fill="none" stroke="{SUB}" stroke-opacity=".5" stroke-dasharray="6 8" class="run"/>'
          f'<circle cx="130" cy="260" r="42" fill="{CY}" opacity=".9" filter="url(#soft)" class="breathe"/>'
          f'<circle cx="370" cy="260" r="38" fill="{VI}" opacity=".9" filter="url(#soft)" class="breathe" style="animation-delay:1.2s"/>')
orb_panel("collaboration_panel.svg", "COLLABORATION", "evaluation • human data • building together", "CONNECT →", collab,
          "Collaboration: evaluation, human data, building together. Connect.")
print(sorted(os.listdir(OUT)))
