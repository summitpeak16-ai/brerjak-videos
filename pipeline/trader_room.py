import sys, math
sys.path.insert(0, "/home/claude")
from sheet import FUR, FUR_SH

import os
MONEY = int(os.environ.get('TR_MONEY', '2'))
GIRLS = os.environ.get('TR_GIRLS', '1') == '1'
OUTSVG = os.environ.get('TR_OUT', '/home/claude/short/trader_room.svg')
W, H = 1080, 1920
K, CX, CY = 1.2, 640, 470          # projection scale and the room corner on screen
S = 'stroke="#111" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
S0 = 'stroke="#111" stroke-linejoin="round" stroke-linecap="round"'

def P(u, v, h=0):
    """u runs along the left wall from the corner, v along the right wall, h is height."""
    return (CX + K * (-u + v), CY + K * 0.6 * (u + v) - K * h)

def poly(pts, fill, extra=""):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    st = S0 if "stroke-width" in extra else S
    return f'<path d="{d}" fill="{fill}" {st} {extra}/>'

def box(u0, u1, v0, v1, h0, h1, top, side_u, side_v):
    """draw top, the +u face (lower-left) and the +v face (lower-right)."""
    return (poly([P(u1, v0, h0), P(u1, v1, h0), P(u1, v1, h1), P(u1, v0, h1)], side_u)
            + poly([P(u0, v1, h0), P(u1, v1, h0), P(u1, v1, h1), P(u0, v1, h1)], side_v)
            + poly([P(u0, v0, h1), P(u1, v0, h1), P(u1, v1, h1), P(u0, v1, h1)], top))


def cash(u, v, h, n=3):
    s = ""
    for i in range(n):
        s += box(u, u + 34, v, v + 18, h + i * 9, h + i * 9 + 9, "#8fd18a", "#4e9a4a", "#6fbb6a")
        # paper band
        a, b = P(u + 17, v + 18, h + i * 9), P(u + 17, v + 18, h + i * 9 + 9)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#f3ead2" stroke-width="7"/>'
    return s

import random
random.seed(7)
def bill(x, y, rot, flat=True):
    sy = 0.6 if flat else 1.0
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale(1,{sy}) rotate({rot})">'
            '<rect x="-24" y="-12" width="48" height="24" rx="2" fill="#8fd18a" stroke="#2f6b2c" stroke-width="2.5"/>'
            '<rect x="-18" y="-7" width="36" height="14" fill="none" stroke="#5aa055" stroke-width="1.5"/>'
            '<circle cx="0" cy="0" r="5" fill="#5aa055"/></g>')
def bills_in(u0, u1, v0, v1, n, h=0):
    out = ""
    for _ in range(n):
        x, y = P(random.uniform(u0, u1), random.uniform(v0, v1), h)
        out += bill(x, y, random.uniform(0, 180))
    return out
def bills_in(u0, u1, v0, v1, n, h=0):          # (override) each "bill" on the floor is now a stack
    pts = [(random.uniform(u0, u1), random.uniform(v0, v1)) for _ in range(n)]
    pts.sort(key=lambda p: p[0] + p[1])
    return "<!--M-->".join(cash(u, v, h, random.choice([1, 2, 2, 3, 3, 4])) for u, v in pts)
def pile(u, v, cols=3, rows=2, layers=4):
    out = []
    for r in range(rows):
        for c in range(cols):
            out.append(cash(u + r * 36, v + c * 20, 0, max(1, layers - r - c)))
    return "<!--M-->".join(out)
MONEY_ITEMS = []
def MA(x):
    for part in x.split("<!--M-->"):
        if part:
            o.append(part); MONEY_ITEMS.append(part)
def money_bag(x, y, sc=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" {S}>'
            '<path d="M-60 0 C-75 -60 -40 -100 -18 -108 L18 -108 C40 -100 75 -60 60 0 C40 18 -40 18 -60 0 Z" fill="#d9c08a"/>'
            '<path d="M-22 -108 C-30 -125 -10 -130 0 -120 C10 -130 30 -125 22 -108 Z" fill="#c9ab6a"/>'
            '<path d="M-24 -106 L24 -106" stroke-width="6"/>'
            '<text x="0" y="-25" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="64" fill="#2f6b2c" stroke="none">$</text></g>')

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
     '<defs><filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter></defs>']

o.append('<defs><filter id="neonb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>'
         '<filter id="pool" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter></defs>')
def neon(pts, col, w=10, glow=34, closed=False):
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + (" Z" if closed else "")
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{glow}" stroke-linecap="round" stroke-linejoin="round" opacity="0.75" filter="url(#neonb)"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff6ff" stroke-width="{max(2, w * 0.3):.0f}" stroke-linecap="round" stroke-linejoin="round"/>')
def pool(u, v, rx, ry, col, op=0.45):
    x, y = P(u, v)
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{col}" opacity="{op}" filter="url(#pool)"/>'
# ---- walls and floor ----
o.append(f'<rect width="{W}" height="{H}" fill="#8f8582"/>')
lw = [P(0, 0, 900), P(900, 0, 900), P(900, 0, 0), P(0, 0, 0)]
rw = [P(0, 0, 900), P(0, 600, 900), P(0, 600, 0), P(0, 0, 0)]
o.append(poly(lw, "#b7abad"))
o.append(poly(rw, "#a2979a"))
# floor boards
for v in range(60, 2000, 70):
    a, b = P(0, v), P(2000, v)
    o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#7d7370" stroke-width="3"/>')
# wall cracks / grime
for (u, h) in []:
    x, y = P(u, 0, h)
    o.append(f'<path d="M{x:.0f} {y:.0f} l8 18 l-6 14 l9 16" fill="none" stroke="#7c7072" stroke-width="3"/>')

# ---- floor-to-ceiling glass wall (left wall) with a night city view, 8th floor ----
def city_glass():
    g = [P(0, 0, 40), P(900, 0, 40), P(900, 0, 870), P(0, 0, 870)]
    clip = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in g) + " Z"
    r = random.Random(42)
    s = f'<defs><clipPath id="glass"><path d="{clip}"/></clipPath>'
    s += ('<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1">'
          '<stop offset="0" stop-color="#070a24"/><stop offset="0.55" stop-color="#1a1250"/><stop offset="0.8" stop-color="#4a1f6e"/>'
          '<stop offset="1" stop-color="#b8367a"/></linearGradient>'
          '<radialGradient id="moonglow"><stop offset="0" stop-color="#fff7d6" stop-opacity="0.85"/><stop offset="1" stop-color="#fff7d6" stop-opacity="0"/></radialGradient>'
          '</defs>')
    s += '<g clip-path="url(#glass)">'
    s += '<rect x="-500" y="-700" width="1200" height="1900" fill="url(#nightsky)"/>'
    for _ in range(90):                                  # stars
        x, y = r.uniform(-460, 650), r.uniform(-650, 260)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.2, 3.2):.1f}" fill="#fffbe8" opacity="{r.uniform(0.4, 1):.2f}"/>'
    s += '<circle cx="230" cy="60" r="120" fill="url(#moonglow)"/><circle cx="230" cy="60" r="44" fill="#fff4cf"/>'
    s += '<circle cx="216" cy="50" r="9" fill="#f0e2b0"/><circle cx="244" cy="74" r="6" fill="#f0e2b0"/>'
    layers = [(330, 440, "#1a1f4a", 0.25, 26, 60), (230, 400, "#151a3f", 0.35, 40, 90), (110, 330, "#0e1230", 0.45, 60, 120)]
    for top0, top1, col, lit, w0, w1 in layers:
        x = -480
        while x < 680:
            w = r.uniform(w0, w1)
            top = r.uniform(top0, top1)
            s += f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{1200 - top:.0f}" fill="{col}"/>'
            if r.random() < 0.25:                         # spire / antenna with red light
                s += (f'<path d="M{x + w / 2:.0f} {top:.0f} L{x + w / 2:.0f} {top - 50:.0f}" stroke="{col}" stroke-width="5"/>'
                      f'<circle cx="{x + w / 2:.0f}" cy="{top - 52:.0f}" r="4" fill="#ff3b6b"/>')
            yy = top + 12
            while yy < 1150:
                xx = x + 6
                while xx < x + w - 10:
                    if r.random() < lit:
                        c = r.choice(["#ffd76a", "#ffe9a8", "#ffd76a", "#7fe3ff", "#ffb35c"])
                        s += f'<rect x="{xx:.0f}" y="{yy:.0f}" width="6" height="8" fill="{c}"/>'
                    xx += 12
                yy += 16
            x += w + r.uniform(2, 14)
    s += '<rect x="-500" y="600" width="1200" height="600" fill="#ff6fb5" opacity="0.10"/>'   # city haze
    # reflections on the glass
    for x0 in (-260, 330):
        s += f'<path d="M{x0} -600 L{x0 + 90} -600 L{x0 - 160} 1100 L{x0 - 250} 1100 Z" fill="#ffffff" opacity="0.07"/>'
    s += '</g>'
    # mullions + frame
    for u in (0, 180, 360, 540, 720, 900):
        a, b = P(u, 0, 40), P(u, 0, 870)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#111" stroke-width="16"/>'
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#c8d0e0" stroke-width="8"/>'
    for h in (40, 870):
        a, b = P(0, 0, h), P(900, 0, h)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#111" stroke-width="18"/>'
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#c8d0e0" stroke-width="9"/>'
    return s
o.append(city_glass())

# ---- window on right wall ----
win = [P(0, 60, 160), P(0, 300, 160), P(0, 300, 400), P(0, 60, 400)]
o.append(poly(win, "#bfe6f5"))
cx_, cy_ = P(0, 180, 300)
o.append(f'<ellipse cx="{cx_:.0f}" cy="{cy_:.0f}" rx="60" ry="22" fill="#fff" opacity="0.9"/>')
m1, m2 = P(0, 180, 160), P(0, 180, 400)
o.append(f'<path d="M{m1[0]:.0f} {m1[1]:.0f} L{m2[0]:.0f} {m2[1]:.0f}" {S}/>')
o.append(poly([P(0, 50, 400), P(0, 310, 400), P(0, 310, 418), P(0, 50, 418)], "#6d6466"))   # blind rail

# ---- NEON PACK ----
o.append(pool(250, 300, 260, 120, "#ff2bd6", 0.35) + pool(700, 650, 320, 140, "#21f3ff", 0.28) + pool(300, 900, 300, 130, "#b44dff", 0.35))
o.append(neon([P(0, 0, 6), P(0, 600, 6)], "#21f3ff", 9, 30))                     # floor line, right wall
o.append(neon([P(0, 0, 6), P(900, 0, 6)], "#ff2bd6", 9, 30))                     # floor line under the glass
o.append(neon([P(0, 0, 0), P(0, 0, 900)], "#b44dff", 9, 34))                     # corner tube
o.append(neon([P(0, 50, 150), P(0, 310, 150), P(0, 310, 410), P(0, 50, 410)], "#21f3ff", 7, 26, closed=True))   # window outline
# neon sign on the right wall
X, Y = P(0, 360, 330)
o.append(f'<g transform="matrix(0.857,0.514,0,1,{X:.1f},{Y:.1f})">'
         '<text x="0" y="0" font-family="Brush Script MT, Segoe Script, cursive" font-style="italic" font-weight="bold" font-size="96" fill="none" '
         'stroke="#ff2bd6" stroke-width="18" opacity="0.7" filter="url(#neonb)">hodl</text>'
         '<text x="0" y="0" font-family="Brush Script MT, Segoe Script, cursive" font-style="italic" font-weight="bold" font-size="96" fill="none" stroke="#ff2bd6" stroke-width="6">hodl</text>'
         '<text x="0" y="0" font-family="Brush Script MT, Segoe Script, cursive" font-style="italic" font-weight="bold" font-size="96" fill="none" stroke="#fff6ff" stroke-width="2">hodl</text>'
         '<path d="M20 30 L190 30" stroke="#ffe600" stroke-width="16" opacity="0.6" filter="url(#neonb)"/><path d="M20 30 L190 30" stroke="#ffe600" stroke-width="5"/></g>')
# neon $ + rabbit ears on the right wall, lower
X, Y = P(0, 470, 240)
o.append(f'<g transform="matrix(0.857,0.514,0,1,{X:.1f},{Y:.1f})">'
         '<text x="0" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="120" fill="none" stroke="#21f3ff" stroke-width="20" opacity="0.7" filter="url(#neonb)">$</text>'
         '<text x="0" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="120" fill="none" stroke="#21f3ff" stroke-width="6">$</text>'
         '<text x="0" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="120" fill="none" stroke="#fff6ff" stroke-width="2">$</text></g>')
# TV backlight
o.append(poly([P(290, 0, 235), P(550, 0, 235), P(550, 0, 435), P(290, 0, 435)], "#ff2bd6", 'opacity="0.55" filter="url(#neonb)" stroke="none"'.replace(' stroke="none"', '')))

# ---- flat-screen TV hung in front of the glass wall ----
a, b = P(420, 0, 420), P(420, 0, 870)
o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#111" stroke-width="14"/>')
o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#3a3f55" stroke-width="7"/>')
o.append(poly([P(300, 0, 245), P(540, 0, 245), P(540, 0, 425), P(300, 0, 425)], "#0d0d12"))
o.append(poly([P(312, 0, 257), P(528, 0, 257), P(528, 0, 413), P(312, 0, 413)], "#13235e"))
pts = [P(320 + 26 * i, 0, 290 + 12 * i + 18 * ((i * 7) % 3)) for i in range(8)]
o.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" fill="none" stroke="#39ff88" stroke-width="5"/>')
tx, ty = P(510, 0, 395)
o.append(f'<text transform="matrix(-0.857,0.514,0,1,{tx:.1f},{ty:.1f})" font-family="Arial Black, Arial" font-weight="900" font-size="20" fill="#ffffff">BTC  +12.4%</text>')
o.append(poly([P(312, 0, 413), P(380, 0, 413), P(470, 0, 257), P(420, 0, 257)], "#ffffff", 'opacity="0.10"'))

# ---- rug ----
rug = [P(560, 400), P(820, 400), P(820, 800), P(560, 800)]
o.append(poly(rug, "#6f8a7a"))
if MONEY >= 2: MA(bills_in(20, 340, 140, 480, 26))
if MONEY == 1: MA(bills_in(20, 340, 160, 480, 10))
if MONEY >= 2: MA(pile(20, 400, 3, 2, 4))


# ---- desk in the corner (against the left wall) ----
for (u, v) in [(45, 120), (255, 120)]:
    a, b = P(u, v, 0), P(u, v, 125)
    o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {S0} stroke-width="14"/>')
o.append(box(40, 260, 0, 130, 125, 135, "#5a4a3c", "#3f342a", "#4a3d31"))
o.append(neon([P(260, 0, 124), P(260, 130, 124), P(40, 130, 124)], "#21f3ff", 7, 26))
# PC tower with RGB fans
o.append(box(268, 318, 10, 90, 0, 115, "#2b2b35", "#1d1d24", "#24242c"))
for h in (35, 75):
    fx, fy = P(293, 90, h)
    o.append(f'<ellipse cx="{fx:.0f}" cy="{fy:.0f}" rx="15" ry="13" fill="none" stroke="#b06bff" stroke-width="5"/>')
# monitor: screen on the +v face
o.append(box(80, 230, 18, 26, 150, 250, "#16161c", "#111", "#16161c"))
scr = [P(88, 26, 158), P(222, 26, 158), P(222, 26, 242), P(88, 26, 242)]
o.append(poly(scr, "#0f1622", 'stroke-width="3"'))
a, b = P(155, 22, 135), P(155, 22, 150)
o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {S0} stroke-width="9"/>')
pts = [P(95 + i * 15, 26, 175 + hgt) for i, hgt in enumerate([0, 15, 8, 30, 22, 40, 34, 52, 46])]
o.append('<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" fill="none" stroke="#2ecc71" stroke-width="5"/>')
gx, gy = P(155, 60, 200)
o.append(f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="230" ry="150" fill="#7fd6ff" opacity="0.25" filter="url(#soft)"/>')
# keyboard + mouse on desk
o.append(box(100, 200, 45, 70, 135, 140, "#2b2b35", "#1d1d24", "#24242c"))
o.append(box(212, 226, 55, 70, 135, 142, "#2b2b35", "#1d1d24", "#24242c"))

# ---- stacks of cash ----
if MONEY >= 1: MA('<!--M-->'.join([cash(45, 20, 135, 4), cash(45, 45, 135, 3), cash(45, 75, 135, 2), cash(222, 92, 135, 3)]))
           # a few on the floor beside his chair

# ---- gaming chair + Brerjak (seen from behind, facing the desk) ----
seat = P(150, 235, 80)
sx, sy = seat
o.append(f'<g {S}>')
# base
o.append(f'<path d="M{sx:.0f} {sy:.0f} L{sx:.0f} {sy+120:.0f}" stroke-width="12"/>')
o.append(f'<path d="M{sx-80:.0f} {sy+150:.0f} L{sx:.0f} {sy+120:.0f} L{sx+80:.0f} {sy+150:.0f} M{sx-30:.0f} {sy+165:.0f} L{sx:.0f} {sy+120:.0f} L{sx+40:.0f} {sy+168:.0f}" stroke-width="9"/>')
o.append(f'<ellipse cx="{sx:.0f}" cy="{sy+8:.0f}" rx="95" ry="40" fill="#26262e"/>')
o.append('</g>')
JAK = os.environ.get('TR_JAK', '1') == '1'
if JAK:
    # his near leg stretched out to the side, toward the bed
    o.append(f'<g {S}><path d="M{sx-30:.0f} {sy-10:.0f} C{sx-90:.0f} {sy+10:.0f} {sx-150:.0f} {sy+30:.0f} {sx-195:.0f} {sy+40:.0f} L{sx-188:.0f} {sy+78:.0f} C{sx-140:.0f} {sy+70:.0f} {sx-80:.0f} {sy+50:.0f} {sx-10:.0f} {sy+30:.0f} Z" fill="#3c4a8a"/>'
             f'<ellipse cx="{sx-225:.0f}" cy="{sy+62:.0f}" rx="52" ry="30" fill="{FUR}" transform="rotate(-15 {sx-225:.0f} {sy+62:.0f})"/>'
             f'<path d="M{sx-262:.0f} {sy+55:.0f} L{sx-258:.0f} {sy+78:.0f} M{sx-242:.0f} {sy+50:.0f} L{sx-238:.0f} {sy+76:.0f}" stroke-width="4"/></g>')
    # torso + arm reaching up-left to the keyboard
    o.append(f'<g transform="translate({sx:.0f},{sy-105:.0f}) rotate(-22) scale(1.15)" {S}>'
             '<path d="M-80 80 C-90 10 -60 -45 -20 -55 L30 -55 C70 -45 95 10 85 80 Z" fill="#7b8cff"/>'
             '<path d="M40 -50 C75 -40 95 10 85 80 L55 80 C65 30 60 -10 40 -50 Z" fill="#5f6fe6" stroke="none"/>'
             '<path d="M-70 -20 C-120 -40 -150 -80 -165 -110 L-140 -128 C-120 -100 -95 -70 -55 -55 Z" fill="#7b8cff"/>'
             f'<circle cx="-160" cy="-122" r="20" fill="{FUR}"/>'
             '<path d="M-45 -58 C-35 -85 35 -85 45 -58 C20 -48 -20 -48 -45 -58 Z" fill="#6676ee"/></g>')
    # chair back (in front of his back, so it partly covers him)
    o.append(f'<g transform="translate({sx+20:.0f},{sy-60:.0f}) rotate(-24)" {S}>'
             '<path d="M-70 75 L-80 -10 C-80 -40 -55 -55 -30 -55 L30 -55 C55 -55 80 -40 80 -10 L70 75 Z" fill="#26262e"/>'
             '<path d="M-25 -47 L-30 70 M25 -47 L30 70" stroke="#b06bff" stroke-width="10"/>'
             '<path d="M-25 -47 L-30 70 M25 -47 L30 70" fill="none" stroke-width="2"/></g>')
    # head from behind with ears (bent ear kept on the same side of his head)
    hx, hy = sx - 25, sy - 245
    o.append(f'<g transform="translate({hx:.0f},{hy:.0f}) rotate(-18) scale(0.62)" {S}>'
             f'<g transform="scale(-1,1)"><path d="M-62 -80 C-100 -180 -92 -310 -58 -338 C-28 -356 -12 -260 -22 -80 Z" fill="{FUR}"/>'
             f'<path d="M20 -80 C14 -175 30 -260 62 -290 C92 -315 142 -310 152 -278 C122 -274 92 -260 77 -228 C62 -188 57 -135 60 -80 Z" fill="{FUR}"/></g>'
             f'<ellipse cx="0" cy="0" rx="102" ry="112" fill="{FUR}"/>'
             f'<path d="M-40 -105 C-85 -85 -102 -45 -102 0 C-102 60 -70 105 -20 112 C-60 75 -72 35 -70 -5 C-68 -50 -60 -85 -40 -105 Z" fill="{FUR_SH}" stroke="none"/>'
             '<ellipse cx="0" cy="0" rx="102" ry="112" fill="none"/>'
             '<path d="M-104 -28 L-70 -26" stroke-width="8"/>'
             '<rect x="-120" y="-42" width="30" height="30" rx="8" fill="#141414"/></g>')

# ---- side table with a bong next to Brerjak ----
for (u, v) in [(70, 345), (125, 345), (125, 300)]:
    a, b = P(u, v, 0), P(u, v, 62)
    o.append(f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" {S0} stroke-width="8"/>')
o.append(box(60, 135, 290, 355, 62, 72, "#6b5440", "#4a3a2c", "#57452f"))
if MONEY >= 2: MA(cash(68, 330, 72, 2))
bx_, by_ = P(110, 312, 72)
if os.environ.get('TR_BONG', '1') == '1':
    o.append(f'<g transform="translate({bx_:.0f},{by_:.0f})" {S0} stroke-width="4">'
             # beaker base with water
             '<path d="M-26 0 C-34 -12 -30 -34 -12 -42 L-10 -110 L10 -110 L12 -42 C30 -34 34 -12 26 0 Z" fill="#cfeef8" fill-opacity="0.85"/>'
             '<path d="M-29 -14 C-20 -8 20 -8 29 -14 C30 -6 28 -2 26 0 L-26 0 C-28 -2 -30 -6 -29 -14 Z" fill="#7fc7e0" stroke="none"/>'
             '<path d="M-26 0 C-34 -12 -30 -34 -12 -42 L-10 -110 L10 -110 L12 -42 C30 -34 34 -12 26 0 Z" fill="none"/>'
             '<path d="M-14 -118 L14 -118 L10 -110 L-10 -110 Z" fill="#cfeef8"/>'
             # downstem + bowl
             '<path d="M-10 -40 L-34 -62" stroke-width="7"/><path d="M-30 -58 L-46 -74 L-32 -84 L-22 -66 Z" fill="#7fc7e0"/>'
             '<path d="M-4 -100 L-4 -50" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>'
             # smoke wisps
             '<path d="M0 -125 C-12 -140 10 -150 -2 -168 C-12 -182 6 -190 0 -205" fill="none" stroke="#e8e8ee" stroke-width="7" opacity="0.7"/>'
             '<path d="M-40 -90 C-48 -102 -34 -110 -42 -122" fill="none" stroke="#e8e8ee" stroke-width="5" opacity="0.6"/>'
             '</g>')
lx, ly = P(72, 300, 72)
o.append(f'<rect x="{lx-8:.0f}" y="{ly-18:.0f}" width="14" height="24" rx="3" fill="#e5484d" {S0} stroke-width="3"/>')

# ---- bed against the left wall ----
o.append(box(350, 710, 0, 20, 0, 190, "#5a4a3c", "#3f342a", "#4a3d31"))          # headboard (queen)
o.append(box(350, 710, 20, 470, 0, 55, "#5a4a3c", "#3f342a", "#4a3d31"))         # frame
o.append(box(355, 705, 22, 465, 55, 100, "#e9e6ea", "#c9c4cc", "#d8d3db"))       # mattress
o.append(neon([P(712, 22, 6), P(712, 470, 6)], "#ff2bd6", 9, 32))
X, Y = P(545, 20, 128)
_T = '<text x="0" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="74" letter-spacing="6" fill="none" '
o.append(f'<g transform="matrix(0.857,-0.514,0,1,{X:.1f},{Y:.1f})">'
         + _T + 'stroke="#ff2bd6" stroke-width="20" opacity="0.75" filter="url(#neonb)">HODL</text>'
         + _T + 'stroke="#ff2bd6" stroke-width="7">HODL</text>'
         + _T + 'stroke="#fff6ff" stroke-width="2.5">HODL</text>'
         + '<text x="-62" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="74" fill="none" stroke="#21f3ff" stroke-width="20" opacity="0.75" filter="url(#neonb)">$</text>'
         + '<text x="-62" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="74" fill="none" stroke="#21f3ff" stroke-width="7">$</text>'
         + '<text x="-62" y="0" font-family="Arial Black, Arial" font-weight="900" font-size="74" fill="none" stroke="#fff6ff" stroke-width="2.5">$</text></g>')
# blanket over the foot half
o.append(poly([P(355, 270, 102), P(705, 280, 102), P(705, 465, 100), P(355, 465, 100)], "#4a4f66"))
o.append(poly([P(705, 280, 102), P(705, 465, 100), P(708, 465, 50), P(708, 290, 55)], "#3a3e52"))
# pillows
for u in (380, 485, 590):
    o.append(box(u, u + 85, 25, 75, 100, 118, "#ffffff", "#dcd8de", "#ebe8ee"))

# ---- the two girls (Wojak-style, simple) ----
SKIN = "#f5e1d3"
LIPS = "#d6304a"
def lashes(x, y, flip=1):
    return (f'<path d="M{x-12} {y} C{x-6} {y-7} {x+6} {y-7} {x+12} {y}" fill="none" stroke-width="3.5"/>'
            f'<path d="M{x+12*flip} {y} l{6*flip} -5 M{x+8*flip} {y-4} l{4*flip} -6" stroke-width="2.5"/>')

import anatomy as AN
def _heel(x, y, ang, col):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({ang})"><path d="M-6 -4 L22 -8 L24 4 L-4 8 Z" fill="{col}"/>'
            f'<path d="M-2 6 L-4 22" stroke-width="4" stroke="{col}"/><path d="M-2 6 L-4 22" fill="none" stroke-width="1.5"/></g>')

def girl_a(x=None, y=None, sc=1.0):
    """blonde, fitted blue dress, reclining on her side against the pillows, on her phone"""
    SK, SKS = SKIN, "#e9c7b4"
    o = f'<g {S}>'
    o += '<path d="M192 702 C168 648 236 632 268 680 C290 716 276 770 266 812 C254 852 222 862 200 838 C180 814 188 772 178 746 C172 724 180 712 192 702 Z" fill="#f2d38a"/>'
    o += '<path d="M198 764 C204 794 214 816 228 830 M252 702 C266 734 266 774 258 806" fill="none" stroke="#c9a85a" stroke-width="3"/>'
    o += f'<path d="{AN.leg((346, 888), (424, 962), (476, 1046))}" fill="{SKS}"/>'
    o += _heel(472, 1044, 48, "#ffffff")
    o += f'<path d="{AN.arm((232, 798), (212, 850), (234, 874))}" fill="{SKS}"/>'
    o += f'<path d="{AN.torso((250, 784), (266, 812), (290, 842), (328, 876), (356, 900))}" fill="#3d7fe0"/>'
    o += '<path d="M276 812 C286 826 292 838 300 846 M318 866 C336 876 348 888 354 900" fill="none" stroke="#7fb0f2" stroke-width="4"/>'
    o += f'<path d="{AN.leg((334, 904), (404, 984), (450, 1074))}" fill="{SK}"/>'
    o += _heel(447, 1072, 58, "#ffffff")
    o += '<path d="M244 786 C252 774 266 774 276 784 C268 796 254 798 244 786 Z" fill="' + SK + '"/>'
    o += f'<path d="{AN.arm((276, 794), (304, 826), (292, 784))}" fill="{SK}"/>'
    o += '<rect x="278" y="752" width="18" height="30" rx="4" fill="#111" transform="rotate(-14 287 767)"/>'
    o += f'<circle cx="291" cy="784" r="9" fill="{SK}"/>'
    o += f'<ellipse cx="238" cy="738" rx="40" ry="45" fill="{SK}"/>'
    o += '<path d="M199 732 C198 690 266 682 282 728 C264 708 232 706 214 726 C210 712 204 718 199 732 Z" fill="#f2d38a"/>'
    o += ('<path d="M218 744 C222 736 232 736 236 744 M246 744 C250 736 260 736 264 744" fill="none" stroke-width="3"/>'
          '<path d="M218 744 l-5 -3 M264 744 l5 -3" stroke-width="2"/>'
          '<path d="M228 760 C232 774 250 774 254 760 Z" fill="#a83a4a" stroke-width="2.5"/>'
          '<circle cx="219" cy="756" r="7" fill="#f4a3a8" stroke="none" opacity="0.75"/><circle cx="259" cy="756" r="7" fill="#f4a3a8" stroke="none" opacity="0.75"/>'
          '<circle cx="200" cy="756" r="6" fill="none" stroke="#e2b93b" stroke-width="2.5"/>')
    return o + '</g>'

def girl_b(x=None, y=None, sc=1.0):
    """brunette, fitted black dress, reclining propped on one arm, fanning cash"""
    SK, SKS = SKIN, "#e9c7b4"
    fan = ('<g transform="translate(686,684)">'
           + "".join(f'<rect x="-12" y="-50" width="28" height="50" rx="3" fill="#8fd18a" stroke="#2f6b2c" stroke-width="2.5" transform="rotate({r})"/>' for r in (-30, -12, 6, 24))
           + '</g>')
    o = f'<g {S}>'
    o += '<path d="M584 704 C578 650 654 640 666 694 C674 736 664 796 654 836 L600 838 C590 796 586 744 584 704 Z" fill="#1b1b1f"/>'
    o += f'<path d="{AN.leg((694, 886), (788, 948), (846, 1016))}" fill="{SKS}"/>'
    o += _heel(842, 1014, 40, "#111")
    o += f'<path d="{AN.arm((608, 792), (592, 842), (602, 876))}" fill="{SKS}"/>'
    o += f'<path d="{AN.torso((626, 758), (632, 792), (640, 830), (668, 874), (700, 900))}" fill="#1b1b1f"/>'
    o += '<path d="M624 796 C632 810 636 824 638 836 M676 872 C692 880 702 890 706 900" fill="none" stroke="#55555c" stroke-width="4"/>'
    o += f'<path d="{AN.leg((682, 904), (768, 972), (822, 1044))}" fill="{SK}"/>'
    o += _heel(818, 1042, 46, "#111")
    o += '<path d="M612 790 C620 776 640 774 650 788 C640 800 622 802 612 790 Z" fill="' + SK + '"/>'
    o += fan
    o += f'<path d="{AN.arm((652, 790), (674, 750), (686, 708))}" fill="{SK}"/>'
    o += f'<circle cx="686" cy="704" r="10" fill="{SK}"/>'
    o += f'<ellipse cx="622" cy="708" rx="39" ry="44" fill="{SK}"/>'
    o += '<path d="M584 712 C582 668 660 664 662 712 C646 690 610 688 584 712 Z" fill="#1b1b1f"/>'
    o += ('<ellipse cx="607" cy="712" rx="8" ry="9" fill="#ffffff" stroke-width="2.5"/><ellipse cx="637" cy="712" rx="8" ry="9" fill="#ffffff" stroke-width="2.5"/>'
          '<circle cx="608" cy="714" r="4.5" fill="#3a2a22" stroke="none"/><circle cx="638" cy="714" r="4.5" fill="#3a2a22" stroke="none"/>'
          '<path d="M598 705 C603 699 612 699 617 705 M627 705 C632 699 641 699 646 705" fill="none" stroke-width="3.5"/>'
          '<path d="M598 694 L614 692 M630 692 L646 694" stroke-width="2.5"/>'
          '<path d="M610 732 C614 744 630 744 634 732 Z" fill="#a83a4a" stroke-width="2.5"/>'
          '<circle cx="598" cy="726" r="7" fill="#f4a3a8" stroke="none" opacity="0.75"/><circle cx="646" cy="726" r="7" fill="#f4a3a8" stroke="none" opacity="0.75"/>'
          '<circle cx="586" cy="730" r="7" fill="none" stroke="#e2b93b" stroke-width="3"/><circle cx="658" cy="730" r="7" fill="none" stroke="#e2b93b" stroke-width="3"/>')
    return o + '</g>'

import chars as CH
girl_a = lambda *a, **k: CH.recline_blonde()
girl_b = lambda *a, **k: CH.recline_brunette()
ax, ay = P(500, 170, 100)
GIRL_LAYER = girl_a(ax, ay)
if GIRLS: o.append(GIRL_LAYER)
bx, by = P(390, 380, 100)
GIRL_LAYER += girl_b(bx, by)
if GIRLS: o.append(girl_b(bx, by))

# ---- money in front of the bed ----
if MONEY >= 2: MA(bills_in(560, 1000, 480, 1100, 60))
if MONEY == 1: MA(bills_in(560, 1000, 480, 1100, 22))
if MONEY >= 2: MA(bills_in(320, 620, 480, 700, 14))
if MONEY >= 2: MA(pile(640, 480, 3, 2, 5))
if MONEY >= 2: MA(pile(880, 640, 2, 2, 3))
if MONEY >= 2: MA(pile(420, 950, 3, 3, 4))
mx, my = P(780, 760)
if MONEY >= 2: MA(money_bag(mx, my, 1.0))
# open briefcase full of cash
if MONEY >= 2: MA(box(560, 680, 560, 640, 0, 22, '#2b2b35', '#1d1d24', '#24242c'))
if MONEY >= 2: MA(box(566, 674, 566, 634, 22, 30, '#8fd18a', '#4e9a4a', '#6fbb6a'))
# ---- floor clutter (foreground) ----
def can(x, y, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot})" {S0} stroke-width="3">'
            '<rect x="-14" y="-28" width="28" height="56" rx="5" fill="#2ecc71"/><path d="M-14 -16 L14 -16" /></g>')
for (u, v, r) in [(660, 560, 0), (690, 600, 75), (640, 640, 30), (760, 540, 90), (880, 860, 60)]:
    x, y = P(u, v)
    o.append(can(x, y, r))
# premium tequila bottles (generic anejo label)
def tequila(x, y, sc=1.0, rot=0, level=0.7):
    lv = -8 - 92 * level
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="4" stroke-linejoin="round">'
            '<path d="M-30 0 L-30 -88 C-30 -100 -20 -104 -12 -106 L-12 -122 L12 -122 L12 -106 C20 -104 30 -100 30 -88 L30 0 Z" fill="#fdf3e0" fill-opacity="0.55"/>'
            f'<path d="M-28 -2 L-28 {lv:.0f} L28 {lv:.0f} L28 -2 Z" fill="#e8a33c" stroke="none"/>'
            '<path d="M-30 0 L-30 -88 C-30 -100 -20 -104 -12 -106 L-12 -122 L12 -122 L12 -106 C20 -104 30 -100 30 -88 L30 0 Z" fill="none"/>'
            '<rect x="-17" y="-148" width="34" height="28" rx="6" fill="#8a5a2b"/>'
            '<path d="M-17 -138 L17 -138" stroke="#6b4420" stroke-width="3"/>'
            '<rect x="-22" y="-70" width="44" height="40" rx="4" fill="#f6eed8"/>'
            '<text x="0" y="-52" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="11" fill="#7a5a2a" stroke="none">TEQUILA</text>'
            '<text x="0" y="-38" text-anchor="middle" font-family="Georgia, serif" font-size="10" fill="#7a5a2a" stroke="none">AÑEJO</text>'
            '<path d="M-22 -96 L-22 -10" stroke="#ffffff" stroke-width="5" opacity="0.6"/></g>')
bx_, by_ = P(700, 740)
o.append(f'<ellipse cx="{bx_ + 70:.0f}" cy="{by_ + 6:.0f}" rx="70" ry="18" fill="#e8a33c" opacity="0.55" stroke="none"/>')   # little spill
o.append(tequila(bx_ - 40, by_ - 10, 1.0, 0, 0.75))
o.append(tequila(bx_ + 20, by_ + 14, 1.0, 0, 0.35))
o.append(tequila(bx_ + 110, by_ - 4, 0.95, 78, 0.15))
# crumpled clothes
for (u, v, c) in [(420, 760, "#3fa7e5"), (760, 720, "#7a8494"), (330, 900, "#e5484d"), (920, 1000, "#f2c230")]:
    x, y = P(u, v)
    o.append(f'<path d="M{x-50:.0f} {y:.0f} C{x-40:.0f} {y-30:.0f} {x+10:.0f} {y-35:.0f} {x+45:.0f} {y-10:.0f} C{x+60:.0f} {y+15:.0f} {x+10:.0f} {y+30:.0f} {x-30:.0f} {y+22:.0f} C{x-55:.0f} {y+18:.0f} {x-60:.0f} {y+8:.0f} {x-50:.0f} {y:.0f} Z" fill="{c}" {S}/>')
# shoe box with a sneaker (bottom right)
o.append(box(700, 810, 980, 1080, 0, 45, "#e9e6ea", "#c9c4cc", "#d8d3db"))
if MONEY >= 2: MA('<!--M-->'.join([cash(712, 990, 45, 2), cash(712, 1015, 45, 3), cash(712, 1040, 45, 2), cash(752, 995, 45, 3), cash(752, 1025, 45, 2)]))
if MONEY >= 2: MA(bills_in(1000, 1300, 1000, 1500, 25))

# plate with crumbs
x, y = P(620, 470)
o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="48" ry="22" fill="#f1f1ee" {S0} stroke-width="3"/>')

for (fx, fy, r) in [(730, 600, 20), (790, 640, -35), (560, 600, -15)]:
    pass
# ---- caption ----
o.append('<rect x="250" y="60" width="580" height="90" fill="#111"/>')
o.append('<text x="540" y="214" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" font-size="58" fill="#fff" dy="-90">day of a trader:</text>')
o.append('</svg>')
open(OUTSVG, "w").write("\n".join(o))
import json
json.dump(MONEY_ITEMS, open(OUTSVG.replace(".svg", "_money.json"), "w"))
open(OUTSVG.replace(".svg", "_girls.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + GIRL_LAYER + "</svg>")
