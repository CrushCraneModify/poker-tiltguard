"""Writes the README hero in two flavours from one template:

  assets/banner.svg              animated SVG for the README (CSS keyframes only, no scripts, system font stack)
  design/marketing/banner.html   the same SVG on a page that names the app's rounded face, used to render assets/banner.png

Run from the repo root:  python design/marketing/gen_banner.py
"""
import math, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SYS = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"
APP = "'SF Pro Rounded',ui-rounded,'SF Pro',-apple-system,BlinkMacSystemFont,'Segoe UI Variable',system-ui,sans-serif"

BG, CARD, CARD2, TRACK = "#141210", "#1e1b18", "#272320", "#2c2724"
TEXT, TEXT2, TEXT3 = "#f4ede5", "#b8ada2", "#7c7268"
ACC, INK, CREAM = "#ffb38a", "#2a160b", "#e6dccf"

CX, CY = 1080, 200                  # ring centre
RO, RI = 128, 103                   # outer ring (time) and inner ring (stop-loss)
CO, CI = 2 * math.pi * RO, 2 * math.pi * RI
off = lambda c, frac: round(c * (1 - frac), 1)

# the loop: 1 h 30 m -> 1 h 42 m of a 2 h plan, stop-loss 21 -> 38 of 100 bb, three signals, then the break offer
TIMES = ["30", "34", "38", "42"]
STEPS = [(0, 10), (10, 20), (20, 30), (30, 96)]          # % of the loop each time label is shown; the first also 96-100
SIGNALS = [
    ("M2 5l5 5 3-3 6 6M12 13h4v-4", "3 big pots lost in 20 minutes", "21:50", 13),
    ("M9 4a6 6 0 1 0 .01 0M9 10l3-2.5M7 2h4", "Playing 40% faster than usual", "21:53", 24),
    ("M3 15V9M9 15V5M15 15V2", "VPIP up from 24 to 33 this hour", "21:55", 35),
]
PX, PW, PH = 566, 336, 52            # signal pills


def build(font: str) -> str:
    css = [
        f"text{{font-family:{font}}}",
        # the loop starts 5 s in, so the first thing a reader sees is the full state, not the empty one
        ".a{animation-duration:9s;animation-delay:-5s;animation-iteration-count:infinite;animation-timing-function:ease-in-out}",
        f".ro{{animation-name:ro}}@keyframes ro{{0%,4%{{stroke-dashoffset:{off(CO, .75)}}}38%,95%{{stroke-dashoffset:{off(CO, .85)}}}100%{{stroke-dashoffset:{off(CO, .75)}}}}}",
        f".ri{{animation-name:ri}}@keyframes ri{{0%,4%{{stroke-dashoffset:{off(CI, .21)}}}38%,95%{{stroke-dashoffset:{off(CI, .38)}}}100%{{stroke-dashoffset:{off(CI, .21)}}}}}",
    ]
    for i, (a, b) in enumerate(STEPS):
        if i == 0:
            css.append(f".n0{{animation-name:n0;animation-timing-function:step-end}}@keyframes n0{{0%{{opacity:1}}{b}%{{opacity:0}}96%,100%{{opacity:1}}}}")
        else:
            css.append(f".n{i}{{animation-name:n{i};animation-timing-function:step-end}}@keyframes n{i}{{0%{{opacity:0}}{a}%{{opacity:1}}{b}%,100%{{opacity:0}}}}")
    for i, (_, _, _, at) in enumerate(SIGNALS):
        css.append(f".s{i}{{animation-name:s{i}}}@keyframes s{i}{{0%,{at}%{{opacity:0;transform:translateY(10px)}}{at + 5}%,93%{{opacity:1;transform:translateY(0)}}97%,100%{{opacity:0;transform:translateY(0)}}}}")
    css.append(".bk{animation-name:bk}@keyframes bk{0%,46%{opacity:0;transform:translateY(10px)}51%,93%{opacity:1;transform:translateY(0)}97%,100%{opacity:0;transform:translateY(0)}}")

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="400" viewBox="0 0 1280 400" role="img" aria-labelledby="t d">',
         '  <title id="t">Tiltguard — free poker bankroll tracker and session guard</title>',
         '  <desc id="d">A session ring reaches 1 h 42 m of a planned 2 hours, three tilt signals arrive one by one and Tiltguard offers a 10-minute break.</desc>',
         '  <style>', *("    " + c for c in css), '  </style>',
         f'  <rect width="1280" height="400" fill="{BG}"/>',
         # brand
         f'  <circle cx="78" cy="70" r="14" fill="{ACC}"/><circle cx="78" cy="70" r="5.4" fill="{BG}"/>',
         f'  <text x="104" y="77" font-size="20" font-weight="600" fill="{TEXT}">Tiltguard</text>',
         # statement
         f'  <text x="62" y="176" font-size="46" font-weight="300" fill="{TEXT}">Play the session</text>',
         f'  <text x="62" y="232" font-size="46" font-weight="300" fill="{TEXT}">you planned.</text>',
         f'  <text x="64" y="280" font-size="17" fill="{TEXT2}">Free poker bankroll tracker and session guard</text>',
         f'  <text x="64" y="308" font-size="14" fill="{TEXT3}">Session timer · stop-loss · tilt signals · stake ladder</text>',
         f'  <text x="64" y="346" font-size="13" fill="{TEXT3}">Windows · macOS · Linux · open source</text>']
    # signals
    for i, (icon, title, tm, _) in enumerate(SIGNALS):
        y = 74 + i * (PH + 10); cy = y + PH / 2
        o += [f'  <g class="a s{i}">',
              f'    <rect x="{PX}" y="{y}" width="{PW}" height="{PH}" rx="{PH / 2}" fill="{CARD}"/>',
              f'    <circle cx="{PX + 26}" cy="{cy}" r="17" fill="{CARD2}"/>',
              f'    <path transform="translate({PX + 17} {cy - 9})" d="{icon}" fill="none" stroke="{ACC}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
              f'    <text x="{PX + 56}" y="{cy + 5}" font-size="15" font-weight="500" fill="{TEXT}">{title}</text>',
              f'    <text x="{PX + PW - 20}" y="{cy + 4.5}" font-size="12.5" text-anchor="end" fill="{TEXT3}">{tm}</text>',
              '  </g>']
    by = 74 + 3 * (PH + 10) + 6
    o += ['  <g class="a bk">',
          f'    <rect x="{PX}" y="{by}" width="232" height="46" rx="23" fill="{ACC}"/>',
          f'    <text x="{PX + 116}" y="{by + 28.5}" font-size="15" font-weight="600" text-anchor="middle" fill="{INK}">Take a 10-minute break</text>',
          f'    <text x="{PX + 258}" y="{by + 28.5}" font-size="15" fill="{TEXT2}">Not now</text>',
          '  </g>']
    # ring
    o += [f'  <circle cx="{CX}" cy="{CY}" r="{RO}" fill="none" stroke="{TRACK}" stroke-width="18"/>',
          f'  <circle class="a ro" cx="{CX}" cy="{CY}" r="{RO}" fill="none" stroke="{ACC}" stroke-width="18" stroke-linecap="round" '
          f'stroke-dasharray="{CO:.1f}" stroke-dashoffset="{off(CO, .85)}" transform="rotate(-90 {CX} {CY})"/>',
          f'  <circle cx="{CX}" cy="{CY}" r="{RI}" fill="none" stroke="{TRACK}" stroke-width="13"/>',
          f'  <circle class="a ri" cx="{CX}" cy="{CY}" r="{RI}" fill="none" stroke="{CREAM}" stroke-width="13" stroke-linecap="round" '
          f'stroke-dasharray="{CI:.1f}" stroke-dashoffset="{off(CI, .38)}" transform="rotate(-90 {CX} {CY})"/>']
    for i, m in enumerate(TIMES):
        o.append(f'  <text class="a n{i}" x="{CX}" y="{CY + 8}" font-size="46" font-weight="300" text-anchor="middle" fill="{TEXT}"'
                 f'{"" if i == len(TIMES) - 1 else " opacity=\"0\""}>1<tspan font-size="22" fill="{TEXT2}" dx="1">h</tspan><tspan dx="3">{m}</tspan>'
                 f'<tspan font-size="22" fill="{TEXT2}" dx="1">m</tspan></text>')
    o += [f'  <text x="{CX}" y="{CY + 36}" font-size="14" text-anchor="middle" fill="{TEXT2}">of 2 h you planned</text>', '</svg>']
    return "\n".join(o) + "\n"


(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets" / "banner.svg").write_text(build(SYS), encoding="utf-8")
html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tiltguard — banner (PNG source, generated by gen_banner.py)</title>
<style>html,body{{margin:0;width:1280px;height:400px;background:{BG}}} svg{{display:block}} svg text{{letter-spacing:.012em}}</style>
</head>
<body>
{build(APP)}</body>
</html>
"""
(ROOT / "design" / "marketing" / "banner.html").write_text(html, encoding="utf-8")
print("wrote assets/banner.svg and design/marketing/banner.html")
