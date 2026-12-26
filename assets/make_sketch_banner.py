"""Hand-drawn, animated robot banner for Datshin's GitHub profile (original artwork).

A small robot reviewer with a clipboard checks a beam drawing that a plotter arm
sketches on a drafting board. Ticks appear, the robot approves, the sheet resets.
Pure SVG + CSS keyframes (works inside GitHub's <img>), reduced-motion aware.
Font: Caveat (SIL Open Font License), subset and embedded.
"""
import base64, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "banner-robot.svg")
FONT_SRC = os.path.join(HERE, "font", "package", "files", "caveat-latin-600-normal.woff2")

TEXT = "Hi, I'm Datshinmeasure.check.improve.verified!QAbeamB1·:50AIEvaluationToolkitHumanDataIntelligenceRebarQAEUActFairnessAuditPulseTraceCURRENTLYBUILDINGAgentProofStructReviewExpertDiscoveryEvalBenchabcdefghijklmnopqrstuvwxyz "
sub = os.path.join(HERE, "font", "caveat-sub.woff2")
subprocess.run([sys.executable, "-m", "fontTools.subset", FONT_SRC, f"--text={TEXT}",
                "--flavor=woff2", f"--output-file={sub}", "--layout-features=*"], check=True)
FONT64 = base64.b64encode(open(sub, "rb").read()).decode()

INK, PAPER, GREEN, SOFT, MUTED = "#1F2328", "#FBF7EE", "#1A9E6B", "#E9E2D2", "#5B6168"
HAND = "Caveat, 'Comic Sans MS', cursive"
SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
T = 10  # loop length, seconds

W, H = 1600, 400
s = []
a = s.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">')
a("<title id=\"t\">Datshin Abinanth Raj: AI evaluation, human data, structural engineering</title>")
a('<desc id="d">Hand-drawn scene: a small robot with a clipboard reviews a reinforced beam drawing that a plotter arm '
  'sketches on a drafting board. Checklist ticks appear and the robot says verified. Text: measure, check, improve.</desc>')
a(f'''<defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/>
<feDisplacementMap in="SourceGraphic" scale="2.6"/></filter>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{SOFT}"/></pattern>
</defs>
<style>
@font-face{{font-family:Caveat;src:url(data:font/woff2;base64,{FONT64}) format("woff2");font-weight:600}}
.ink{{fill:none;stroke:{INK};stroke-width:3;stroke-linecap:round;stroke-linejoin:round}}
.thin{{stroke-width:2}}
.g{{stroke:{GREEN}}}
/* plotter carriage: across top bar, down, back along bottom bar, park */
.carriage{{animation:carr {T}s ease-in-out infinite}}
@keyframes carr{{0%,4%{{transform:translate(0,0)}}30%{{transform:translate(236px,0)}}34%{{transform:translate(236px,0)}}
 60%{{transform:translate(0,0)}}64%,92%{{transform:translate(-40px,0)}}100%{{transform:translate(0,0)}}}}
.head{{animation:headY {T}s ease-in-out infinite}}
@keyframes headY{{0%,30%{{transform:translateY(0)}}34%,60%{{transform:translateY(64px)}}64%,100%{{transform:translateY(0)}}}}
.top{{stroke-dasharray:240;animation:top {T}s linear infinite}}
@keyframes top{{0%,4%{{stroke-dashoffset:240}}30%,92%{{stroke-dashoffset:0}}96%,100%{{stroke-dashoffset:240}}}}
.bot{{stroke-dasharray:240;animation:bot {T}s linear infinite}}
@keyframes bot{{0%,34%{{stroke-dashoffset:-240}}60%,92%{{stroke-dashoffset:0}}96%,100%{{stroke-dashoffset:-240}}}}
.st{{animation:st {T}s ease-out infinite}}
@keyframes st{{0%,62%{{opacity:0}}68%,92%{{opacity:1}}96%,100%{{opacity:0}}}}
.tick{{stroke-dasharray:40;animation-duration:{T}s;animation-iteration-count:infinite;animation-timing-function:ease-out}}
.t1{{animation-name:t1}}.t2{{animation-name:t2}}.t3{{animation-name:t3}}
@keyframes t1{{0%,31%{{stroke-dashoffset:40}}35%,94%{{stroke-dashoffset:0}}98%,100%{{stroke-dashoffset:40}}}}
@keyframes t2{{0%,61%{{stroke-dashoffset:40}}65%,94%{{stroke-dashoffset:0}}98%,100%{{stroke-dashoffset:40}}}}
@keyframes t3{{0%,70%{{stroke-dashoffset:40}}74%,94%{{stroke-dashoffset:0}}98%,100%{{stroke-dashoffset:40}}}}
.bubble{{transform-box:fill-box;transform-origin:0% 100%;animation:bub {T}s cubic-bezier(.3,1.5,.5,1) infinite}}
@keyframes bub{{0%,74%{{opacity:0;transform:scale(.3)}}78%,93%{{opacity:1;transform:scale(1)}}97%,100%{{opacity:0;transform:scale(.3)}}}}
.robot{{transform-box:fill-box;transform-origin:50% 100%;animation:sway 5s ease-in-out infinite}}
@keyframes sway{{0%,100%{{transform:rotate(0)}}50%{{transform:rotate(1.4deg)}}}}
.rhead{{transform-box:fill-box;transform-origin:50% 90%;animation:look {T}s ease-in-out infinite}}
@keyframes look{{0%,72%{{transform:rotate(7deg)}}78%,92%{{transform:rotate(-3deg)}}100%{{transform:rotate(7deg)}}}}
.eye{{transform-box:fill-box;transform-origin:center;animation:blink 4.3s infinite}}
@keyframes blink{{0%,46%,50%,100%{{transform:scaleY(1)}}48%{{transform:scaleY(.1)}}}}
.happy{{animation:happy {T}s infinite}}
@keyframes happy{{0%,75%{{opacity:0}}78%,92%{{opacity:1}}95%,100%{{opacity:0}}}}
.calm{{animation:calm {T}s infinite}}
@keyframes calm{{0%,75%{{opacity:1}}78%,92%{{opacity:0}}95%,100%{{opacity:1}}}}
.bulb{{animation:bulb 1.6s ease-in-out infinite}}
@keyframes bulb{{0%,100%{{fill:{PAPER}}}50%{{fill:{GREEN}}}}}
.steam{{stroke-dasharray:30;animation:steam 3s linear infinite}}
@keyframes steam{{from{{stroke-dashoffset:60;opacity:0}}30%{{opacity:.8}}to{{stroke-dashoffset:0;opacity:0}}}}
.under{{stroke-dasharray:190;animation:under 1.2s 1s ease-out both}}
@keyframes under{{from{{stroke-dashoffset:190}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}.happy{{opacity:1}}.calm{{opacity:0}}}}
</style>''')
a(f'<rect width="{W}" height="{H}" fill="{PAPER}"/><rect width="{W}" height="{H}" fill="url(#dots)" opacity=".7"/>')

# ---------- left: name ----------
a(f'<text x="90" y="170" font-family="{HAND}" font-weight="600" font-size="74" fill="{INK}">Hi, I\'m Datshin</text>')
a(f'<text x="94" y="218" font-family="{SANS}" font-size="19" fill="{MUTED}">AI evaluation  ·  human data  ·  structural engineering</text>')
a(f'<text x="94" y="250" font-family="{SANS}" font-size="17" fill="{MUTED}" letter-spacing="2">HELSINKI, FINLAND</text>')

# ---------- centre: handwritten motto ----------
a(f'<g font-family="{HAND}" font-weight="600" font-size="50">'
  f'<text x="655" y="160" fill="{INK}">measure.</text><text x="655" y="215" fill="{INK}">check.</text>'
  f'<text x="655" y="270" fill="{GREEN}">improve.</text></g>')
a(f'<path class="ink g under" d="M653 288 C695 280 755 292 823 282" filter="url(#rough)"/>')

R = 'filter="url(#rough)"'
# ---------- floor ----------
a(f'<path class="ink thin" d="M900 352 C1050 348 1250 354 1560 349" {R}/>')

# ---------- drafting board + plotter ----------
bx, by, bw, bh = 1180, 92, 330, 230
a(f'<g {R}>')
a(f'<path class="ink" d="M{bx+40} {by+bh}L{bx+20} 350M{bx+bw-40} {by+bh}L{bx+bw-20} 350"/>')  # legs
a(f'<rect class="ink" x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#FFFFFF"/>')
a(f'<rect class="ink thin" x="{bx+16}" y="{by+16}" width="{bw-32}" height="{bh-32}" rx="2" stroke="{MUTED}"/>')
a(f'<path class="ink" d="M{bx-6} {by-14}H{bx+bw+6}"/>')  # rail
a('</g>')
# beam drawing on sheet (x0..x0+240)
x0, yt, yb = bx + 44, by + 78, by + 142
a(f'<g {R}>')
a(f'<rect class="ink thin" x="{x0-12}" y="{yt-18}" width="264" height="{yb-yt+36}" stroke="{MUTED}"/>')
a(f'<path class="ink top" d="M{x0} {yt}H{x0+240}" stroke-width="3.5"/>')
a(f'<path class="ink bot" d="M{x0+240} {yb}H{x0}" stroke-width="3.5"/>')
a('<g class="st">' + "".join(f'<path class="ink thin" d="M{x0+12+i*36} {yt-8}V{yb+8}"/>' for i in range(7)) + '</g>')
a(f'<text x="{x0}" y="{yb+46}" font-family="{HAND}" font-weight="600" font-size="22" fill="{MUTED}">beam B1 · 1:50</text>')
a('</g>')
# carriage (moves) with pen head (moves down)
cx = x0
a(f'<g class="carriage"><g {R}>')
a(f'<rect class="ink" x="{cx-16}" y="{by-26}" width="32" height="22" rx="4" fill="{PAPER}"/>')
a(f'<g class="head"><path class="ink thin" d="M{cx} {by-4}V{yt-16}"/>'
  f'<path class="ink" d="M{cx-7} {yt-26}h14l-4 18h-6z" fill="{INK}"/><circle cx="{cx}" cy="{yt}" r="3" fill="{GREEN}"/></g>')
a('</g></g>')

# ---------- coffee mug ----------
mx = 1562
a(f'<g {R}><path class="ink" d="M{mx-22} 312h36v34a6 6 0 0 1-6 6h-24a6 6 0 0 1-6-6z" fill="#FFFFFF"/>'
  f'<path class="ink thin" d="M{mx+14} 320c12 0 12 18 0 18"/>'
  f'<text x="{mx-17}" y="340" font-family="{HAND}" font-weight="600" font-size="18" fill="{INK}">QA</text></g>')
for i, dx in enumerate((-10, 0)):
    a(f'<path class="ink thin steam" d="M{mx+dx-2} 304c-6-8 6-12 0-22" stroke="{MUTED}" style="animation-delay:{i*1.4}s"/>')

# ---------- robot reviewer ----------
rx = 1000  # centre
a(f'<g class="robot"><g {R}>')
# wheels/base
a(f'<rect class="ink" x="{rx-58}" y="318" width="116" height="30" rx="15" fill="#FFFFFF"/>')
for wx in (rx - 36, rx, rx + 36):
    a(f'<circle class="ink thin" cx="{wx}" cy="333" r="8"/>')
# body
a(f'<rect class="ink" x="{rx-50}" y="200" width="100" height="112" rx="16" fill="#FFFFFF"/>')
a(f'<rect class="ink thin" x="{rx-28}" y="222" width="56" height="34" rx="6"/>')
a(f'<path class="ink thin g" d="M{rx-18} 240l8-8 8 12 8-16 8 10"/>')  # tiny chart on chest
a(f'<circle class="ink thin" cx="{rx-20}" cy="284" r="5"/><circle class="ink thin" cx="{rx}" cy="284" r="5"/><circle cx="{rx+20}" cy="284" r="5" fill="{GREEN}"/>')
a(f'<path class="ink" d="M{rx} 200v-14"/>')  # neck
# left arm holding clipboard (towards viewer)
a(f'<path class="ink" d="M{rx-50} 222c-30 10-40 34-34 62"/>')
cbx, cby = rx - 128, 236
a(f'<rect class="ink" x="{cbx}" y="{cby}" width="78" height="100" rx="6" fill="#FFFFFF" transform="rotate(-8 {cbx+39} {cby+50})"/>')
a('</g>')
# clipboard content (rotated with board)
a(f'<g transform="rotate(-8 {cbx+39} {cby+50})">')
a(f'<rect class="ink thin" x="{cbx+26}" y="{cby-6}" width="26" height="12" rx="3" fill="{PAPER}" {R}/>')
for i in range(3):
    y = cby + 26 + i * 25
    a(f'<rect class="ink thin" x="{cbx+10}" y="{y-9}" width="14" height="14" rx="2" {R}/>'
      f'<path class="ink thin" d="M{cbx+32} {y-2}h34" stroke="{MUTED}" {R}/>'
      f'<path class="ink g tick t{i+1}" d="M{cbx+11} {y-2}l5 6 10-14" stroke-width="3"/>')
a('</g>')
# right arm pointing at board with magnifier
a(f'<g {R}><path class="ink" d="M{rx+50} 224c40-6 70-30 92-62"/>'
  f'<circle class="ink" cx="{rx+152}" cy="148" r="16" fill="#FFFFFF" fill-opacity=".6"/><path class="ink" d="M{rx+142} 160l-10 12"/></g>')
# head
a(f'<g class="rhead"><g {R}>')
a(f'<path class="ink thin" d="M{rx} 118v-22"/>')
a(f'<circle class="ink thin bulb" cx="{rx}" cy="90" r="7"/>')
a(f'<rect class="ink" x="{rx-48}" y="118" width="96" height="70" rx="18" fill="#FFFFFF"/>')
a(f'<rect class="ink thin" x="{rx-36}" y="130" width="72" height="44" rx="12" fill="{INK}"/>')
a(f'<path class="ink thin" d="M{rx-48} 150h-8M{rx+48} 150h8"/>')
a('</g>')
# eyes (no filter so they stay crisp)
a(f'<g class="calm"><ellipse class="eye" cx="{rx-14}" cy="152" rx="6" ry="7" fill="#9FF0CF"/>'
  f'<ellipse class="eye" cx="{rx+14}" cy="152" rx="6" ry="7" fill="#9FF0CF"/></g>')
a(f'<g class="happy"><path d="M{rx-21} 155q7-10 14 0M{rx+7} 155q7-10 14 0" fill="none" stroke="#9FF0CF" stroke-width="3" stroke-linecap="round"/></g>')
a('</g>')  # rhead
a('</g>')  # robot

# speech bubble
a(f'<g transform="translate(-118 -22)"><g class="bubble"><g {R}><path class="ink" d="M{rx+40} 70c0-22 18-30 70-30s74 8 74 30-22 30-74 30c-14 0-22 0-30-2l-26 16 8-20c-14-6-22-14-22-24z" fill="#FFFFFF"/></g>'
  f'<text x="{rx+66}" y="80" font-family="{HAND}" font-weight="600" font-size="30" fill="{GREEN}">verified!</text></g></g>')

a('</svg>')
open(OUT, "w").write("\n".join(s))
print(OUT, os.path.getsize(OUT), "bytes")
