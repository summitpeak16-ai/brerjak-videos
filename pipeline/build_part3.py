"""Brerjak Part 3 - 'day in the life of a trader' (hand-drawn style, ElevenLabs VO + hip-hop track)."""
import math, os, re, random, subprocess, sys
sys.path.insert(0, "/home/claude/short")
os.chdir("/home/claude/short")
import trader_room as tr          # gives P(); (re)writes the default svg, harmless
import make_short as ms
import chars as CH
ms.HOODIE = ('<path d="M-165 230 C-158 160 -120 122 -55 112 L55 112 C120 122 158 160 165 230 Z" fill="#7b8cff"/>'
             '<path d="M105 132 C135 158 155 195 165 230 L110 230 C115 200 114 165 105 132 Z" fill="#5f6fe6" stroke="none"/>'
             '<path d="M-70 108 C-60 160 60 160 70 108" fill="#6676ee"/>'
             '<path d="M-62 176 C-40 192 -12 190 -4 178 M62 176 C40 192 12 190 4 178" fill="none" stroke="#4f5bd0" stroke-width="5"/>'
             '<path d="M-22 150 L-26 205 M22 150 L26 205" stroke-width="4"/>'
             '<text x="0" y="226" font-family="Arial Black" font-size="34" text-anchor="middle" fill="#fff" stroke="none">HODL</text>')

FPS, W, H = 24, 1080, 1920
D = "/home/claude/short/p3"
P = tr.P

# ---------------- room layers ----------------
def load_inner(path):
    s = open(path).read()
    s = re.sub(r'<path d="M0 -125[^>]*/>', '', s)
    s = re.sub(r'<path d="M-40 -90[^>]*/>', '', s)
    s = re.sub(r'<path d="M[^"]*" fill="none" stroke="#2ecc71" stroke-width="5"/>', '', s)
    s = re.sub(r'<rect x="250" y="60"[^>]*/>\s*<text[^>]*>day of a trader:</text>', '', s)
    s = re.sub(r'<ellipse[^>]*filter="url\(#soft\)"[^>]*/>', '', s)
    return s[s.index('>', s.index('<svg')) + 1: s.rindex('</svg>')]

ROOM = {k: load_inner(f"{D}/room_{k}.svg") for k in ["m1_g1", "m2_g1", "m0_g0", "m2_g0_j0", "m0_g0_j0", "m0_g1_j0", "m2_g0_j0_nb", "m1_g0", "m2_g0", "m0_g0_j0_nb"]}
YETI = bool(os.environ.get("YETI"))
if YETI:   # studied style: dull, gritty room so the characters, cash and charts pop
    ROOM = {k: f'<g filter="url(#dull)">{v}</g>' for k, v in ROOM.items()}
GIRLS = load_inner(f"{D}/room_m0_g1_girls.svg")

# ---------------- hand-drawn look (same treatment as the restyled still) ----------------
SWAP = {"#b7abae": "#a99f9f", "#8f8583": "#857b76", "#3d7fe0": "#6f9bd1", "#7fb0f2": "#9dbbe0", "#8fd18a": "#9cc79a", "#6fbb6a": "#86b383", "#4e9a4a": "#6a9466",
        "#2f6b2c": "#4e6e4b", "#5aa055": "#78a274", "#2ecc71": "#5fb37a", "#b7abad": "#a99f9f", "#a2979a": "#958c8c",
        "#8f8582": "#857b76", "#6f8a7a": "#7d8f80", "#bfe6f5": "#b9dbe8", "#b06bff": "#9a7cc4", "#c0283f": "#b8505c",
        "#d6304a": "#c4505e", "#e5484d": "#c96a62", "#f2c230": "#d8b65a", "#c9971a": "#b8964a", "#e2b93b": "#cdb062"}

LUM = bool(os.environ.get("LUMINOUS"))
PRO = bool(os.environ.get("PRO"))
LUM_SWAP = {
    "#b7abad": "#3b1f6e", "#b7abae": "#3b1f6e", "#8f8583": "#1b2a4a", "#a2979a": "#2a1658", "#8f8582": "#1b2a4a", "#7d7370": "#2a3f6b", "#7c7072": "#6a4fd8",
    "#6f8a7a": "#ff2fb3", "#e9e6ea": "#ffd6f5", "#c9c4cc": "#ff7fd0", "#d8d3db": "#ffb0e6",
    "#4a4f66": "#22d3ff", "#3a3e52": "#109fd0", "#5a4a3c": "#6b34e8", "#3f342a": "#3d1aa8", "#4a3d31": "#5226c9",
    "#bfe6f5": "#00e5ff", "#c9971a": "#ffd400", "#3fa7e5": "#00b3ff", "#6d6466": "#ff2fb3",
    "#8fd18a": "#4dff9a", "#6fbb6a": "#22e07a", "#4e9a4a": "#14b85e", "#2f6b2c": "#0b6b37", "#5aa055": "#1fd16a",
    "#2ecc71": "#39ff88", "#3d7fe0": "#2f6bff", "#7fb0f2": "#8fb4ff", "#e5484d": "#ff3b5c", "#f2c230": "#ffd400",
    "#e8d9b8": "#fff1b8", "#c9b48a": "#ffcf5a", "#d6c49c": "#ffe08a", "#8ccbe6": "#39e6ff", "#6e6566": "#7c5cff",
    "#f1f1ee": "#fff6c9", "#d9c08a": "#ffd75a", "#c9ab6a": "#ffbe3a", "#26262e": "#141029", "#1d1d24": "#120d24",
}

import json as _json
MONEY_ITEMS = _json.load(open(f"{D}/room_m2_g0_j0_money.json"))
_MORDER = list(range(len(MONEY_ITEMS))); random.Random(5).shuffle(_MORDER)
def money_left(p):
    """floor money with a fraction p (0..1) already gone, stacks vanish one by one"""
    keep = set(_MORDER[int(round(len(MONEY_ITEMS) * p)):])
    return "".join(m for i, m in enumerate(MONEY_ITEMS) if i in keep)

def handdrawn(body):
    is_room = "#b7abad" in body
    body = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{max(2.6, float(m.group(1)) * ((1.0 if YETI else 1.45) if PRO else 0.55)):.2f}"', body)
    for k, v in (LUM_SWAP if LUM else SWAP).items():
        body = body.replace(k, v)
    if LUM and is_room:
        body += LED
    return body

def _line(pts, col, w):
    return '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
LED = (_line([P(0, 0, 470), P(0, 600, 470)], "#ff4fd8", 26).replace('/>', ' opacity="0.45"/>')
       + _line([P(0, 0, 470), P(0, 600, 470)], "#ffe1fb", 6)
       + _line([P(350, 472, 8), P(710, 472, 8)], "#22d3ff", 22).replace('/>', ' opacity="0.5"/>')
       + _line([P(350, 472, 8), P(710, 472, 8)], "#c9f6ff", 5))
random.seed(11)
GRIME = "".join(f'<path d="M{random.uniform(10,1070):.0f} {random.uniform(160,640):.0f} l{random.uniform(-3,3):.0f} {random.uniform(10,26):.0f}" '
                f'stroke="#6e6566" stroke-width="{random.uniform(1.4,2.6):.1f}" stroke-linecap="round" opacity="0.8"/>' for _ in range(26))
DEFS = ('<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="4" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="5.5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
        '<feColorMatrix in="d" type="saturate" values="0.62" result="s"/>'
        '<feColorMatrix in="s" type="matrix" values="0.93 0.04 0.03 0 0.02  0.03 0.92 0.04 0 0.015  0.03 0.05 0.88 0 0.01  0 0 0 1 0"/>'
        '</filter></defs>')
if LUM:
    _HEAD = ('<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%">'
             '<feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="4" result="n"/>'
             '<feDisplacementMap in="SourceGraphic" in2="n" scale="5.5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
             '<feColorMatrix in="d" type="saturate" values="1.3" result="s"/>')
    if PRO:
        _HEAD = ('<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%">'
                 '<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="1" seed="4" result="n"/>'
                 '<feDisplacementMap in="SourceGraphic" in2="n" scale="2" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                 '<feColorMatrix in="d" type="saturate" values="1.55" result="s0"/>'
                 '<feComponentTransfer in="s0" result="s"><feFuncR type="linear" slope="1.12" intercept="0.02"/>'
                 '<feFuncG type="linear" slope="1.12" intercept="0.02"/><feFuncB type="linear" slope="1.12" intercept="0.02"/></feComponentTransfer>')
    DEFS = (_HEAD +
            '<feGaussianBlur in="s" stdDeviation="9" result="b"/>'
            + (('<feColorMatrix in="b" type="matrix" values="0.2 0 0 0 0  0 0.2 0 0 0  0 0 0.2 0 0  0 0 0 1 0" result="bd"/>' if YETI else
                '<feColorMatrix in="b" type="matrix" values="0.46 0 0 0 0  0 0.46 0 0 0  0 0 0.46 0 0  0 0 0 1 0" result="bd"/>') if PRO else
               '<feColorMatrix in="b" type="matrix" values="0.55 0 0 0 0  0 0.55 0 0 0  0 0 0.55 0 0  0 0 0 1 0" result="bd"/>') +
            '<feBlend in="s" in2="bd" mode="screen"/>'
            '</filter>'
            '<filter id="dull" x="0" y="0" width="100%" height="100%" filterUnits="userSpaceOnUse">'
            '<feColorMatrix type="saturate" values="0.38"/>'
            '<feComponentTransfer><feFuncR type="linear" slope="0.8" intercept="0.03"/><feFuncG type="linear" slope="0.78" intercept="0.03"/>'
            '<feFuncB type="linear" slope="0.74" intercept="0.03"/></feComponentTransfer></filter></defs>')

UNDER = '<rect x="-50" y="-50" width="1200" height="1100" fill="#a39b9a"/><rect x="-50" y="1000" width="1200" height="1000" fill="#7f7672"/>'
UNDER_LUM = '<rect x="-50" y="-50" width="1200" height="1100" fill="#341b63"/><rect x="-50" y="1000" width="1200" height="1000" fill="#1b2a4a"/>'
def frame(scene_body, overlay_top="", tint=None, shake=0.0, zoom=1.0, zc=(640, 800)):
    cx, cy = zc
    tint_rect = f'<rect width="{W}" height="{H}" fill="{tint}"/>' if tint else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="14 25 1052 1870" width="{W}" height="{H}" '
            f'preserveAspectRatio="xMidYMid slice">{DEFS}'
            + (UNDER_LUM if LUM else UNDER) +
            f'<g transform="translate({shake:.1f},0) translate({cx},{cy}) scale({zoom:.4f}) translate({-cx},{-cy})">'
            f'<g filter="url(#rough)">{handdrawn(scene_body)}{GRIME}</g></g>{tint_rect}{overlay_top}</svg>')

# ---------------- animated bits ----------------
random.seed(3)
FALL = [(random.uniform(0, 1080), random.uniform(-1900, 0), random.uniform(220, 420), random.uniform(0, 360),
         random.uniform(-220, 220), random.uniform(0.8, 1.35)) for _ in range(60)]
def falling_bills(t, n):
    s = ""
    for (x0, y0, vy, r0, vr, sc) in FALL[:n]:
        y = (y0 + vy * (t + 1.5)) % 2100 - 120
        x = x0 + 30 * math.sin(t * 2 + x0)
        s += (f'<g transform="translate({x:.1f},{y:.1f}) rotate({r0 + vr * t:.1f}) scale({sc:.2f})">'
              '<rect x="-24" y="-12" width="48" height="24" rx="2" fill="#8fd18a" stroke="#2f6b2c" stroke-width="2.5"/>'
              '<rect x="-18" y="-7" width="36" height="14" fill="none" stroke="#5aa055" stroke-width="1.5"/>'
              '<circle r="5" fill="#5aa055"/></g>')
    return s

def smoke(t):
    bx, by = P(110, 312, 72)
    s = ""
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        s += (f'<path d="M{bx + 10 * math.sin(ph * 6 + k):.0f} {by - 120 - ph * 160:.0f} c-14 -14 10 -22 -2 -40 c-10 -14 8 -22 2 -36" '
              f'fill="none" stroke="#e8e8ee" stroke-width="{7 + 6 * ph:.1f}" stroke-linecap="round" opacity="{0.75 * (1 - ph):.2f}"/>')
    return s

def monitor(t, mode):
    pts = []
    for i in range(9):
        if mode == "up":
            h = 15 + 6 * i + 8 * math.sin(i * 1.7 + t * 7)
        elif mode == "moon":
            h = 10 + 10 * i * min(1, t / 1.2)
        else:                              # crash
            h = max(2, 85 - 10 * i * min(1, t / 0.6)) + 4 * math.sin(i * 2 + t * 9)
        pts.append(P(95 + i * 15, 26, 160 + h))
    col = "#e5484d" if mode == "crash" else "#2ecc71"
    return '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="5"/>'


# ---------------- forex trading screen on the monitor ----------------
def S2(x, y):                      # screen-space (0..1, 0..1) -> room point on the monitor face
    return P(222 - 134 * x, 26, 242 - 84 * y)
def quad(x0, y0, x1, y1, fill):
    pts = [S2(x0, y0), S2(x1, y0), S2(x1, y1), S2(x0, y1)]
    return '<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f' Z" fill="{fill}"/>'
def stext(x, y, txt, size, col, weight="bold"):
    X, Y = S2(x, y)
    return (f'<text transform="matrix(0.857,-0.514,0,1,{X:.1f},{Y:.1f})" font-family="Arial, sans-serif" font-weight="{weight}" '
            f'font-size="{size}" fill="{col}">{txt}</text>')
def forex(t, mode):
    s = quad(0, 0, 1, 1, "#0b1020") + quad(0, 0, 1, 0.14, "#151c33")
    for gy in (0.35, 0.55, 0.75):
        s += quad(0.02, gy, 0.78, gy + 0.006, "#1e2a48")
    # candle series per mode
    n = 11
    if mode == "up":
        base = [0.62 - 0.025 * i + 0.05 * math.sin(i * 1.9 + t * 3) for i in range(n)]
    elif mode == "moon":
        k = min(1, t / 1.0)
        base = [0.7 - 0.02 * i - (0.06 * (i - 6) * k if i > 6 else 0) for i in range(n)]
    elif mode == "decline":
        pd = t                                   # here t = decline progress 0..1
        base = []
        for i in range(n):
            m = 0.7 - 0.02 * i - (0.06 * (i - 6) if i > 6 else 0)
            w = max(0.0, min(1.0, (i - 2) / 8)) ** 1.2
            base.append(min(0.95, m + 0.62 * (pd ** 1.4) * w + 0.015 * math.sin(i * 2.3 + pd * 20)))
    else:
        k = min(1, t / 0.5)
        base = [0.42 + (0.05 * (i - 5) * k if i > 5 else 0.0) + 0.02 * math.sin(i * 2.3) for i in range(n)]
    price = 1.0842
    for i in range(n - 1):
        y0, y1 = base[i], base[i + 1]
        up = y1 < y0
        col = "#39ff88" if up else "#ff3b5c"
        if mode == "crash" and i > 4: col = "#ff3b5c"
        if mode == "moon" and i > 5: col = "#39ff88"
        if mode == "decline" and i > 9 - 7 * t: col = "#ff3b5c"
        xc = 0.06 + i * 0.07
        top, bot = min(y0, y1), max(y0, y1) + 0.015
        s += quad(xc - 0.004, max(0.16, top - 0.04), xc + 0.004, min(0.98, bot + 0.04), col)
        s += quad(xc - 0.022, max(0.16, top), xc + 0.022, min(0.98, bot), col)
    if mode == "moon": price = 1.0842 + 0.0350 * min(1, t / 1.0)
    if mode == "crash": price = 1.0842 - 0.0510 * min(1, t / 0.5)
    if mode == "decline": price = 1.1192 - 0.086 * t ** 1.4
    pcol = "#39ff88" if mode not in ("crash", "decline") else ("#ffb020" if mode == "decline" and t < 0.45 else "#ff3b5c")
    s += stext(0.03, 0.11, "EUR/USD", 13, "#e8ecff")
    s += stext(0.45, 0.11, f"{price:.4f}", 13, pcol)
    s += quad(0.81, 0.30, 0.98, 0.48, "#1fbf6a") + stext(0.835, 0.43, "BUY", 12, "#fff")
    s += quad(0.81, 0.55, 0.98, 0.73, "#e0364f") + stext(0.83, 0.68, "SELL", 12, "#fff")
    s += stext(0.81, 0.90, "x100", 11, "#ffd400")
    if mode == "crash" or (mode == "decline" and t > 0.75):
        s += ('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in [S2(0.40, 0.92), S2(0.62, 0.62), S2(0.48, 0.62), S2(0.48, 0.22), S2(0.32, 0.22), S2(0.32, 0.62), S2(0.18, 0.62)])
              + ' Z" fill="#ff2d4f" stroke="#111" stroke-width="3"/>')
    return s

# ---------------- celebration: Brerjak spun round + girls dancing ----------------
HOOD = "#7b8cff"
def jak_celebrate(t):
    bounce = -10 * abs(math.sin(t * math.pi / 0.5 * 1.0))
    rot = 5 * math.sin(t * math.pi / 0.5)
    fan = lambda x, y: (f'<g transform="translate({x},{y})">'
                        + "".join(f'<rect x="-14" y="-62" width="30" height="58" rx="3" fill="#8fd18a" stroke="#2f6b2c" stroke-width="3" transform="rotate({r})"/>' for r in (-30, -10, 10, 30))
                        + '</g>')
    arms = (fan(-195, -95) + fan(195, -95) +
            f'<path d="M-120 150 C-170 100 -200 30 -208 -60 L-172 -68 C-166 0 -140 70 -95 122 Z" fill="{HOOD}"/>'
            f'<path d="M120 150 C170 100 200 30 208 -60 L172 -68 C166 0 140 70 95 122 Z" fill="#5f6fe6"/>'
            f'<circle cx="-190" cy="-72" r="27" fill="{tr.FUR}"/><circle cx="190" cy="-72" r="27" fill="{tr.FUR}"/>')
    chair = ('<g stroke="#111" stroke-width="5"><rect x="-88" y="-95" width="176" height="200" rx="40" fill="#26262e"/>'
             '<path d="M-30 -85 L-30 95 M30 -85 L30 95" stroke="#b06bff" stroke-width="10"/></g>')
    return (f'<g transform="translate(742,{530 + bounce:.1f}) scale(1.25)">{chair}</g>'
            + ms.rabbit("win", 742, int(520 + bounce), 0.64, ms.HOODIE, rot=rot, extra=arms))

SKIN = "#f5e1d3"
import anatomy as AN
SKS = "#e9c7b4"
def _face(cx, cy, mood="happy", hair="#1b1b1f"):
    if mood == "happy":
        eyes = (f'<ellipse cx="{cx-14}" cy="{cy}" rx="7" ry="8" fill="#fff" stroke-width="2.5"/><ellipse cx="{cx+14}" cy="{cy}" rx="7" ry="8" fill="#fff" stroke-width="2.5"/>'
                f'<circle cx="{cx-13}" cy="{cy+2}" r="4" fill="#3a2a22" stroke="none"/><circle cx="{cx+15}" cy="{cy+2}" r="4" fill="#3a2a22" stroke="none"/>'
                f'<path d="M{cx-22} {cy-7} C{cx-17} {cy-13} {cx-9} {cy-13} {cx-5} {cy-7} M{cx+5} {cy-7} C{cx+9} {cy-13} {cx+17} {cy-13} {cx+22} {cy-7}" fill="none" stroke-width="3.5"/>')
        mouth = f'<path d="M{cx-11} {cy+20} C{cx-7} {cy+33} {cx+7} {cy+33} {cx+11} {cy+20} Z" fill="#a83a4a" stroke-width="2.5"/>'
    else:  # unimpressed
        eyes = (f'<path d="M{cx-22} {cy} L{cx-6} {cy} M{cx+6} {cy} L{cx+22} {cy}" stroke-width="3.5"/>'
                f'<path d="M{cx-22} {cy-10} L{cx-6} {cy-8} M{cx+6} {cy-8} L{cx+22} {cy-10}" stroke-width="2.5"/>')
        mouth = f'<path d="M{cx-9} {cy+24} L{cx+9} {cy+23}" stroke-width="3"/>'
    blush = (f'<circle cx="{cx-22}" cy="{cy+13}" r="6" fill="#f4a3a8" stroke="none" opacity="0.75"/>'
             f'<circle cx="{cx+22}" cy="{cy+13}" r="6" fill="#f4a3a8" stroke="none" opacity="0.75"/>')
    hoops = (f'<circle cx="{cx-34}" cy="{cy+18}" r="7" fill="none" stroke="#e2b93b" stroke-width="3"/>'
             f'<circle cx="{cx+34}" cy="{cy+18}" r="7" fill="none" stroke="#e2b93b" stroke-width="3"/>')
    return eyes + mouth + blush + hoops

def _figure(hair, dress, legs_svg, arms_back, arms_front, mood, sway):
    head = (f'<path d="M-46 -352 C-58 -410 46 -414 46 -352 C54 -316 56 -280 50 -250 L-52 -250 C-58 -282 -54 -318 -46 -352 Z" fill="{hair}"/>'
            f'<ellipse cx="0" cy="-345" rx="37" ry="42" fill="{SKIN}"/>'
            f'<path d="M-38 -352 C-38 -396 38 -398 38 -350 C20 -372 -18 -374 -38 -352 Z" fill="{hair}"/>' + _face(0, -345, mood))
    body = (f'<path d="{AN.torso((0, -300), (0, -262), (0, -222), (0, -168), (0, -132), w=(12, 27, 17, 31, 28))}" fill="{dress}"/>'
            f'<path d="M-14 -298 C-8 -306 8 -306 14 -298 C8 -290 -8 -290 -14 -298 Z" fill="{SKIN}"/>'
            '<path d="M-12 -262 C-8 -248 -8 -236 -10 -226 M18 -186 C24 -170 26 -156 24 -142" fill="none" stroke="#7a7f95" stroke-width="3" opacity="0.6"/>')
    return (arms_back + legs_svg + f'<g transform="rotate({sway:.1f} 0 -150)">' + body + arms_front + head + '</g>')

def dancer(x, y, sc, hair, dress, t, phase, lean):
    sway = 7 * math.sin(t * 2 * math.pi / 0.5 + phase)
    bob = -12 * abs(math.sin(t * math.pi / 0.5 + phase))
    up = math.sin(t * 2 * math.pi / 0.5 + phase) > 0
    hy = -392 if up else -366
    legs = (f'<path d="{AN.leg((-16, -150), (-22, -78), (-24, -12), thigh=20, knee_w=10, calf=11, ankle_w=6)}" fill="{SKS}"/>'
            f'<path d="{AN.leg((16, -150), (22, -78), (24, -12), thigh=20, knee_w=10, calf=11, ankle_w=6)}" fill="{SKIN}"/>'
            '<path d="M-38 -10 L-12 -12 L-10 2 L-40 4 Z" fill="#111"/><path d="M12 -12 L38 -10 L40 4 L10 2 Z" fill="#111"/>')
    fan = (f'<g transform="translate(78,{hy - 18})">'
           + "".join(f'<rect x="-12" y="-50" width="28" height="50" rx="3" fill="#8fd18a" stroke="#2f6b2c" stroke-width="3" transform="rotate({r})"/>' for r in (-25, -5, 15))
           + '</g>')
    arms = (f'<path d="{AN.arm((-26, -290), (-62, -330), (-78, hy + 6))}" fill="{SKIN}"/><circle cx="-78" cy="{hy}" r="11" fill="{SKIN}"/>'
            + fan + f'<path d="{AN.arm((26, -290), (62, -330), (72, hy + 6))}" fill="{SKIN}"/><circle cx="72" cy="{hy}" r="11" fill="{SKIN}"/>')
    return (f'<g transform="translate({x},{y + bob:.1f}) rotate({lean}) scale({sc})" stroke="#111" stroke-width="5" stroke-linejoin="round">'
            + _figure(hair, dress, legs, "", arms, "happy", sway) + '</g>')

def jak_plead(t, d):
    k = min(1, t / 0.4)
    lean = -12 * k + 3 * math.sin(t * 18)
    arms = [((-140, -250), (-210, -260)), ((-60, -210), (-160, -214))]
    bill = ('<g transform="translate(-226,-274) rotate(-15)"><rect x="-30" y="-15" width="60" height="30" rx="3" fill="#8fd18a" stroke-width="4"/>'
            '<circle r="6" fill="#5aa055" stroke="none"/></g>')
    return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface("panic"), CH.SEAT_LEGS, arms, top=bill + CH.sweat(3, t), paws_front=True), JX, 866, 1.05, lean)

def walker(x, y, sc, hair, dress, t, phase, wave=False, phone=False):
    """girl walking off to the left (mirrored), unimpressed; optional wave goodbye or phone"""
    step = math.sin(t * 2 * math.pi / 0.55 + phase)
    bob = -8 * abs(step)
    k1, k2 = 22 * step, -22 * step
    legs = (f'<path d="{AN.leg((-14, -150), (-14 + k1 * 0.6, -78), (-14 + k1, -12), thigh=20, knee_w=10, calf=11, ankle_w=6)}" fill="{SKS}"/>'
            f'<path d="M{-30 + k1:.0f} -10 L{-2 + k1:.0f} -12 L{0 + k1:.0f} 2 L{-30 + k1:.0f} 4 Z" fill="#111"/>'
            f'<path d="{AN.leg((14, -150), (14 + k2 * 0.6, -78), (14 + k2, -12), thigh=20, knee_w=10, calf=11, ankle_w=6)}" fill="{SKIN}"/>'
            f'<path d="M{2 + k2:.0f} -12 L{30 + k2:.0f} -10 L{30 + k2:.0f} 4 L{0 + k2:.0f} 2 Z" fill="#111"/>')
    back_arm = f'<path d="{AN.arm((-26, -290), (-32, -232), (-28, -182))}" fill="{SKS}"/><circle cx="-28" cy="-178" r="10" fill="{SKIN}"/>'
    if wave:
        wy = -392 + 12 * math.sin(t * 14)
        front_arm = f'<path d="{AN.arm((26, -290), (60, -330), (70, wy + 6))}" fill="{SKIN}"/><circle cx="70" cy="{wy:.0f}" r="11" fill="{SKIN}"/>'
    else:
        front_arm = f'<path d="{AN.arm((26, -290), (40, -236), (34, -196))}" fill="{SKIN}"/>'
        if phone:
            front_arm += '<rect x="22" y="-226" width="20" height="34" rx="4" fill="#111"/>'
        front_arm += f'<circle cx="34" cy="-194" r="10" fill="{SKIN}"/>'
    return (f'<g transform="translate({x:.1f},{y + bob:.1f}) scale({-sc},{sc})" stroke="#111" stroke-width="5" stroke-linejoin="round">'
            + _figure(hair, dress, legs, back_arm, front_arm, "meh", 0) + '</g>')

# ---------------- balance HUD, crash arrows, head-grab panic ----------------
B_SLIDE0, B_CRASH0, B_ZERO = 13.6, 15.4, 16.6
def balance(T):
    if T < 7.1:
        return 4200 + 650 * (T / 7.1) + 12 * math.sin(T * 3)
    if T < 8.6:
        k = (T - 7.1) / 1.5; k = 1 - (1 - k) ** 3
        return 4850 + (420000 - 4850) * k
    if T < B_SLIDE0:
        return 420000 + 1800 * math.sin((T - 8.6) * 4)
    if T < B_CRASH0:
        k = (T - B_SLIDE0) / (B_CRASH0 - B_SLIDE0)
        return 420000 + 1800 * math.sin((T - 8.6) * 4) - 120000 * k ** 1.6 + 4000 * math.sin(T * 11) * k
    if T < B_ZERO:
        k = (T - B_CRASH0) / (B_ZERO - B_CRASH0)
        return max(0.0, 300000 * (1 - k ** 1.8) + 6000 * math.sin(T * 17) * (1 - k))
    return 0.0

def decline_p(T):
    """market decline progress 0..1 from the first wobble to the bottom"""
    return max(0.0, min(1.0, (T - B_SLIDE0) / (B_ZERO - B_SLIDE0)))

def hud(T):
    b = balance(T)
    slide = B_SLIDE0 <= T < B_CRASH0
    crash = B_CRASH0 <= T < B_ZERO
    zero = T >= B_ZERO
    if zero:
        col = "#ff3b5c" if int(T * 3) % 2 == 0 else "#ff8a9c"
    elif crash:
        col = "#ff3b5c"
    elif slide:
        col = "#ffb020" if (T - B_SLIDE0) < 0.9 else ("#ff3b5c" if int(T * 6) % 2 else "#ffb020")
    else:
        col = "#39ff88"
    down = slide or crash or zero
    arrow = ("M0 22 L18 -4 L6 -4 L6 -20 L-6 -20 L-6 -4 L-18 -4 Z" if down else "M0 -20 L18 6 L6 6 L6 22 L-6 22 L-6 6 L-18 6 Z")
    sh = (6 * math.sin(T * 70)) if crash else ((2 * math.sin(T * 50) * (T - B_SLIDE0) / 1.5) if slide else 0)
    return (f'<g transform="translate({540 + sh:.1f},60)">'
            '<rect x="-300" y="0" width="600" height="150" rx="34" fill="#0b0f22" fill-opacity="0.88" stroke="#111" stroke-width="5"/>'
            f'<rect x="-300" y="0" width="600" height="150" rx="34" fill="none" stroke="{col}" stroke-width="4" opacity="0.8"/>'
            '<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" font-size="28" fill="#9aa3c7" letter-spacing="4">BALANCE</text>'
            f'<text x="10" y="122" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="68" fill="{col}">${b:,.2f}</text>'
            f'<path d="{arrow}" transform="translate(-250,98)" fill="{col}"/></g>')

def red_arrows(t):
    s = ""
    random.seed(21)
    for k in range(9):
        x = 90 + k * 115 + random.uniform(-20, 20)
        speed = random.uniform(900, 1400)
        y = -200 + ((t * speed + k * 260) % 2300)
        sc = random.uniform(0.8, 1.5)
        s += (f'<path d="M0 90 L70 0 L28 0 L28 -110 L-28 -110 L-28 0 L-70 0 Z" transform="translate({x:.0f},{y:.0f}) scale({sc:.2f})" '
              'fill="#ff2d4f" stroke="#111" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>')
    pulse = 1 + 0.12 * math.sin(t * 16)
    s += (f'<path d="M0 230 L190 0 L80 0 L80 -260 L-80 -260 L-80 0 L-190 0 Z" transform="translate(540,1080) scale({pulse:.3f})" '
          'fill="#ff2d4f" stroke="#111" stroke-width="12" stroke-linejoin="round" opacity="0.85"/>')
    return s

def jak_headgrab(t):
    amp = 2 + 6 * min(1, t / 0.8)
    jit = amp * math.sin(t * 40)
    arms = [((-120, -282), (-64, -356)), ((120, -282), (64, -356))]
    marks = ('<path d="M-130 -470 L-160 -500 M130 -470 L160 -500 M0 -540 L0 -580" stroke="#ff3b5c" stroke-width="9"/>'
             + CH.sweat(6, t))
    s = CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface("panic"), CH.SEAT_LEGS, arms, top=marks, ears_up=True, paws_front=True),
                                             JX + jit, 866, 1.05, 2 * math.sin(t * 33))
    if t < 0.7:                                       # phone slips and falls
        k = t / 0.7
        s += CH.PHONE_J.format(x=JX + 30 + 60 * k, y=640 + 330 * k * k, r=40 + 400 * k, c="#ff3b5c")
    return s

def jak_onemore(t, d):
    """quick smug 'one more' toward camera, then he turns to check the chart - panic builds while it slides"""
    if t < 0.45:
        arms = [((-96, -200), (-80, -110)), ((110, -290), (150, -360))]       # finger up: "one more"
        return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface("smirk"), CH.SEAT_LEGS, arms), JX, 866, 1.05, 2)
    p = min(1.0, (t - 0.45) / (d - 0.45))
    if t >= BANG0:                               # rage-banging the desk as it keeps dropping
        cyc = ((t - BANG0) / 0.34) % 1.0
        return CH.jak_back(t, p, bang=cyc) + CH.bang_fx(cyc, int((t - BANG0) / 0.34))
    return CH.jak_back(t, p)

BANG0 = 1.0
def bang_shake(t):
    if t < BANG0:
        return 0.0
    cyc = ((t - BANG0) / 0.34) % 1.0
    return 14 * math.exp(-(cyc - 0.74) * 18) * math.sin(cyc * 90) if cyc >= 0.74 else 0.0

# ---------------- final wide shot: walks to bed crying, lights out ----------------
from sheet import EAR_L, EAR_R_BENT, HEAD as SHEAD, face as sface
PANTS = "#4a4f5c"
def jak_walk(fx, fy, sc, t):
    step = math.sin(t * 2 * math.pi / 0.7)
    sob = 3 * math.sin(t * 25)
    by = fy - 430 * sc
    k = 28 * step
    legs = [((-26 + k * 0.5, -40), (-24 + k, 40)), ((26 - k * 0.5, -40), (24 - k, 40))]
    arms = [((-84, -250), (-40, -330)), ((80, -196), (80 - k * 0.6, -100))]       # wiping tears, other arm swinging
    scf = sc / 0.62 * 1.1
    drops = ""
    for kk in range(6):
        ph = (t * 1.5 + kk / 6) % 1.0
        side = -1 if kk % 2 else 1
        drops += (f'<path d="M{fx + side * (55 + 18 * ph) * sc / 0.5:.0f} {by + 10 + ph * 200:.0f} c-6 10 -6 18 0 19 c6 -1 6 -9 0 -19 Z" '
                  'fill="#8ccbe6" stroke="#111" stroke-width="2"/>')
    return CH.jak_wrap(CH.jak_full(sface("panic"), legs=legs, arms=arms), fx, fy - 58 * scf + sob - 6 * abs(step), scf, rot=3 * step) + drops

def jak_in_bed(t, drop):
    sob = math.sin(t * 22)
    hx, hy = P(445, 72, 120)
    fx_, fy_ = P(445, 400, 100)
    mx, my = (hx + fx_) / 2 + 30, (hy + fy_) / 2 + 10
    ang = math.degrees(math.atan2(fy_ - hy, fx_ - hx))
    wet = 18 + 30 * min(1, t / 2.5)
    head = (f'<g transform="translate({hx + 40:.0f},{hy - 18 - drop:.0f}) rotate({-38 + 2 * sob:.1f}) scale(0.56)" stroke="#111" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">'
            + EAR_L + EAR_R_BENT + SHEAD + sface("panic") + '</g>')
    # his body is a soft rise UNDER the full-bed duvet (same fabric, quilting runs over it)
    shape = "M-210 10 C-205 -50 -120 -66 -40 -60 C60 -56 150 -50 205 -20 C232 2 222 40 190 48 C80 60 -100 60 -190 48 C-215 42 -215 28 -210 10 Z"
    lines = "".join(f'<path d="M{x0} 80 L{x0 + 120} -80 M{x0} -80 L{x0 + 120} 80" stroke="#8d5ae6" stroke-width="4"/>' for x0 in range(-300, 300, 60))
    gems = "".join(f'<path d="M{x0 + 60} -9 l7 9 l-7 9 l-7 -9 Z" fill="#eafcff" stroke="#111" stroke-width="2.5"/>' for x0 in range(-240, 200, 60))
    lump = (f'<g transform="translate({mx:.0f},{my - drop:.0f}) rotate({ang:.1f}) scale(1,{1 + 0.04 * sob:.3f})">'
            f'<clipPath id="lumpc"><path d="{shape}"/></clipPath>'
            f'<path d="{shape}" fill="#3a1670" transform="translate(0,14)" opacity="0.55"/>'        # soft shadow on the duvet
            f'<path d="{shape}" fill="#6630b8"/>'
            f'<g clip-path="url(#lumpc)">{lines}{gems}'
            '<ellipse cx="-20" cy="-36" rx="170" ry="18" fill="#ffffff" opacity="0.10"/></g></g>')
    # turned-down cuff of the duvet pulled up to his chin, across the whole bed
    cuff = [P(350, 84, 116), P(712, 84, 116), P(712, 112, 114), P(350, 112, 114)]
    lump += (f'<path d="{_pp(cuff)}" fill="#7a3fd0" stroke="#111" stroke-width="5"/>'
             + "".join(f'<path d="M{a:.0f} {c:.0f} L{a2:.0f} {c2:.0f}" stroke="#a578f0" stroke-width="3"/>'
                       for (a, c), (a2, c2) in [(P(u, 88, 116), P(u, 110, 114)) for u in range(370, 712, 40)]))
    wetspot = f'<ellipse cx="{hx - 40:.0f}" cy="{hy + 18:.0f}" rx="{wet * 1.6:.0f}" ry="{wet * 0.7:.0f}" fill="#8ccbe6" opacity="0.8"/>'
    drops = ""
    for k in range(5):
        ph = (t * 1.3 + k / 5) % 1.0
        drops += (f'<path d="M{hx - 10 - 35 * ph:.0f} {hy - 5 + 18 * ph:.0f} c-5 8 -5 14 0 15 c5 -1 5 -7 0 -15 Z" fill="#8ccbe6" stroke="#111" stroke-width="2"/>')
    return wetspot + lump + head + drops

def _pp(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
def duvet(t=0):
    """fluffy diamond-quilted duvet covering the whole queen bed"""
    u0, u1, v0, v1, h = 350, 712, 84, 474, 112
    top = [P(u0, v0, h), P(u1, v0, h), P(u1, v1, h - 2), P(u0, v1, h - 2)]
    s = f'<g stroke="#111" stroke-width="5" stroke-linejoin="round">'
    # drapes with puffy scalloped hems
    du = [P(u1, v0, h), P(u1, v1, h - 2), P(u1 + 6, v1, 48), P(u1 + 6, v0, 52)]
    dv = [P(u0, v1, h - 2), P(u1, v1, h - 2), P(u1, v1 + 6, 48), P(u0, v1 + 6, 48)]
    s += f'<path d="{_pp(du)}" fill="#3a1670"/><path d="{_pp(dv)}" fill="#4a1d86"/>'
    for k in range(9):
        x, y = P(u1 + 6, v0 + (v1 - v0) * (k + 0.5) / 9, 50)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="24" ry="13" fill="#3a1670"/>'
    for k in range(9):
        x, y = P(u0 + (u1 - u0) * (k + 0.5) / 9, v1 + 6, 48)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="24" ry="13" fill="#4a1d86"/>'
    s += f'<path d="{_pp(top)}" fill="#5b26a8"/>'
    # diamond quilting + gems at every crossing
    clip = _pp(top)
    s += f'<clipPath id="duv"><path d="{clip}"/></clipPath><g clip-path="url(#duv)">'
    step = 60
    for c in range(-8, 16):
        a, b2 = P(u0 + c * step, v0, h), P(u0 + c * step + 420, v0 + 420, h)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b2[0]:.0f} {b2[1]:.0f}" stroke="#8d5ae6" stroke-width="4"/>'
        a, b2 = P(u0 + c * step, v0, h), P(u0 + c * step - 420, v0 + 420, h)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b2[0]:.0f} {b2[1]:.0f}" stroke="#8d5ae6" stroke-width="4"/>'
    for i in range(-8, 16):
        for j in range(0, 8):
            uu, vv = u0 + i * step + j * step / 2 * 0 + (j % 2) * step / 2, v0 + j * step / 2
            uu = u0 + (i + (j % 2) * 0.5) * step
            if u0 < uu < u1 and v0 < vv < v1:
                x, y = P(uu, vv, h)
                tw = 0.6 + 0.4 * math.sin(t * 5 + i * 1.7 + j)
                s += (f'<path d="M{x:.0f} {y - 9:.0f} L{x + 7:.0f} {y:.0f} L{x:.0f} {y + 9:.0f} L{x - 7:.0f} {y:.0f} Z" fill="#eafcff" stroke-width="2.5"/>'
                      f'<path d="M{x - 13 * tw:.0f} {y:.0f} L{x + 13 * tw:.0f} {y:.0f} M{x:.0f} {y - 13 * tw:.0f} L{x:.0f} {y + 13 * tw:.0f}" stroke="#ffffff" stroke-width="2" opacity="{tw:.2f}"/>')
    s += '</g>'
    # fluffy highlight puffs
    for (uu, vv) in [(420, 200), (560, 300), (640, 160), (470, 400)]:
        x, y = P(uu, vv, h)
        s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="60" ry="22" fill="#ffffff" opacity="0.08" stroke="none"/>'
    s += f'<path d="{clip}" fill="none" stroke="#111" stroke-width="6"/></g>'
    return s

def bed_scene(t):
    WALK = 1.7
    base = ROOM["m0_g0_j0"] + duvet(t) + forex(1, "crash") + smoke(t)
    if t < WALK:
        e = t / WALK
        e = e * e * (3 - 2 * e)
        sx0, sy0 = 760, 760
        sx1, sy1 = 640, 1160
        return base + jak_walk(sx0 + (sx1 - sx0) * e, sy0 + (sy1 - sy0) * e, 0.62, t)
    tb = t - WALK
    drop = 40 * max(0, 1 - tb / 0.18)          # little flop into bed
    return base + jak_in_bed(tb, drop)

def lights_out(t, t_off=4.0):
    if t < t_off:
        return ""
    a = min(0.9, (t - t_off) / 0.12 * 0.9)
    hx, hy = P(445, 72, 120)
    glints = ""
    for k in range(3):
        ph = (t * 1.3 + k / 3) % 1.0
        glints += (f'<circle cx="{hx - 10 - 35 * ph:.0f}" cy="{hy - 5 + 18 * ph:.0f}" r="5" fill="#bff6ff" opacity="{0.9 * (1 - ph):.2f}"/>')
    return f'<rect x="-50" y="-50" width="1200" height="2050" fill="#05030c" fill-opacity="{a:.2f}"/>' + (glints if a > 0.5 else "")


# ---------------- extended celebration: cheer -> bong rip -> make it rain ----------------
def bong_svg(x, y, sc=1.0, rot=0, bubbling=False, t=0):
    bub = ""
    if bubbling:
        for k in range(5):
            ph = (t * 3 + k / 5) % 1.0
            bub += f'<circle cx="{-14 + 7 * k:.0f}" cy="{-8 - 30 * ph:.0f}" r="{3 + 2 * ph:.1f}" fill="#ffffff" stroke="none" opacity="{1 - ph:.2f}"/>'
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="4" stroke-linejoin="round">'
            '<path d="M-26 0 C-34 -12 -30 -34 -12 -42 L-10 -110 L10 -110 L12 -42 C30 -34 34 -12 26 0 Z" fill="#cfeef8" fill-opacity="0.85"/>'
            '<path d="M-29 -14 C-20 -8 20 -8 29 -14 C30 -6 28 -2 26 0 L-26 0 C-28 -2 -30 -6 -29 -14 Z" fill="#7fc7e0" stroke="none"/>'
            + bub +
            '<path d="M-26 0 C-34 -12 -30 -34 -12 -42 L-10 -110 L10 -110 L12 -42 C30 -34 34 -12 26 0 Z" fill="none"/>'
            '<path d="M-14 -118 L14 -118 L10 -110 L-10 -110 Z" fill="#cfeef8"/>'
            '<path d="M-10 -40 L-34 -62" stroke-width="7"/><path d="M-30 -58 L-46 -74 L-32 -84 L-22 -66 Z" fill="#7fc7e0"/>'
            '<path d="M-4 -100 L-4 -50" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/></g>')

def arm(x0, y0, x1, y1, col):
    return (f'<path d="M{x0} {y0} L{x1:.0f} {y1:.0f}" stroke="#111" stroke-width="56" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x0} {y0} L{x1:.0f} {y1:.0f}" stroke="{col}" stroke-width="42" stroke-linecap="round" fill="none"/>'
            f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="27" fill="{tr.FUR}"/>')

def cashfan(x, y, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot})">'
            + "".join(f'<rect x="-14" y="-62" width="30" height="58" rx="3" fill="#8fd18a" stroke="#2f6b2c" stroke-width="3" transform="rotate({r})"/>' for r in (-30, -10, 10, 30))
            + '</g>')

JX, JY, JS = 742, 520, 0.64
GIRL_TARGETS = [(505, 600), (985, 585)]
CHEER, RIP, EXHALE, THROW = 2.0, 2.9, 3.7, 6.0

def jak_party(t):
    bounce = -10 * abs(math.sin(t * math.pi / 0.5))
    if t < CHEER:                                   # cheering in the chair, both fans up
        rot = 4 * math.sin(t * math.pi / 0.5)
        arms = [((-112, -300), (-124, -392)), ((112, -300), (124, -392))]
        top = CH.cash_local(-124, -404, -10) + CH.cash_local(124, -404, 10)
        return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface("win"), CH.SEAT_LEGS, arms, top=top), JX, 866 + bounce, 1.05, rot), True
    if t < EXHALE:                                  # stands up: bong rip, then the big exhale
        hit = t < RIP
        if hit:
            arms = [((-70, -214), (-30, -186)), ((74, -206), (34, -166))]
            top = bong_svg(4, -150, 1.15, 0, bubbling=True, t=t)
            face = "deadpan"
        else:
            arms = [((-96, -300), (-88, -384 + 10 * math.sin(t * 14))), ((96, -190), (100, -140))]
            top = bong_svg(100, -64, 1.0, 6)
            face = "win"
        sway = 3 * math.sin(t * 6)
        return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_full(sface(face), arms=arms, top=top), JX, 905 - 58 * 1.05, 1.05, rot=sway), False
    # make it rain from the chair: alternate throwing at each girl
    tt = t - EXHALE
    cyc = (tt / 0.36) % 2
    lf = min(1, cyc) if cyc < 1 else max(0, 2 - cyc)
    lw = (-120 - 80 * lf, -250 - 80 * lf)
    rw = (120 + 80 * (1 - lf), -250 - 80 * (1 - lf))
    arms = [((-110, -250), lw), ((110, -250), rw)]
    top = CH.cash_local(lw[0], lw[1] - 8, -40) + CH.cash_local(rw[0], rw[1] - 8, 40)
    return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface("win"), CH.SEAT_LEGS, arms, top=top), JX, 866 + bounce, 1.05, 3 * math.sin(tt * 9)), True

def exhale_cloud(t):
    if t < RIP or t > EXHALE + 1.4:
        return ""
    a = t - RIP
    mx, my = JX, 606
    s = ""
    for k in range(7):
        r = 20 + 70 * min(1, a / 0.8) * (0.6 + 0.12 * k)
        ox = 40 + 55 * k * min(1, a / 0.7)
        oy = -30 - 28 * k * min(1, a / 0.7) - 40 * a
        op = max(0, 0.85 - 0.45 * max(0, a - 0.8))
        s += f'<circle cx="{mx + ox:.0f}" cy="{my + oy:.0f}" r="{r:.0f}" fill="#eeeef6" opacity="{op:.2f}"/>'
    return s

def thrown_bills(t):
    if t < EXHALE:
        return ""
    s = ""
    n = int((t - EXHALE) / 0.07) + 1
    for i in range(n):
        ts = EXHALE + i * 0.07
        a = (t - ts) / 0.75
        if a < 0 or a > 1:
            continue
        side = i % 2
        sx = JX + (-260 if side == 0 else 260) * JS
        sy = JY + 20 * JS
        tx, ty = GIRL_TARGETS[side]
        tx += ((i * 37) % 120) - 60
        x = sx + (tx - sx) * a
        y = sy + (ty - sy) * a - 160 * 4 * a * (1 - a)
        s += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({(i * 47 + t * 500) % 360:.0f})">'
              '<rect x="-24" y="-12" width="48" height="24" rx="2" fill="#8fd18a" stroke="#2f6b2c" stroke-width="2.5"/>'
              '<circle r="5" fill="#5aa055"/></g>')
    return s

GB0, GB1, GB2 = 3.9, 4.8, 5.8          # brunette: grab bong, hit, exhale
def girl_exhale(t):
    if not (GB1 <= t < GB2 + 0.6):
        return ""
    a = t - GB1
    mx, my = 985, 915 - 74 - 322 * 0.7
    s = ""
    for k in range(6):
        r = 14 + 46 * min(1, a / 0.7) * (0.6 + 0.12 * k)
        s += (f'<circle cx="{mx - 30 - 40 * k * min(1, a / 0.6):.0f}" cy="{my - 20 - 24 * k * min(1, a / 0.6) - 30 * a:.0f}" r="{r:.0f}" '
              f'fill="#eeeef6" opacity="{max(0, 0.85 - 0.5 * max(0, a - 0.7)):.2f}"/>')
    return s

def surge_scene(t):
    jak, table_bong = jak_party(t)
    if GB0 <= t < GB2:
        table_bong = False
    body = (ROOM["m0_g0_j0_nb"] + money_left(0)) if YETI else ROOM["m2_g0_j0_nb"]
    body += forex(t, "moon")
    if table_bong:
        bx, by = P(110, 312, 72)
        body += bong_svg(bx, by) + smoke(t)
    body += (jak + exhale_cloud(t)
             + CH.dancer(505, 930, True, t, 0.0, 9)
             + (CH.bong_girl(985, 915, t, False, bong_svg, "hit" if t < GB1 else "exhale") if GB0 <= t < GB2 else CH.dancer(985, 915, False, t, 1.6, -9))
             + girl_exhale(t)
             + thrown_bills(t))
    return body

# ---------------- neon-in-the-dark + sleep ----------------
NEON_DEFS = '<defs><filter id="ng" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="7"/></filter></defs>'
def _poly(pts, close=False):
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + (" Z" if close else "")
NEON_SHAPES = [
    (_poly([P(355, 22, 100), P(595, 22, 100), P(595, 465, 100), P(355, 465, 100)], True), "#ff4fd8"),
    (_poly([P(600, 20, 0), P(600, 470, 0), P(350, 470, 0)]), "#22e5ff"),
    (_poly([P(600, 470, 0), P(600, 470, 100)]) + " " + _poly([P(600, 20, 0), P(600, 20, 100)]) + " " + _poly([P(350, 470, 0), P(350, 470, 100)]), "#22e5ff"),
    (_poly([P(350, 0, 190), P(600, 0, 190), P(600, 20, 190)]), "#b36bff"),
    (_poly([P(40, 0, 135), P(260, 0, 135), P(260, 130, 135), P(40, 130, 135)], True), "#b36bff"),
    (_poly([P(560, 400), P(820, 400), P(820, 800), P(560, 800)], True), "#ff2fd0"),
    (_poly([P(0, 60, 160), P(0, 300, 160), P(0, 300, 400), P(0, 60, 400)], True), "#22e5ff"),
    (_poly([P(330, 0, 260), P(500, 0, 260), P(500, 0, 400), P(330, 0, 400)], True), "#ffd84a"),
    (_poly([P(900, 0, 470), P(0, 0, 470), P(0, 600, 470)]), "#ff4fd8"),
    (_poly([P(268, 90, 0), P(318, 90, 0), P(318, 90, 115), P(268, 90, 115)], True), "#b36bff"),
]
def neon_dark(t_since):
    a = min(0.86, t_since / 0.12 * 0.86)
    s = f'<rect x="-100" y="-100" width="1300" height="2200" fill="#05030c" fill-opacity="{a:.2f}"/>'
    if a < 0.5:
        return s
    s += NEON_DEFS
    flick = 0.85 + 0.15 * math.sin(t_since * 9)
    for d, col in NEON_SHAPES:
        s += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="40" opacity="{0.55 * flick:.2f}" filter="url(#ng)"/>'
              f'<path d="{d}" fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.7"/>')
    # monitor glows red in the dark
    s += quad(0, 0, 1, 1, "#ff2d4f").replace('/>', ' opacity="0.35" filter="url(#ng)"/>')
    for fh in (35, 75):
        fx_, fy_ = P(293, 90, fh)
        s += f'<ellipse cx="{fx_:.0f}" cy="{fy_:.0f}" rx="15" ry="13" fill="none" stroke="#c77dff" stroke-width="7"/>'
    return s

def zzz(t_since):
    if t_since < 1.0:
        return ""
    hx, hy = P(445, 72, 120)
    s = ""
    for k in range(4):
        ph = ((t_since - 1.0) * 0.45 + k / 4) % 1.0
        x = hx + 40 + 90 * ph + 12 * math.sin(ph * 8)
        y = hy - 60 - 260 * ph
        size = 34 + 50 * ph
        op = min(1, ph * 4) * (1 - ph)
        s += (f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{size:.0f}" '
              f'fill="#8cf2ff" stroke="#22e5ff" stroke-width="3" opacity="{op:.2f}" filter="url(#ng)">Z</text>'
              f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{size:.0f}" '
              f'fill="#e9fdff" opacity="{op:.2f}">Z</text>')
    return s

LIGHTS_OFF = 4.0
def bed_scene2(t):
    body = bed_scene(t)
    if t >= LIGHTS_OFF:
        ts = t - LIGHTS_OFF
        body += neon_dark(ts)
        if ts < 1.0:                                  # last tears before he drifts off
            hx, hy = P(445, 72, 120)
            for k in range(3):
                ph = (t * 1.3 + k / 3) % 1.0
                body += f'<circle cx="{hx - 10 - 35 * ph:.0f}" cy="{hy - 5 + 18 * ph:.0f}" r="5" fill="#bff6ff" opacity="{0.9 * (1 - ph):.2f}"/>'
        body += zzz(ts)
    return body


# ---------------- nighttime ending: moonlight, head turn, eyes closed ----------------
import sheet as SH
def sleep_face():
    return (SH.cheeks() +
            # closed eyes
            '<path d="M-60 -36 C-50 -24 -32 -24 -22 -36 M22 -36 C32 -24 50 -24 60 -36" fill="none" stroke-width="6"/>'
            '<path d="M-56 -30 l-6 6 M56 -30 l6 6" stroke-width="3"/>'
            # shades pushed up on the forehead
            '<path d="M-92 -92 L92 -92" stroke-width="7"/><rect x="-86" y="-101" width="74" height="40" rx="14" fill="#141414"/>'
            '<rect x="12" y="-101" width="74" height="40" rx="14" fill="#141414"/>'
            # dried tear streaks + small snoring mouth
            '<path d="M-40 -26 C-44 0 -40 20 -46 40 M40 -26 C44 0 40 20 46 40" fill="none" stroke="#9cc3dd" stroke-width="5" opacity="0.7"/>'
            '<ellipse cx="0" cy="86" rx="10" ry="8" fill="#6b1f1f" stroke-width="3"/>')

def night_head(ts):
    hx, hy = P(445, 72, 120)
    k = min(1, max(0, (ts - 1.0) / 0.6)); k = k * k * (3 - 2 * k)
    ang = -38 - 34 * k
    asleep = ts >= 1.3
    face = sleep_face() if asleep else SH.face("panic")
    sob = 0 if asleep else 2 * math.sin(ts * 22)
    breathe = 1 + (0.015 * math.sin(ts * 2.4) if asleep else 0)
    return (f'<g transform="translate({hx + 40:.0f},{hy - 18:.0f}) rotate({ang + sob:.1f}) scale({0.56 * breathe:.3f})" stroke="#111" stroke-width="12" '
            'stroke-linejoin="round" stroke-linecap="round">' + SH.EAR_L + SH.EAR_R_BENT + SH.HEAD + face + '</g>'
            f'<ellipse cx="{hx + 30:.0f}" cy="{hy - 30:.0f}" rx="150" ry="120" fill="#0b1a3a" opacity="0.32"/>')

def night_dark(ts):
    a = min(0.82, ts / 0.12 * 0.82)
    s = f'<rect x="-100" y="-100" width="1300" height="2200" fill="#071026" fill-opacity="{a:.2f}"/>'
    if a < 0.5:
        return s
    s += NEON_DEFS
    # moonlit window + stars
    win = _poly([P(0, 60, 160), P(0, 300, 160), P(0, 300, 400), P(0, 60, 400)], True)
    s += f'<path d="{win}" fill="#9fc0ff" opacity="0.38"/>'
    s += f'<path d="{win}" fill="none" stroke="#cfe0ff" stroke-width="10" opacity="0.5" filter="url(#ng)"/>'
    for (v, h) in [(90, 360), (150, 330), (230, 375), (270, 300), (120, 250)]:
        x, y = P(0, v, h)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="#ffffff"/>'
    mx, my = P(0, 250, 345)
    s += f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="26" fill="#f4f1d8"/><circle cx="{mx + 11:.0f}" cy="{my - 7:.0f}" r="22" fill="#9fc0ff" opacity="0.9"/>'
    # moonbeam across the bed and pillow
    beam = _poly([P(0, 60, 330), P(0, 300, 330), P(560, 330, 100), P(420, 30, 112)], True)
    s += f'<path d="{beam}" fill="#a9c8ff" opacity="0.17" filter="url(#ng)"/>'
    # faint leftovers of the neon
    s += f'<path d="{_poly([P(900, 0, 470), P(0, 0, 470), P(0, 600, 470)])}" fill="none" stroke="#ff4fd8" stroke-width="6" opacity="0.22"/>'
    s += quad(0, 0, 1, 1, "#ff2d4f").replace('/>', ' opacity="0.12" filter="url(#ng)"/>')
    return s

def zzz_soft(ts):
    if ts < 1.8:
        return ""
    hx, hy = P(445, 72, 120)
    s = ""
    for k in range(3):
        ph = ((ts - 1.8) * 0.42 + k / 3) % 1.0
        x = hx + 70 + 80 * ph + 10 * math.sin(ph * 8)
        y = hy - 80 - 230 * ph
        size = 30 + 40 * ph
        op = min(1, ph * 4) * (1 - ph) * 0.9
        s += (f'<text x="{x:.0f}" y="{y:.0f}" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{size:.0f}" '
              f'fill="#d6e6ff" opacity="{op:.2f}">Z</text>')
    return s

def bed_scene3(t):
    body = bed_scene(t)
    if t >= LIGHTS_OFF:
        ts = t - LIGHTS_OFF
        body += night_dark(ts) + night_head(ts)
        if ts < 1.0:
            hx, hy = P(445, 72, 120)
            for k in range(3):
                ph = (t * 1.3 + k / 3) % 1.0
                body += f'<circle cx="{hx - 10 - 35 * ph:.0f}" cy="{hy - 5 + 18 * ph:.0f}" r="5" fill="#bff6ff" opacity="{0.9 * (1 - ph):.2f}"/>'
        body += zzz_soft(ts)
    return body

def sparkles(t):
    s = ""
    for k in range(14):
        ph = (t * 1.6 + k / 14) % 1.0
        ang = k * 2.4
        r = 60 + 360 * ph
        x, y = 742 + r * math.cos(ang), 560 + r * math.sin(ang) * 0.8
        a = 1 - ph
        s += (f'<path d="M{x:.0f} {y - 14:.0f} L{x + 4:.0f} {y - 4:.0f} L{x + 14:.0f} {y:.0f} L{x + 4:.0f} {y + 4:.0f} L{x:.0f} {y + 14:.0f} '
              f'L{x - 4:.0f} {y + 4:.0f} L{x - 14:.0f} {y:.0f} L{x - 4:.0f} {y - 4:.0f} Z" fill="#ffe14d" opacity="{a:.2f}"/>')
    return s

def caption(text, y=60, size=56):
    if os.environ.get("NOTEXT"): return ""
    w = max(300, int(len(text) * size * 0.56) + 70)
    return (f'<rect x="{540 - w // 2}" y="{y}" width="{w}" height="{size + 34}" fill="#111"/>'
            f'<text x="540" y="{y + size + 4}" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" '
            f'font-size="{size}" fill="#fff">{text}</text>')

def big(text, y, color="#fff", size=110):
    if os.environ.get("NOTEXT"): return ""
    return (f'<text x="540" y="{y}" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" '
            f'font-size="{size}" fill="{color}" stroke="#111" stroke-width="14" paint-order="stroke" stroke-linejoin="round">{text}</text>')

# ---------------- crying ending ----------------
def crying(t):
    wall = '<rect width="1080" height="1250" fill="#b7abae"/><rect y="1250" width="1080" height="700" fill="#8f8583"/>'
    wall += '<path d="M0 1250 L1080 1250" stroke="#111" stroke-width="5"/>'
    puddle_r = 120 + 260 * min(1, t / 3.0)
    puddle = f'<ellipse cx="540" cy="1720" rx="{puddle_r * 1.6:.0f}" ry="{puddle_r * 0.32:.0f}" fill="#8ccbe6" stroke="#111" stroke-width="5"/>'
    sob = 6 * math.sin(t * 22)                         # shoulders shaking
    rab = ms.rabbit("panic", 540, 1320 + sob, 2.1, ms.HOODIE)
    drops = ""
    for k in range(10):
        ph = (t * 1.4 + k / 10) % 1.0
        side = -1 if k % 2 else 1
        x = 540 + side * (120 + 40 * ph)
        y = 1300 + ph * 420
        drops += f'<path d="M{x:.0f} {y:.0f} c-10 16 -10 28 0 30 c10 -2 10 -14 0 -30 Z" fill="#8ccbe6" stroke="#111" stroke-width="3"/>'
    lone_bill = '<g transform="translate(860,1600) scale(1,0.6) rotate(20)"><rect x="-24" y="-12" width="48" height="24" fill="#8fd18a" stroke="#2f6b2c" stroke-width="2.5"/></g>'
    return wall + puddle + lone_bill + rab + drops

# ---------------- timeline (seconds, tuned to VO take 1, which starts at 0.3 s) ----------------
VO0 = 0.3
SCENES = [  # name, start, end
    ("intro", 0.0, 2.45), ("work", 2.45, 7.1), ("surge", 7.1, 13.1), ("onemore", 13.1, 15.4),
    ("crash", 15.4, 17.35), ("kickout", 17.35, 19.85), ("bed", 19.85, 28.35)]
DUR = SCENES[-1][2]

def scene_at(T):
    for name, a, b in SCENES:
        if a <= T < b:
            return name, T - a, b - a
    return SCENES[-1][0], T - SCENES[-1][1], SCENES[-1][2] - SCENES[-1][1]

def _render_frame(T):
    name, t, d = scene_at(T)
    if name == "intro":
        body = (ROOM["m0_g0_j0"] + money_left(0.6) + forex(t, "up") + smoke(t) + CH.jak_back(T, 0) + CH.bed_girls(T)) if YETI else (ROOM["m1_g0"] + forex(t, "up") + smoke(t) + CH.bed_girls(T))
        top = caption("day in the life of a trader:")
        return frame(body, top, zoom=1.0)
    if name == "work":
        body = (ROOM["m0_g0_j0"] + money_left(0.6) + forex(t, "up") + smoke(t) + CH.jak_back(T, 0) + CH.bed_girls(T)) if YETI else (ROOM["m1_g0"] + forex(t, "up") + smoke(t) + CH.bed_girls(T))
        top = caption("day in the life of a trader:")
        return frame(body, top, zoom=1.0 + 0.06 * t / d, zc=(560, 520))
    if name == "surge":
        flash = f'rgba(255,255,255,{max(0, 0.85 - t * 2.5):.2f})'
        top = sparkles(t) + falling_bills(t, 60 if t < CHEER else 30)
        sh = 10 * math.sin(t * 60) * max(0, 1 - t * 2)
        return frame(surge_scene(t), top, tint=flash, shake=sh, zoom=1.06)
    if name == "onemore":
        p = decline_p(T)
        body = ROOM["m0_g0_j0"] + money_left(p) + (forex(t, "moon") if p <= 0 else forex(p, "decline")) + smoke(t) + jak_onemore(t, d) + CH.standing(505, 930, True, T, "phone", 6) + CH.standing(985, 915, False, T, "phone", -6)
        top = (falling_bills(t + 3, 18) if t < 0.8 else "") + caption("one more trade... just one more")
        late = max(0.0, (t - 0.8) / (d - 0.8))
        tint = f'rgba(200,40,40,{0.12 * late:.2f})' if late > 0 else None
        return frame(body, top, tint=tint, shake=3 * late * math.sin(t * 60) + bang_shake(t), zoom=1.06 + 0.1 * t / d, zc=(690, 560))
    if name == "crash":
        p = decline_p(T)
        ramp = min(1, t / 1.0)
        body = ROOM["m0_g0_j0"] + money_left(p) + forex(p, "decline") + smoke(t) + jak_headgrab(t) + CH.standing(505, 930, True, T, "meh") + CH.standing(985, 915, False, T, "meh")
        red = f'rgba(200,40,40,{0.12 + 0.12 * ramp + 0.1 * ramp * math.sin(t * 20):.2f})'
        return frame(body, red_arrows(t) if t > 0.25 else "", tint=red, shake=(4 + 12 * ramp) * math.sin(t * 70), zoom=1.16 - 0.1 * ramp, zc=(690, 560))
    if name == "kickout":
        e = min(1, max(0, (t - 0.35) / (d - 0.55)))
        e = e * e * (3 - 2 * e)
        eb = min(1, max(0, (t - 0.15) / (d - 0.45))); eb = eb * eb * (3 - 2 * eb)
        ga = CH.walker(505 + (-260 - 505) * e, 930 + (1420 - 930) * e, True, t, 0.0, phone=True)
        gb = CH.walker(985 + (-120 - 985) * eb, 915 + (1380 - 915) * eb, False, t, 1.4, wave=True)
        body = ROOM["m0_g0_j0"] + forex(1, "crash") + smoke(t) + jak_plead(t, d) + gb + ga
        return frame(body, caption("wait... don't leave"), zoom=1.04)
    if name == "bed":
        z = 1.04 + 0.16 * min(1, max(0, (t - 1.7) / 2.0))
        return frame(bed_scene3(t), "", zoom=z, zc=(330, 820))

def render_frame(T):
    svg = _render_frame(T)
    banner = ""
    if YETI:
        banner = ('<rect x="150" y="232" width="780" height="78" rx="12" fill="#ffffff" stroke="#111" stroke-width="5"/>'
                  '<text x="540" y="286" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" '
                  'font-size="44" fill="#111">day in the life of a trader:</text>')
    return svg[:svg.rindex("</svg>")] + hud(T) + banner + "</svg>"

if __name__ == "__main__":
    out = (f"{D}/frames_pro" if PRO else f"{D}/frames_lum7") if LUM else (f"{D}/frames_notext" if os.environ.get("NOTEXT") else f"{D}/frames")
    os.makedirs(out, exist_ok=True)
    only = sys.argv[1:] and [float(x) for x in sys.argv[1:]]
    if only:
        for T in only:
            open(f"/tmp/p3_{T}.svg", "w").write(render_frame(T))
        sys.exit()
    n = int(round(DUR * FPS))
    for f in range(n):
        open(f"{out}/f{f:04d}.svg", "w").write(render_frame(f / FPS))
    print("svgs", n)
