"""Set dressing so every location is as full as the penthouse: posters, clutter, NPCs, lights, windows, graffiti."""
import math, random
import build_part3 as B
P = B.P
INK = "#111"

def poly(pts, fill, extra=""):
    return f'<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f' Z" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" {extra}/>'

def box(u0, u1, v0, v1, h0, h1, top, left, right):
    return (poly([P(u1, v0, h0), P(u1, v1, h0), P(u1, v1, h1), P(u1, v0, h1)], left)
            + poly([P(u0, v1, h0), P(u1, v1, h0), P(u1, v1, h1), P(u0, v1, h1)], right)
            + poly([P(u0, v0, h1), P(u1, v0, h1), P(u1, v1, h1), P(u0, v1, h1)], top))

# ---------- wall items ----------
def lw_text(u, h, txt, size=28, col="#111", font="Arial Black"):
    X, Y = P(u, 0, h)
    return f'<text transform="matrix(0.857,-0.514,0,1,{X:.0f},{Y:.0f})" font-family="{font}" font-weight="900" font-size="{size}" fill="{col}">{txt}</text>'

def rw_text(v, h, txt, size=28, col="#111", font="Arial Black"):
    X, Y = P(0, v, h)
    return f'<text transform="matrix(0.857,0.514,0,1,{X:.0f},{Y:.0f})" font-family="{font}" font-weight="900" font-size="{size}" fill="{col}">{txt}</text>'

def poster_lw(u0, u1, h0, h1, fill, lines=(), col="#111", size=26):
    s = poly([P(u0, 0, h0), P(u1, 0, h0), P(u1, 0, h1), P(u0, 0, h1)], fill)
    for k, ln in enumerate(lines):
        s += lw_text(u1 - 10, h1 - 40 - k * (size + 8), ln, size, col)
    s += "".join(f'<circle cx="{P(u, 0, h1 - 8)[0]:.0f}" cy="{P(u, 0, h1 - 8)[1]:.0f}" r="5" fill="#c0392b"/>' for u in (u0 + 10, u1 - 10))
    return s

def poster_rw(v0, v1, h0, h1, fill, lines=(), col="#111", size=26):
    s = poly([P(0, v0, h0), P(0, v1, h0), P(0, v1, h1), P(0, v0, h1)], fill)
    for k, ln in enumerate(lines):
        s += rw_text(v0 + 10, h1 - 40 - k * (size + 8), ln, size, col)
    return s

def crack_lw(u, h, n=4, seed=1):
    r = random.Random(seed)
    pts, (cu, ch) = [], (u, h)
    for _ in range(n):
        pts.append(P(cu, 0, ch)); cu += r.uniform(-30, 30); ch -= r.uniform(20, 45)
    pts.append(P(cu, 0, ch))
    return '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" fill="none" stroke="#2a2420" stroke-width="3"/>'

def crack_rw(v, h, n=4, seed=2):
    r = random.Random(seed)
    pts, (cv, ch) = [], (v, h)
    for _ in range(n):
        pts.append(P(0, cv, ch)); cv += r.uniform(-30, 30); ch -= r.uniform(20, 45)
    pts.append(P(0, cv, ch))
    return '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" fill="none" stroke="#2a2420" stroke-width="3"/>'

def window_rw(v0, v1, h0, h1, night=True, seed=3):
    g = [P(0, v0, h0), P(0, v1, h0), P(0, v1, h1), P(0, v0, h1)]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in g) + " Z"
    cid = f"win{v0}{h0}"
    r = random.Random(seed)
    sky = "#141a3a" if night else "#9cc8e8"
    s = f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})"><rect x="-200" y="-300" width="1600" height="2400" fill="{sky}"/>'
    xs = [x for x, _ in g]; ys = [y for _, y in g]
    x = min(xs) - 10
    while x < max(xs) + 10:
        w = r.uniform(30, 70); top = r.uniform(min(ys) + 60, max(ys) - 60)
        s += f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="900" fill="{"#0e1230" if night else "#7d93ab"}"/>'
        for wy in range(int(top) + 10, int(max(ys)), 18):
            for wx in range(int(x) + 6, int(x + w) - 8, 12):
                if r.random() < (0.35 if night else 0.15):
                    s += f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="{"#ffd76a" if night else "#dfefff"}"/>'
        x += w + 4
    s += '</g>' + f'<path d="{d}" fill="none" stroke="#111" stroke-width="10"/>'
    m0, m1 = P(0, (v0 + v1) / 2, h0), P(0, (v0 + v1) / 2, h1)
    s += f'<path d="M{m0[0]:.0f} {m0[1]:.0f} L{m1[0]:.0f} {m1[1]:.0f}" stroke="#111" stroke-width="8"/>'
    return s

def string_lights(pts, t=0.0, cols=("#ff4fa0", "#39ff88", "#ffe14d", "#21f3ff")):
    s = '<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + '" fill="none" stroke="#222" stroke-width="3"/>'
    k = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for j in range(6):
            f = (j + 0.5) / 6
            x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f + 10 * math.sin(f * math.pi)
            c = cols[k % len(cols)]; k += 1
            on = 0.55 + 0.45 * math.sin(t * 6 + k)
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{c}" opacity="{0.35 * on:.2f}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{c}" stroke="#111" stroke-width="2"/>'
    return s

def bulb(x, y, t=0.0, flicker=False):
    on = 1.0 if not flicker else (0.3 if int(t * 9) % 5 == 0 else 1.0)
    return (f'<path d="M{x} -40 L{x} {y - 22}" stroke="#111" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="90" fill="#ffe9a8" opacity="{0.18 * on:.2f}"/>'
            f'<circle cx="{x}" cy="{y}" r="20" fill="#fff3c4" stroke="#111" stroke-width="4" opacity="{on:.2f}"/>')

# ---------- floor clutter ----------
def pizza_stack(u, v, n=3):
    s = ""
    for k in range(n):
        s += box(u, u + 90, v, v + 90, k * 10, k * 10 + 9, "#d8c49c", "#b8a47c", "#c8b48c")
    x, y = P(u + 45, v + 45, n * 10)
    return s + f'<text x="{x:.0f}" y="{y + 6:.0f}" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#c0392b" transform="rotate(-24 {x:.0f} {y:.0f})">PIZZA</text>'

def can_pyramid(u, v, rows=3):
    s = ""
    for r_ in range(rows):
        for c in range(rows - r_):
            x, y = P(u, v + c * 34 + r_ * 17, r_ * 44)
            s += (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="3"><rect x="-14" y="-44" width="28" height="44" rx="5" fill="#39ff88"/>'
                  '<path d="M-14 -24 L14 -24" stroke="#0b3d1a" stroke-width="5"/></g>')
    return s

def ramen(u, v):
    x, y = P(u, v)
    return (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="3"><path d="M-18 -34 L18 -34 L13 0 L-13 0 Z" fill="#f4f1ea"/>'
            '<path d="M-18 -28 L18 -28" stroke="#c0392b" stroke-width="5"/><path d="M-6 -34 L2 -56" stroke-width="3"/></g>')

def laundry(u, v, seed=4):
    r = random.Random(seed)
    s = ""
    for k in range(7):
        x, y = P(u + r.uniform(-40, 40), v + r.uniform(-40, 40))
        c = r.choice(["#7b8cff", "#c0392b", "#eeeeee", "#2b2b35", "#f2c230"])
        s += f'<ellipse cx="{x:.0f}" cy="{y - 10:.0f}" rx="{r.uniform(24, 40):.0f}" ry="{r.uniform(12, 18):.0f}" fill="{c}" stroke="#111" stroke-width="3" transform="rotate({r.uniform(-30, 30):.0f} {x:.0f} {y:.0f})"/>'
    return s

def roach(x, y, t):
    x += 40 * math.sin(t * 3)
    return (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="2"><ellipse rx="12" ry="7" fill="#5a3418"/>'
            '<path d="M-6 -6 l-6 -8 M0 -7 l0 -9 M6 -6 l6 -8 M-6 6 l-6 8 M0 7 l0 9 M6 6 l6 8 M12 -2 l12 -8 M12 2 l12 -2" fill="none"/></g>')

def sticky(x, y, rot=0, c="#ffe14d"):
    return f'<rect x="{x}" y="{y}" width="26" height="26" fill="{c}" stroke="#111" stroke-width="2" transform="rotate({rot} {x + 13} {y + 13})"/>'

# ---------- office ----------
def npc_cubicle(x, y, t, seed=0, sc=1.0):
    """grey coworker behind a monitor (monitor back faces camera), typing"""
    r = random.Random(seed)
    bob = 2 * math.sin(t * 14 + seed)
    hair = r.choice(["#4a3a2e", "#2b2b35", "#d9b36a", "#888888"])
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="5">'
            '<path d="M-90 30 L-90 -70 L90 -70 L90 30 Z" fill="#b8a98e"/>'
            f'<path d="M-46 -60 C-46 -120 46 -120 46 -60 Z" fill="#8a919b"/>'
            f'<circle cx="0" cy="{-140 + bob:.0f}" r="40" fill="#d9d9d9"/>'
            f'<path d="M-40 {-150 + bob:.0f} C-36 {-190 + bob:.0f} 36 {-190 + bob:.0f} 40 {-150 + bob:.0f}" fill="{hair}"/>'
            f'<path d="M-16 {-140 + bob:.0f} L-6 {-140 + bob:.0f} M6 {-140 + bob:.0f} L16 {-140 + bob:.0f}" stroke-width="4"/>'
            f'<path d="M-10 {-118 + bob:.0f} L10 {-118 + bob:.0f}" stroke-width="4"/>'
            '<rect x="-60" y="-110" width="120" height="80" rx="6" fill="#2b2b35"/>'
            '<rect x="-40" y="-30" width="80" height="10" fill="#2b2b35"/>'
            + sticky(30, -104, 8) + sticky(-56, -100, -6, "#ff8fb1") + '</g>')

def water_cooler(x, y, t):
    b = 4 * math.sin(t * 2)
    return (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5">'
            '<rect x="-40" y="-120" width="80" height="120" rx="6" fill="#e8e8e8"/>'
            f'<path d="M-30 -120 C-30 -210 30 -210 30 -120 Z" fill="#7fc8ff" opacity="0.85"/>'
            f'<circle cx="{-8 + b:.0f}" cy="-160" r="6" fill="#ffffff" stroke-width="2"/>'
            '<rect x="-14" y="-90" width="10" height="16" fill="#21a3ff"/><rect x="4" y="-90" width="10" height="16" fill="#e0304a"/></g>')

def printer(x, y, t):
    p = (t * 90) % 60
    return (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5">'
            '<rect x="-80" y="-70" width="160" height="70" rx="8" fill="#d0d4da"/><rect x="-60" y="-90" width="120" height="22" fill="#b4b9c0"/>'
            f'<rect x="-44" y="{-30 + p:.0f}" width="88" height="50" fill="#ffffff" stroke-width="3"/>'
            '<circle cx="56" cy="-50" r="6" fill="#39ff88"/>'
            '<text x="0" y="-100" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#c0392b" stroke="none">PAPER JAM</text></g>')

def plant(x, y, sc=1.0, dead=False):
    leaf = "#8a7a3a" if dead else "#2fae6a"
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<path d="M0 -60 C-60 -120 -90 -150 -70 -190 C-30 -150 -10 -110 0 -60 Z" fill="{leaf}"/>'
            f'<path d="M0 -60 C60 -130 90 -150 80 -200 C30 -160 10 -110 0 -60 Z" fill="{leaf}"/>'
            f'<path d="M0 -60 C-10 -140 0 -200 10 -230 C20 -170 14 -110 0 -60 Z" fill="{leaf}"/>'
            '<path d="M-40 -60 L40 -60 L30 0 L-30 0 Z" fill="#c0653a"/></g>')

def wall_clock(x, y, t, hour=9):
    a = t * 6
    return (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="6"><circle r="46" fill="#ffffff"/>'
            f'<path d="M0 0 L{28 * math.sin(a):.0f} {-28 * math.cos(a):.0f}" stroke-width="5"/>'
            f'<path d="M0 0 L{20 * math.sin(hour / 12 * 6.283):.0f} {-20 * math.cos(hour / 12 * 6.283):.0f}" stroke-width="7"/></g>')

def fluorescent(x, y, t, flick=False):
    on = 0.25 if (flick and int(t * 11) % 7 == 0) else 1.0
    return (f'<rect x="{x - 120}" y="{y}" width="240" height="22" rx="6" fill="#f4fbff" stroke="#111" stroke-width="4" opacity="{on:.2f}"/>'
            f'<ellipse cx="{x}" cy="{y + 60}" rx="200" ry="60" fill="#e8f6ff" opacity="{0.12 * on:.2f}"/>')

# ---------- foreground layers (fill the empty floor in front of the action) ----------
def trash_bag(x, y, sc=1.0):
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="5">'
            '<path d="M-70 0 C-90 -80 -50 -140 0 -140 C50 -140 90 -80 70 0 Z" fill="#2b2b35"/>'
            '<path d="M-14 -140 L0 -170 L14 -140" fill="#2b2b35"/><path d="M-30 -100 C-20 -60 -24 -30 -34 -10" fill="none" stroke="#4a4a55" stroke-width="4"/></g>')

def bill_paper(x, y, rot, txt="OVERDUE"):
    return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="3"><rect x="-44" y="-30" width="88" height="60" fill="#f4f1ea"/>'
            f'<text x="0" y="6" text-anchor="middle" font-family="Arial Black" font-size="15" fill="#c0392b" stroke="none">{txt}</text></g>')

def crt_tv(x, y, t):
    st = "".join(f'<path d="M{x - 60} {y - 150 + k * 12 + (t * 300) % 12:.0f} l120 0" stroke="#bfc6d0" stroke-width="2" opacity="0.5"/>' for k in range(9))
    return (f'<g stroke="#111" stroke-width="5"><rect x="{x - 90}" y="{y - 70}" width="180" height="90" fill="#8a6a3a"/>'
            f'<path d="M{x - 90} {y - 30} L{x + 90} {y - 30}" stroke-width="4"/>'
            f'<rect x="{x - 90}" y="{y - 200}" width="180" height="134" rx="18" fill="#3a3a44"/>'
            f'<rect x="{x - 70}" y="{y - 186}" width="140" height="104" rx="14" fill="#7d8894"/></g>' + st)

def trash_can(x, y, t):
    fl = "".join(f'<circle cx="{x + 50 * math.cos(t * 8 + k * 2):.0f}" cy="{y - 150 + 25 * math.sin(t * 11 + k):.0f}" r="5" fill="#111"/>' for k in range(3))
    return (f'<g stroke="#111" stroke-width="5"><path d="M{x - 50} {y - 110} L{x + 50} {y - 110} L{x + 40} {y} L{x - 40} {y} Z" fill="#6b7480"/>'
            f'<path d="M{x - 40} {y - 110} C{x - 30} {y - 150} {x + 30} {y - 150} {x + 40} {y - 110}" fill="#d8c49c"/>'
            f'<rect x="{x - 10}" y="{y - 150}" width="30" height="40" fill="#39ff88" transform="rotate(20 {x} {y - 130})"/></g>' + fl)

def studio_fg(t):
    s = trash_bag(120, 1720, 1.1) + trash_bag(230, 1780, 0.9) + trash_bag(980, 1700, 1.0)
    for k, (x, y, r) in enumerate([(380, 1560, -12), (470, 1640, 18), (560, 1590, -4), (700, 1700, 25), (300, 1760, 8)]):
        s += bill_paper(x, y, r, ["OVERDUE", "FINAL NOTICE", "EVICTION", "OVERDUE", "CARD DECLINED"][k])
    s += crt_tv(860, 1420, t) + trash_can(620, 1820, t)
    s += (f'<g transform="translate(420,1840) rotate(-8)" stroke="#111" stroke-width="5"><rect x="-150" y="-20" width="300" height="34" rx="17" fill="#c0392b"/>'
          '<circle cx="-100" cy="22" r="14" fill="#ffe14d"/><circle cx="100" cy="22" r="14" fill="#ffe14d"/></g>')
    return s

def npc_back(x, y, sc=1.0, hair="#4a3a2e", t=0.0, seed=0):
    bob = 3 * math.sin(t * 12 + seed)
    return (f'<g transform="translate({x},{y + bob:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
            '<path d="M-110 120 C-110 20 -60 -10 0 -10 C60 -10 110 20 110 120 Z" fill="#8a919b"/>'
            '<circle cx="0" cy="-70" r="62" fill="#d9d9d9"/>'
            f'<path d="M-62 -70 C-62 -150 62 -150 62 -70 C40 -96 -40 -96 -62 -70 Z" fill="{hair}"/></g>')

def office_fg(t):
    s = npc_back(160, 1640, 1.1, "#2b2b35", t, 1) + npc_back(930, 1660, 1.15, "#d9b36a", t, 2)
    s += ('<g stroke="#111" stroke-width="6"><path d="M-40 1720 L420 1720 L420 1960 L-40 1960 Z" fill="#9c8e75"/>'
          '<path d="M660 1730 L1120 1730 L1120 1960 L660 1960 Z" fill="#9c8e75"/></g>')
    for x in range(-20, 420, 30):
        s += f'<path d="M{x} 1730 L{x} 1950" stroke="#8c7f68" stroke-width="2"/>'
    for x in range(680, 1120, 30):
        s += f'<path d="M{x} 1740 L{x} 1950" stroke="#8c7f68" stroke-width="2"/>'
    s += sticky(60, 1760, -5) + sticky(300, 1770, 7, "#ff8fb1") + sticky(760, 1780, 4, "#39ff88")
    s += plant(560, 1960, 1.3)
    return s

# ---------- ep03 'The Car Died': clunker, freeway, rainy sidewalk, garage ----------
def jak_head(x, y, sc, face_svg, ears_up=True):
    import protos as PR
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="9">'
            + PR.SH.EAR_L + (PR.SH.EAR_R_UP if ears_up else PR.SH.EAR_R_BENT) + PR.SH.HEAD + face_svg + '</g>')

def clunker(x, y, sc=1.0, t=0.0, head="", smoke=0, hubcap=True, sign=False, bumper=True, bounce=True):
    """rusty side-view hatchback facing right; origin = ground under the car centre"""
    b = 5 * math.sin(t * 34) if bounce else 0
    s = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})"><g transform="translate(0,{b:.1f})" stroke="#111" stroke-width="7" stroke-linejoin="round">'
    s += '<path d="M-310 -20 L-304 -96 L-210 -116 L-140 -206 L104 -206 L176 -118 L292 -100 L312 -40 L310 -20 Z" fill="#b59a6a"/>'
    s += '<path d="M-20 -116 L120 -116 L176 -118 L292 -100 L300 -60 L-20 -60 Z" fill="#9a9a9a" stroke-width="5"/>'       # primer door
    s += ('<path d="M-250 -96 C-230 -80 -200 -84 -190 -60 C-220 -50 -250 -60 -262 -80 Z" fill="#8a4b2a" stroke-width="4"/>'
          '<path d="M210 -96 C230 -70 260 -76 270 -56 C240 -44 214 -60 200 -80 Z" fill="#8a4b2a" stroke-width="4"/>')
    s += ('<path d="M-130 -194 L-20 -194 L-20 -122 L-190 -122 Z" fill="#a9c4d6"/>'
          '<path d="M0 -194 L96 -194 L156 -122 L0 -122 Z" fill="#a9c4d6"/>'
          '<path d="M60 -190 L80 -160 L70 -140 M80 -160 L110 -150" fill="none" stroke-width="3"/>')                     # cracked glass
    s += head
    s += '<path d="M-20 -206 L-20 -20" fill="none" stroke-width="5"/><path d="M110 -90 L140 -90" stroke-width="6"/>'
    if sign:
        s += ('<g transform="translate(-100,-160) rotate(-6)" stroke-width="4"><rect x="-62" y="-30" width="124" height="62" fill="#fff6c8"/>'
              '<text x="0" y="-4" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#c0392b" stroke="none">FOR SALE</text>'
              '<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">$1,200 OBO</text></g>')
    if bumper:
        s += ('<rect x="290" y="-50" width="40" height="34" rx="6" fill="#bfc6d0"/>'
              '<path d="M296 -46 L324 -20 M324 -46 L296 -20" stroke="#8a8f98" stroke-width="8"/>')                       # duct tape
    s += '<rect x="-330" y="-48" width="36" height="30" rx="6" fill="#bfc6d0"/>'
    s += '<path d="M294 -92 L312 -84 L306 -70 L290 -74 Z" fill="#ffe14d" stroke-width="4"/>'
    s += '</g>'
    for wx in (-190, 190):
        spin = (t * 900) % 360
        s += (f'<g transform="translate({wx},0)" stroke="#111" stroke-width="7"><circle r="56" fill="#2b2b35"/>'
              + (f'<circle r="26" fill="#bfc6d0"/><path d="M-20 0 L20 0 M0 -20 L0 20" stroke-width="4" transform="rotate({spin:.0f})"/>' if (hubcap or wx < 0) else '<circle r="14" fill="#6b4a33"/>')
              + '</g>')
    for k in range(smoke):
        ph = (t * 1.3 + k / max(1, smoke)) % 1.0
        r = 26 + 70 * ph
        s += f'<circle cx="{-340 - 200 * ph:.0f}" cy="{-30 - 60 * ph - 20 * math.sin(k):.0f}" r="{r:.0f}" fill="#6e6e78" opacity="{0.85 * (1 - ph):.2f}" stroke="#111" stroke-width="4"/>'
    return s + '</g>'

def engine_smoke(x, y, t, n=7, big=1.0):
    s = ""
    for k in range(n):
        ph = (t * 0.9 + k / n) % 1.0
        r = (40 + 120 * ph) * big
        s += (f'<circle cx="{x + 60 * math.sin(k * 2.1 + t) * ph:.0f}" cy="{y - 420 * ph * big:.0f}" r="{r:.0f}" fill="#d9d9de" '
              f'opacity="{0.9 * (1 - ph):.2f}" stroke="#111" stroke-width="5"/>')
    return s

def grey_car(x, y, sc=1.0, col="#8a919b", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc * f},{sc})" stroke="#111" stroke-width="6">'
            f'<path d="M-260 -20 L-250 -90 L-130 -110 L-70 -180 L110 -180 L170 -100 L250 -86 L262 -20 Z" fill="{col}"/>'
            '<path d="M-60 -170 L20 -170 L20 -104 L-110 -104 Z M36 -170 L100 -170 L150 -104 L36 -104 Z" fill="#c4d2de"/>'
            '<circle cx="-10" cy="-126" r="26" fill="#d9d9d9"/><path d="M-20 -128 L-12 -128 M-4 -128 L4 -128" stroke-width="3"/>'
            '<circle cx="-160" cy="-10" r="46" fill="#2b2b35"/><circle cx="160" cy="-10" r="46" fill="#2b2b35"/>'
            '<circle cx="-160" cy="-10" r="18" fill="#bfc6d0"/><circle cx="160" cy="-10" r="18" fill="#bfc6d0"/></g>')

def freeway(t, speed=1.0):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8b929c"/>'
    s += '<ellipse cx="540" cy="760" rx="900" ry="300" fill="#a89a80" opacity="0.35"/>'                             # smog
    r = random.Random(11)
    off = (t * 120 * speed) % 260
    x = -200 - off
    while x < 1250:                                                                                                # far skyline scrolls slow
        w = r.uniform(70, 150); h = r.uniform(200, 460)
        s += f'<rect x="{x:.0f}" y="{1010 - h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#6e7683" stroke="#111" stroke-width="4"/>'
        for wy in range(int(1030 - h), 990, 40):
            s += f'<rect x="{x + 14:.0f}" y="{wy}" width="{w - 28:.0f}" height="12" fill="#8f9aa8"/>'
        x += w + 10
    bx = 760 - (t * 260 * speed) % 1700
    s += (f'<g transform="translate({bx + 400:.0f},0)" stroke="#111" stroke-width="7"><path d="M0 1010 L0 760 M180 1010 L180 760" stroke-width="16"/>'
          '<rect x="-160" y="520" width="500" height="250" fill="#f4f1ea"/><rect x="-146" y="534" width="472" height="222" fill="#141a3a"/>'
          '<text x="90" y="606" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ffe14d" stroke="none">SUPERCARS</text>'
          '<text x="90" y="660" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffffff" stroke="none">0% APR*</text>'
          '<text x="90" y="720" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="20" fill="#9aa3c7" stroke="none">*not for you</text></g>')
    s += '<path d="M-100 1010 L1200 1010 L1200 2100 L-100 2100 Z" fill="#3a3f48" stroke="#111" stroke-width="6"/>'
    s += '<path d="M-100 1010 L1200 1010" stroke="#bfc6d0" stroke-width="14"/>'
    for x in range(-200, 1300, 90):                                                                               # guard rail posts
        xx = x - (t * 500 * speed) % 90
        s += f'<path d="M{xx:.0f} 1010 L{xx:.0f} 1060" stroke="#111" stroke-width="10"/>'
    s += '<path d="M-100 1040 L1200 1040" stroke="#9aa3b0" stroke-width="18"/><path d="M-100 1040 L1200 1040" stroke="#111" stroke-width="3"/>'
    for lane_y in (1230, 1560):
        for x in range(-300, 1400, 300):
            xx = x - (t * 1600 * speed) % 300
            s += f'<rect x="{xx:.0f}" y="{lane_y}" width="160" height="20" fill="#e8e8e8"/>'
    s += '<path d="M-100 1840 L1200 1840" stroke="#f2c230" stroke-width="12"/>'
    return s

def freeway_fg(t, speed=1.0):
    s = '<path d="M-100 1740 L1200 1740 L1200 2100 L-100 2100 Z" fill="#5d6673" stroke="#111" stroke-width="6"/>'
    s += '<path d="M-100 1740 L1200 1740" stroke="#f2c230" stroke-width="12"/>'
    for x in range(-100, 1300, 170):
        xx = (x - t * 1900 * speed) % 1400 - 160
        s += f'<path d="M{xx:.0f} 1760 L{xx - 120:.0f} 2100" stroke="#4f5763" stroke-width="5"/>'
    for k, x in enumerate((60, 380, 760, 1020, 1240)):
        xx = (x - t * 1900 * speed) % 1400 - 160
        if k % 2 == 0:
            s += (f'<g transform="translate({xx:.0f},1840)" stroke="#111" stroke-width="5"><path d="M-40 30 L0 -100 L40 30 Z" fill="#ff7a1a"/>'
                  '<path d="M-26 -24 L26 -24" stroke="#ffffff" stroke-width="12"/><rect x="-54" y="26" width="108" height="16" fill="#ff7a1a"/></g>')
        else:
            s += bill_paper(xx, 1830, 18, "TOLL") + trash_bag(xx + 90, 1900, 0.8)
    sx = (1240 - t * 1900 * speed) % 1400 - 160
    s += (f'<g transform="translate({sx:.0f},1800)" stroke="#111" stroke-width="6"><path d="M0 0 L0 -220" stroke-width="12"/>'
          '<rect x="-90" y="-330" width="180" height="120" fill="#f4f1ea"/>'
          '<text x="0" y="-282" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#c0392b" stroke="none">NO</text>'
          '<text x="0" y="-246" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#c0392b" stroke="none">STOPPING</text></g>')
    return s

def bird(x, y, t, sc=1.0):
    w = 18 * math.sin(t * 30)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="4"><ellipse rx="26" ry="16" fill="#9aa0a8"/>'
            '<circle cx="24" cy="-10" r="12" fill="#9aa0a8"/><path d="M34 -10 L46 -6 L34 -4 Z" fill="#f2c230"/>'
            f'<path d="M-6 -6 C-30 {-40 + w:.0f} -50 {-30 + w:.0f} -60 {-10 + w:.0f} Z" fill="#7d838c"/></g>')

def storefronts(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#59606c"/>'
    shops = [(-80, 320, "#7a6a5a", "PAWN SHOP", "#f2c230"), (250, 300, "#6b7480", "PAYDAY LOANS", "#39ff88"),
             (560, 300, "#7d6b7a", "LAUNDROMAT", "#bfe3ff"), (870, 320, "#6a7a6a", "CASH 4 GOLD", "#f2c230")]
    for x, w, col, name, sc in shops:
        s += f'<rect x="{x}" y="420" width="{w}" height="820" fill="{col}" stroke="#111" stroke-width="6"/>'
        for yy in range(450, 760, 90):
            for xx in range(x + 24, x + w - 60, 90):
                s += f'<rect x="{xx}" y="{yy}" width="56" height="60" fill="#8f9aa8" stroke="#111" stroke-width="4"/>'
        s += (f'<rect x="{x + 16}" y="790" width="{w - 32}" height="70" fill="#1d1d24" stroke="#111" stroke-width="5"/>'
              f'<text x="{x + w / 2:.0f}" y="838" text-anchor="middle" font-family="Arial Black" font-size="34" fill="{sc}">{name}</text>')
        s += f'<path d="M{x} 880 L{x + w} 880 L{x + w - 20} 960 L{x + 20} 960 Z" fill="#c0392b" stroke="#111" stroke-width="5"/>'
        for k in range(int(w / 40)):
            s += f'<path d="M{x + 20 + k * 40} 880 L{x + 30 + k * 40} 960" stroke="#e8e8e8" stroke-width="12" opacity="0.7"/>'
        s += f'<rect x="{x + 40}" y="980" width="{w - 80}" height="230" fill="#9fb4c8" stroke="#111" stroke-width="6" opacity="0.85"/>'
    s += ('<text x="400" y="1090" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b">400% APR :)</text>'
          '<text x="710" y="1060" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#111">OUT OF ORDER</text>'
          '<text x="1030" y="1080" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#c0392b">WE BUY</text>'
          '<text x="1030" y="1112" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#c0392b">YOUR SOUL</text>')
    s += crack_free(160, 520) + crack_free(700, 560)
    s += '<path d="M-100 1240 L1200 1240 L1200 1600 L-100 1600 Z" fill="#7d8591" stroke="#111" stroke-width="6"/>'
    for x in range(-100, 1200, 160):
        s += f'<path d="M{x} 1240 L{x - 60} 1600" stroke="#6b737e" stroke-width="5"/>'
    s += '<path d="M-100 1600 L1200 1600 L1200 2100 L-100 2100 Z" fill="#3a3f48" stroke="#111" stroke-width="6"/>'
    s += '<ellipse cx="260" cy="1480" rx="150" ry="26" fill="#4f6a8a" opacity="0.8"/><ellipse cx="860" cy="1420" rx="120" ry="20" fill="#4f6a8a" opacity="0.8"/>'
    s += ('<g stroke="#111" stroke-width="6"><path d="M980 1240 L980 1020" stroke-width="12"/><rect x="900" y="940" width="160" height="80" rx="8" fill="#2fae6a"/>'
          '<text x="980" y="978" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#fff" stroke="none">WORK</text>'
          '<text x="980" y="1008" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#fff" stroke="none">6 MI →</text></g>')
    return s

def crack_free(x, y, seed=5):
    r = random.Random(seed + x)
    pts = [(x, y)]
    for _ in range(5):
        x += r.uniform(-30, 30); y += r.uniform(25, 50); pts.append((x, y))
    return '<path d="M' + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + '" fill="none" stroke="#2a2420" stroke-width="4"/>'

def npc_stand(x, y, sc=1.0, umbrella=False, coat="#7c838d", mood="meh", hair="#4a3a2e", arm_up=False):
    mouth = {"meh": "M-12 -300 L12 -300", "laugh": "M-18 -306 C-12 -284 12 -284 18 -306 Z", "smug": "M-14 -302 C-4 -294 8 -294 16 -306"}[mood]
    s = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
         f'<path d="M-60 0 L-50 -240 C-30 -290 30 -290 50 -240 L60 0 Z" fill="{coat}"/>'
         '<circle cx="0" cy="-320" r="54" fill="#d9d9d9"/>'
         f'<path d="M-52 -336 C-50 -390 50 -390 52 -336 C30 -356 -30 -356 -52 -336 Z" fill="{hair}"/>'
         '<path d="M-18 -326 L-6 -326 M6 -326 L18 -326" stroke-width="5"/>'
         f'<path d="{mouth}" fill="#7a1530" stroke-width="5"/>')
    if arm_up:
        s += '<path d="M40 -230 L110 -320" stroke-width="22"/><path d="M40 -230 L110 -320" stroke="' + coat + '" stroke-width="12"/>'
    if umbrella:
        s += '<path d="M0 -380 L0 -270" stroke-width="5"/><path d="M-150 -380 C-120 -470 120 -470 150 -380 Z" fill="#2b2b35"/>'
    return s + '</g>'

def hydrant_dog(x, y, t):
    lift = 6 * math.sin(t * 20)
    s = (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5"><rect x="-26" y="-110" width="52" height="110" rx="10" fill="#c0392b"/>'
         '<rect x="-40" y="-80" width="80" height="22" rx="8" fill="#c0392b"/><ellipse cx="0" cy="-112" rx="30" ry="12" fill="#a83226"/></g>')
    s += (f'<g transform="translate({x + 110},{y})" stroke="#111" stroke-width="5"><ellipse cx="0" cy="-60" rx="60" ry="30" fill="#c9a27a"/>'
          '<path d="M-40 -40 L-44 0 M40 -40 L44 0 M20 -40 L22 0" stroke-width="10"/>'
          f'<path d="M-40 -60 L-90 {-90 - lift:.0f}" stroke-width="10"/>'
          '<circle cx="66" cy="-86" r="28" fill="#c9a27a"/><path d="M78 -110 L92 -128 L96 -100 Z" fill="#8a6a4a"/><circle cx="74" cy="-90" r="4" fill="#111"/>'
          '<path d="M-60 -56 L-80 -40" stroke-width="8"/></g>')
    s += f'<path d="M{x + 20} {y - 70} C{x + 0} {y - 80} {x - 10} {y - 40} {x - 4} {y - 20}" fill="none" stroke="#f2e05a" stroke-width="6" opacity="0.9"/>'
    return s

def sidewalk_fg(t):
    s = trash_bag(90, 1900, 1.1) + trash_bag(1000, 1920, 1.0)
    s += ('<g stroke="#111" stroke-width="6"><rect x="700" y="1720" width="150" height="200" rx="8" fill="#2f6bff"/>'
          '<rect x="716" y="1740" width="118" height="70" fill="#bfe3ff"/>'
          '<text x="775" y="1786" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">NEWS</text>'
          '<text x="775" y="1860" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#fff" stroke="none">"CRYPTO</text>'
          '<text x="775" y="1884" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#fff" stroke="none">IS DEAD"</text></g>')
    s += bill_paper(400, 1900, -14, "OVERDUE")
    return s

def garage(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#5a564e"/>'
    for y in range(380, 1240, 90):                                                                                # cinder blocks
        o = 0 if (y // 90) % 2 else 70
        for x in range(-100 + o, 1200, 140):
            s += f'<rect x="{x}" y="{y}" width="140" height="90" fill="none" stroke="#4a463f" stroke-width="4"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="40" y="460" width="420" height="300" fill="#b89a6a"/></g>')               # pegboard
    for yy in range(480, 760, 26):
        for xx in range(60, 460, 26):
            s += f'<circle cx="{xx}" cy="{yy}" r="3" fill="#8a6f48"/>'
    s += ('<g stroke="#111" stroke-width="7" fill="none"><path d="M110 500 L110 640 M90 500 L130 500" stroke-width="10"/>'
          '<path d="M200 500 L200 660"/><circle cx="200" cy="500" r="22"/><path d="M300 520 L360 700" stroke-width="12"/>'
          '<path d="M400 500 C430 540 430 600 400 640" stroke-width="9"/></g>')
    s += ('<g stroke="#111" stroke-width="6"><rect x="600" y="440" width="400" height="200" fill="#f4f1ea"/>'
          '<text x="800" y="510" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#c0392b" stroke="none">WE FIX ANYTHING*</text>'
          '<text x="800" y="570" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111" stroke="none">*except your life</text>'
          '<text x="800" y="616" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#c0392b" stroke="none">NO REFUNDS. NO CRYING.</text></g>')
    s += ('<g stroke="#111" stroke-width="5"><rect x="620" y="680" width="160" height="200" fill="#e8e8e8"/>'
          '<text x="700" y="720" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">TIRE</text>'
          '<text x="700" y="746" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">CALENDAR</text>'
          '<circle cx="700" cy="810" r="46" fill="#2b2b35"/><circle cx="700" cy="810" r="18" fill="#bfc6d0"/></g>')
    s += fluorescent(300, 380, t, flick=True) + fluorescent(820, 380, t)
    s += '<path d="M-100 1240 L1200 1240 L1200 2100 L-100 2100 Z" fill="#6e6a62" stroke="#111" stroke-width="6"/>'
    s += '<ellipse cx="420" cy="1500" rx="220" ry="40" fill="#2b2a28" opacity="0.7"/><ellipse cx="900" cy="1700" rx="120" ry="24" fill="#2b2a28" opacity="0.6"/>'
    for k in range(4):                                                                                            # tire stack
        s += f'<ellipse cx="1000" cy="{1220 - k * 70}" rx="90" ry="40" fill="#2b2b35" stroke="#111" stroke-width="6"/><ellipse cx="1000" cy="{1220 - k * 70}" rx="40" ry="16" fill="#1a1a20" stroke="#111" stroke-width="4"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="60" y="1060" width="150" height="200" rx="10" fill="#2f6bff"/>'
          '<path d="M60 1110 L210 1110 M60 1200 L210 1200" stroke-width="5"/>'
          '<text x="135" y="1170" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#fff" stroke="none">OIL</text></g>')
    s += ('<g stroke="#111" stroke-width="5"><rect x="250" y="1100" width="90" height="120" rx="8" fill="#bfe3ff" opacity="0.85"/>'
          '<text x="295" y="1170" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">SWEAR</text>'
          '<text x="295" y="1190" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">JAR</text></g>')
    s += cash_coins_jar(295, 1220)
    return s

def cash_coins_jar(x, y):
    return "".join(f'<ellipse cx="{x - 24 + (k % 4) * 16}" cy="{y - 12 - (k // 4) * 8}" rx="9" ry="4" fill="#e0b030" stroke="#111" stroke-width="2"/>' for k in range(8))

def mechanic(x, y, sc=1.0, t=0.0, mood="smug"):
    s = npc_stand(0, 0, 1.0, coat="#3f5a7a", mood=mood, hair="#2b2b35")
    s += ('<g stroke="#111" stroke-width="5"><path d="M-40 -250 L-40 -150 L40 -150 L40 -250" fill="#4f6d90"/>'
          '<path d="M-60 -360 C-60 -400 60 -400 60 -360 L90 -356 L60 -346 Z" fill="#c0392b"/>'
          '<circle cx="-24" cy="-200" r="10" fill="#2b2a28" stroke="none"/><circle cx="20" cy="-120" r="14" fill="#2b2a28" stroke="none"/>'
          '<rect x="-30" y="-230" width="60" height="26" fill="#ffffff"/><text x="0" y="-210" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">GARY</text></g>')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})">' + s + '</g>'

def receipt(x, y, k, total="$1,450"):
    L = 120 + 760 * k
    s = f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5"><path d="M-70 0 L70 0 L70 {L:.0f} L-70 {L:.0f} Z" fill="#f4f1ea"/>'
    items = ["ENGINE ... $600", "TRANSMISSION $400", "'VIBES' ... $150", "LOOKED AT IT $200", "TAX ... $100"]
    for i, it in enumerate(items):
        yy = 40 + i * 60
        if yy < L - 80:
            s += f'<text x="0" y="{yy}" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="16" fill="#111" stroke="none">{it}</text>'
    if k >= 1:
        s += f'<text x="0" y="{L - 30:.0f}" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#c0392b" stroke="none">{total}</text>'
    return s + '</g>'

def garage_fg(t):
    s = ('<g stroke="#111" stroke-width="6"><path d="M-40 1780 L360 1780 L380 1960 L-40 1960 Z" fill="#c0392b"/>'
         '<path d="M-40 1840 L370 1840" stroke-width="5"/><rect x="100" y="1800" width="80" height="20" rx="6" fill="#bfc6d0"/></g>')   # toolbox
    s += ('<g transform="translate(900,1860) rotate(-20)" stroke="#111" stroke-width="6"><rect x="-120" y="-14" width="240" height="28" rx="10" fill="#bfc6d0"/>'
          '<circle cx="-120" cy="0" r="30" fill="none" stroke-width="12"/></g>')                                     # giant wrench
    s += '<ellipse cx="640" cy="1900" rx="110" ry="40" fill="#2b2b35" stroke="#111" stroke-width="6"/><ellipse cx="640" cy="1900" rx="50" ry="18" fill="#1a1a20"/>'
    return s

# ---------- ep04 'Date Night': fancy restaurant, card terminal, dish pit ----------
def chandelier(x, y, t):
    f = 0.8 + 0.2 * math.sin(t * 9 + x)
    s = f'<path d="M{x} -100 L{x} {y - 40}" stroke="#111" stroke-width="5"/><ellipse cx="{x}" cy="{y + 40}" rx="200" ry="120" fill="#ffd76a" opacity="{0.12 * f:.2f}"/>'
    s += f'<g stroke="#111" stroke-width="5"><path d="M{x - 110} {y} C{x - 80} {y + 50} {x + 80} {y + 50} {x + 110} {y}" fill="none" stroke-width="7"/>'
    for k in range(5):
        cx = x - 100 + k * 50
        s += f'<path d="M{cx} {y + 10 + abs(k - 2) * -6} L{cx} {y + 34}" stroke-width="4"/><circle cx="{cx}" cy="{y + 44}" r="11" fill="#ffe9a0"/>'
    return s + '</g>'

def painting(x, y, w, h, seed=1):
    r = random.Random(seed)
    s = f'<g stroke="#111" stroke-width="6"><rect x="{x - 12}" y="{y - 12}" width="{w + 24}" height="{h + 24}" fill="#b8963e"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d9cfc0"/></g>'
    for _ in range(4):
        cx, cy, rr = x + r.uniform(20, w - 20), y + r.uniform(20, h - 20), r.uniform(12, 34)
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rr:.0f}" fill="{r.choice(["#c0392b", "#2f6bff", "#f2c230", "#111"])}" opacity="0.8"/>'
    s += f'<path d="M{x + 10} {y + h - 20} C{x + w * 0.3} {y + 20} {x + w * 0.6} {y + h} {x + w - 10} {y + 30}" fill="none" stroke="#111" stroke-width="4"/>'
    return s

def couple_npc(x, y, sc=0.6, t=0.0, seed=0):
    """two grey wojak NPCs at a small back table, one laughing at the other"""
    s = npc_stand(x - 70 * sc / 0.6, y, sc, coat="#7c838d", mood="smug", hair="#3a3a3a")
    s += npc_stand(x + 70 * sc / 0.6, y, sc, coat="#8a7f86", mood="laugh", hair="#b9a27a")
    s += (f'<g stroke="#111" stroke-width="5"><rect x="{x - 120 * sc / 0.6:.0f}" y="{y - 120 * sc / 0.6:.0f}" width="{240 * sc / 0.6:.0f}" height="{30 * sc / 0.6:.0f}" fill="#ece6da"/>'
          f'<path d="M{x - 110 * sc / 0.6:.0f} {y - 90 * sc / 0.6:.0f} L{x - 100 * sc / 0.6:.0f} {y + 6} L{x + 100 * sc / 0.6:.0f} {y + 6} L{x + 110 * sc / 0.6:.0f} {y - 90 * sc / 0.6:.0f} Z" fill="#ddd5c6"/></g>')
    s += f'<circle cx="{x}" cy="{y - 136 * sc / 0.6:.0f}" r="{8 * sc / 0.6:.0f}" fill="#ffb020" stroke="#111" stroke-width="3"/>'
    return s

def restaurant(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#5e4a4c"/>'
    for x in range(-100, 1200, 70):                                                       # damask stripes
        s += f'<rect x="{x}" y="380" width="30" height="760" fill="#57444a"/>'
    s += '<rect x="-100" y="1000" width="1300" height="160" fill="#4a3a36" stroke="#111" stroke-width="6"/>'   # wainscot
    for x in range(-60, 1200, 150):
        s += f'<rect x="{x}" y="1020" width="110" height="120" fill="none" stroke="#3a2d2a" stroke-width="5"/>'
    for x in (90, 840):                                                                   # night windows
        s += (f'<g stroke="#111" stroke-width="7"><rect x="{x}" y="520" width="170" height="300" fill="#141a3a"/>'
              f'<path d="M{x + 85} 520 L{x + 85} 820 M{x} 670 L{x + 170} 670" stroke-width="6"/></g>')
        for k in range(6):
            s += f'<rect x="{x + 14 + (k * 47) % 140}" y="{560 + (k * 71) % 230}" width="12" height="18" fill="#ffd76a" opacity="0.8"/>'
        s += f'<path d="M{x - 20} 500 C{x + 40} 640 {x + 20} 760 {x - 10} 860 L{x - 30} 860 L{x - 30} 500 Z" fill="#7a2232" stroke="#111" stroke-width="5"/>'
        s += f'<path d="M{x + 190} 500 C{x + 130} 640 {x + 150} 760 {x + 180} 860 L{x + 200} 860 L{x + 200} 500 Z" fill="#7a2232" stroke="#111" stroke-width="5"/>'
    s += painting(340, 540, 150, 190, 3) + painting(590, 520, 150, 120, 8)
    s += ('<g transform="translate(665,720) rotate(-3)" stroke="#111" stroke-width="5"><rect x="-90" y="-34" width="180" height="70" fill="#f4f1ea"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="20" fill="#111" stroke="none">LOBSTER:</text>'
          '<text x="0" y="24" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="20" fill="#c0392b" stroke="none">MARKET PRICE</text></g>')
    s += ('<g transform="translate(415,800) rotate(2)" stroke="#111" stroke-width="5"><rect x="-90" y="-30" width="180" height="60" fill="#1d1d24"/>'
          '<text x="0" y="8" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="24" fill="#f2c230" stroke="none">Chez Pricey</text></g>')
    s += crack_free(300, 400) + crack_free(980, 430)
    s += string_lights([(-40, 420), (540, 470), (1120, 420)], t, cols=("#ffe9a0", "#ffd76a", "#fff3c4"))
    s += chandelier(540, 300, t)
    s += '<path d="M-100 1150 L1200 1150 L1200 2100 L-100 2100 Z" fill="#6e6460" stroke="#111" stroke-width="6"/>'   # checker floor
    for i, y in enumerate(range(1150, 2100, 90)):
        for j, x in enumerate(range(-100, 1200, 90)):
            if (i + j) % 2:
                s += f'<rect x="{x}" y="{y}" width="90" height="90" fill="#5a524e"/>'
    s += couple_npc(180, 1150, 0.55, t, 1) + couple_npc(900, 1160, 0.55, t, 2)
    s += plant(1040, 1180, 1.1) + plant(30, 1180, 1.0, dead=True)
    return s

def dinner_table(t, fry="whole", lobster=False, bill=False, glasses=2):
    s = ('<g stroke="#111" stroke-width="7"><path d="M60 1400 L1020 1400 L1060 1900 L20 1900 Z" fill="#ece6da"/>'
         '<path d="M60 1400 L1020 1400 L1030 1440 L50 1440 Z" fill="#f8f4ea"/></g>')
    for x in range(120, 1000, 110):
        s += f'<path d="M{x} 1450 L{x - 20 + (x - 540) * 0.05:.0f} 1890" stroke="#d6cfc0" stroke-width="5"/>'
    s += candle_small(540, 1400, t)
    for x in (280, 800):                                                                   # plates
        s += f'<g stroke="#111" stroke-width="5"><ellipse cx="{x}" cy="1420" rx="130" ry="30" fill="#ffffff"/><ellipse cx="{x}" cy="1420" rx="90" ry="18" fill="#f1efe9"/></g>'
    if fry == "whole":
        s += '<rect x="230" y="1410" width="100" height="14" rx="5" fill="#f2c230" stroke="#111" stroke-width="4" transform="rotate(-6 280 1417)"/>'
    elif fry == "half":
        s += '<rect x="235" y="1410" width="48" height="14" rx="5" fill="#f2c230" stroke="#111" stroke-width="4"/>'
        s += '<rect x="760" y="1410" width="48" height="14" rx="5" fill="#f2c230" stroke="#111" stroke-width="4"/>'
    if lobster:
        s += ('<g transform="translate(800,1400)" stroke="#111" stroke-width="5"><ellipse rx="70" ry="22" fill="#e0402a"/>'
              '<path d="M60 -6 C100 -40 120 -20 96 0 C120 10 100 30 60 8 Z" fill="#e0402a"/><path d="M-60 -6 C-100 -40 -120 -20 -96 0 C-120 10 -100 30 -60 8 Z" fill="#e0402a"/></g>')
    for gx in ((150, 930) if glasses == 2 else (150,)):
        s += (f'<g stroke="#111" stroke-width="4"><path d="M{gx - 26} 1300 L{gx + 26} 1300 L{gx + 18} 1350 C{gx + 10} 1366 {gx - 10} 1366 {gx - 18} 1350 Z" fill="#e6f2ff" opacity="0.9"/>'
              f'<path d="M{gx} 1364 L{gx} 1404 M{gx - 22} 1406 L{gx + 22} 1406" stroke-width="5"/></g>')
    if bill:
        s += ('<g transform="translate(540,1520) rotate(-4)" stroke="#111" stroke-width="5"><rect x="-90" y="-40" width="180" height="80" rx="6" fill="#1d1d24"/>'
              '<text x="0" y="10" text-anchor="middle" font-family="Georgia" font-size="22" fill="#f2c230" stroke="none">the bill</text></g>')
    s += ('<g transform="translate(910,1640) rotate(6)" stroke="#111" stroke-width="4"><rect x="-80" y="-30" width="160" height="60" fill="#f4f1ea"/>'
          '<text x="0" y="8" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#c0392b" stroke="none">RESERVED</text></g>')
    return s

def candle_small(x, y, t):
    f = 0.85 + 0.15 * math.sin(t * 13)
    return (f'<ellipse cx="{x}" cy="{y - 70}" rx="160" ry="120" fill="#ffd76a" opacity="{0.18 * f:.2f}"/>'
            f'<g stroke="#111" stroke-width="5"><rect x="{x - 18}" y="{y - 80}" width="36" height="80" fill="#f4f1ea"/>'
            f'<path d="M{x} {y - 80} C{x - 12} {y - 100 - 6 * f:.0f} {x} {y - 120 - 8 * f:.0f} {x + 8} {y - 92} Z" fill="#ffb020"/></g>')

def waiter(x, y, sc=1.0, mood="smug", tray=False):
    s = npc_stand(x, y, sc, coat="#1d1d24", mood=mood, hair="#2b2b35")
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<path d="M-14 -258 L0 -250 L-14 -242 Z M14 -258 L0 -250 L14 -242 Z" fill="#c0392b"/>'
          '<path d="M-20 -240 L0 -60 L20 -240 Z" fill="#f4f1ea"/>'
          '<path d="M-58 -150 L-80 -60 L-50 -60 Z" fill="#f4f1ea"/>'
          '<path d="M-6 -330 C-20 -322 -30 -316 -34 -306 M6 -330 C20 -322 30 -316 34 -306" fill="none" stroke-width="4"/>')
    if tray:
        s += '<path d="M60 -200 L120 -250" stroke-width="18"/><ellipse cx="130" cy="-260" rx="70" ry="14" fill="#bfc6d0"/>'
    return s + '</g>'

def restaurant_fg(t):
    s = npc_back(990, 1880, 1.3, "#b9a27a", t, 3)
    s += plant(70, 1960, 1.6)
    s += ('<g stroke="#111" stroke-width="6"><path d="M160 1960 L200 1760 L330 1760 L370 1960 Z" fill="#3a2d2a"/>'
          '<rect x="190" y="1700" width="150" height="80" fill="#1d1d24"/>'
          '<text x="265" y="1748" text-anchor="middle" font-family="Georgia" font-size="22" fill="#f2c230" stroke="none">TONIGHT:</text></g>'
          '<text x="265" y="1810" text-anchor="middle" font-family="Georgia" font-size="20" fill="#f4f1ea">$400 WATER</text>')
    return s

def card_terminal(k, state="processing", t=0.0):
    """hand-held card machine close-up. state: processing | declined"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a1e22" />'
    s += '<path d="M-100 1500 L1200 1500 L1200 2100 L-100 2100 Z" fill="#ece6da" stroke="#111" stroke-width="8"/>'
    s += candle_small(160, 1520, t) + candle_small(940, 1520, t + 1)
    s += ('<g stroke="#111" stroke-width="10"><rect x="290" y="560" width="500" height="980" rx="70" fill="#3a3f4a"/>'
          '<rect x="340" y="640" width="400" height="330" rx="20" fill="#cfe8c8"/></g>')
    for i in range(12):                                                                      # keypad
        x, y = 380 + (i % 3) * 120, 1040 + (i // 3) * 110
        col = ["#e8e8e8"] * 9 + ["#ff3b5c", "#e8e8e8", "#39ff88"]
        s += f'<rect x="{x}" y="{y}" width="90" height="80" rx="14" fill="{col[i]}" stroke="#111" stroke-width="5"/>'
    s += '<rect x="330" y="1520" width="420" height="50" fill="#1d1d24" stroke="#111" stroke-width="6"/>'
    s += '<rect x="420" y="1440" width="240" height="160" rx="10" fill="#2f6bff" stroke="#111" stroke-width="6" transform="rotate(-6 540 1520)"/>'
    s += '<rect x="440" y="1470" width="60" height="44" rx="6" fill="#f2c230" stroke="#111" stroke-width="4" transform="rotate(-6 540 1520)"/>'
    if state == "processing":
        dots = "." * (1 + int(t * 4) % 3)
        s += f'<text x="540" y="760" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="40" fill="#1d3a1a">TOTAL $212.40</text>'
        s += f'<text x="540" y="860" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="40" fill="#1d3a1a">PROCESSING{dots}</text>'
        s += f'<rect x="380" y="900" width="320" height="30" fill="none" stroke="#1d3a1a" stroke-width="4"/><rect x="384" y="904" width="{312 * min(1, k):.0f}" height="22" fill="#1d3a1a"/>'
    else:
        s = s.replace('fill="#cfe8c8"', 'fill="#ffb3b3"')
        s += '<text x="540" y="790" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="76" fill="#a01020">DECLINED</text>'
        s += '<text x="540" y="880" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="32" fill="#a01020">INSUFFICIENT FUNDS</text>'
    return s

def dish_pit(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#9aa39c"/>'
    for y in range(380, 1250, 60):                                                          # grimy tiles
        for x in range(-100 + (30 if (y // 60) % 2 else 0), 1200, 60):
            s += f'<rect x="{x}" y="{y}" width="60" height="60" fill="none" stroke="#868f88" stroke-width="3"/>'
    s += crack_free(250, 420) + crack_free(820, 460) + crack_free(600, 800)
    s += ('<g stroke="#111" stroke-width="6"><rect x="40" y="480" width="360" height="22" fill="#bfc6d0"/><rect x="40" y="640" width="360" height="22" fill="#bfc6d0"/>'
          '<path d="M60 480 L60 900 M380 480 L380 900" stroke-width="8"/></g>')
    for k in range(5):                                                                      # pots on shelves
        s += f'<g stroke="#111" stroke-width="5"><rect x="{70 + k * 64}" y="{430 - (k % 2) * 10}" width="54" height="50" rx="6" fill="#8a919b"/></g>'
        s += f'<g stroke="#111" stroke-width="5"><ellipse cx="{100 + k * 64}" cy="620" rx="28" ry="20" fill="#f4f1ea"/></g>'
    s += '<path d="M600 380 L1100 380" stroke="#111" stroke-width="8"/>'                       # hanging pans
    for k in range(5):
        x = 640 + k * 95
        s += f'<path d="M{x} 380 L{x} 430" stroke="#111" stroke-width="5"/><circle cx="{x}" cy="{470}" r="40" fill="#3a3f4a" stroke="#111" stroke-width="6"/><path d="M{x} 430 L{x} 440" stroke="#111" stroke-width="10"/>'
    s += ('<g transform="translate(860,640) rotate(3)" stroke="#111" stroke-width="5"><rect x="-150" y="-80" width="300" height="160" fill="#f4f1ea"/>'
          '<text x="0" y="-36" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">EMPLOYEE OF</text>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">THE MONTH:</text>'
          '<text x="0" y="40" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b" stroke="none">THE SPONGE</text></g>')
    s += ('<g transform="translate(560,600) rotate(-4)" stroke="#111" stroke-width="5"><rect x="-90" y="-50" width="180" height="100" fill="#ffe14d"/>'
          '<text x="0" y="-8" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">WASH HANDS</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">(and dishes, champ)</text></g>')
    s += fluorescent(300, 330, t, flick=True)
    s += '<path d="M-100 1250 L1200 1250 L1200 2100 L-100 2100 Z" fill="#6f7670" stroke="#111" stroke-width="6"/>'
    for x in range(-100, 1200, 120):
        s += f'<path d="M{x} 1250 L{x - 80} 2100" stroke="#5f665f" stroke-width="4"/>'
    s += '<ellipse cx="760" cy="1500" rx="200" ry="30" fill="#8ccbe6" opacity="0.7"/>'
    s += npc_stand(930, 1300, 0.85, coat="#f4f1ea", mood="laugh", hair="#2b2b35")              # chef laughing
    s += '<g stroke="#111" stroke-width="5"><path d="M880 1000 C860 940 900 920 930 940 C950 910 1000 930 980 1000 Z" fill="#ffffff"/></g>'
    return s

def sink_and_dishes(t, n=14):
    s = '<g stroke="#111" stroke-width="7"><rect x="120" y="1360" width="840" height="120" fill="#bfc6d0"/><rect x="120" y="1480" width="840" height="420" fill="#8a919b"/></g>'
    s += '<rect x="300" y="1340" width="480" height="60" rx="20" fill="#9fc8dc" stroke="#111" stroke-width="6"/>'
    for k in range(8):                                                                     # bubbles
        ph = (t * 0.8 + k / 8) % 1
        s += f'<circle cx="{320 + k * 60}" cy="{1340 - 120 * ph:.0f}" r="{12 + 10 * ph:.0f}" fill="#ffffff" opacity="{0.9 * (1 - ph):.2f}" stroke="#111" stroke-width="3"/>'
    for k in range(n):                                                                     # mountain of plates
        x = 180 + (k % 2) * 8
        s += f'<ellipse cx="{x}" cy="{1350 - k * 20}" rx="70" ry="16" fill="#f4f1ea" stroke="#111" stroke-width="4"/>'
        s += f'<ellipse cx="{880 - (k % 2) * 8}" cy="{1350 - k * 18}" rx="70" ry="16" fill="#f4f1ea" stroke="#111" stroke-width="4"/>'
    for k in range(6):                                                                     # steam
        ph = (t * 1.1 + k / 6) % 1
        s += f'<circle cx="{350 + k * 80 + 20 * math.sin(t * 3 + k):.0f}" cy="{1300 - 400 * ph:.0f}" r="{30 + 50 * ph:.0f}" fill="#ffffff" opacity="{0.45 * (1 - ph):.2f}"/>'
    return s

def phone_notif(x, y, sc, who, l1, l2, l3=""):
    s = (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="8"><rect x="-420" y="-150" width="840" height="300" rx="40" fill="#f4f1ea"/>'
         '<circle cx="-330" cy="-70" r="40" fill="#ff8fb1" stroke-width="5"/>'
         f'<text x="-270" y="-56" font-family="Arial Black" font-size="46" fill="#111" stroke="none">{who}</text>'
         f'<text x="-370" y="30" font-family="Arial" font-weight="bold" font-size="40" fill="#111" stroke="none">{l1}</text>'
         f'<text x="-370" y="80" font-family="Arial" font-weight="bold" font-size="40" fill="#111" stroke="none">{l2}</text>'
         f'<text x="-370" y="130" font-family="Arial" font-weight="bold" font-size="40" fill="#111" stroke="none">{l3}</text></g>')
    return s

# ---------- ep05 'Family Dinner': relatives, mom's porch, dining room, kids table, mom's kitchen, backyard ----------
def relative(kind, x, y, sc=1.0, mood="meh", t=0.0, arm_up=False):
    """grey wojak relatives. kind: mom | grandma | cousin | uncle | kid"""
    cfg = {"mom": ("#c98da0", "#8c8c8c"), "grandma": ("#9a8fb5", "#ececec"), "cousin": ("#f4f4f4", "#2b2b35"),
           "uncle": ("#5c7a5c", "#d9d9d9"), "kid": ("#e0b04a", "#6b4a33"), "kid2": ("#6fa8dc", "#2b2b35")}[kind]
    s = npc_stand(x, y, sc, coat=cfg[0], mood=mood, hair=cfg[1], arm_up=arm_up)
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
    if kind in ("mom", "grandma"):
        o += f'<circle cx="0" cy="-392" r="24" fill="{cfg[1]}"/>'
        o += '<circle cx="-14" cy="-326" r="13" fill="none" stroke-width="4"/><circle cx="14" cy="-326" r="13" fill="none" stroke-width="4"/>'
    if kind == "mom":
        o += '<path d="M-36 -230 L36 -230 L44 -20 L-44 -20 Z" fill="#f4f1ea"/><path d="M-20 -150 C-10 -136 10 -136 20 -150" fill="none" stroke="#e0304a" stroke-width="5"/>'
    if kind == "grandma":
        o += '<path d="M-60 -250 L0 -150 L60 -250 L56 -200 L0 -110 L-56 -200 Z" fill="#c9b8e0"/>'
    if kind == "cousin":
        o += '<path d="M-30 -250 C-40 -180 -10 -150 0 -150 C10 -150 40 -180 30 -250" fill="none" stroke="#3a3f4a" stroke-width="6"/><circle cx="0" cy="-146" r="12" fill="#bfc6d0"/>'
        o += '<rect x="-30" y="-314" width="60" height="22" rx="6" fill="#ffffff" stroke-width="4"/><path d="M-15 -314 L-15 -292 M0 -314 L0 -292 M15 -314 L15 -292" stroke-width="2"/>'
        o += '<text x="0" y="-60" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#2f6bff" stroke="none">DDS</text>'
        sp = 1 + 0.3 * math.sin(t * 20)
        o += (f'<g transform="translate(44,-306) scale({sp:.2f})"><path d="M0 -26 L6 -6 L26 0 L6 6 L0 26 L-6 6 L-26 0 L-6 -6 Z" fill="#ffffff" stroke-width="3"/></g>')
    if kind == "uncle":
        o += '<path d="M-26 -308 C-14 -318 14 -318 26 -308 C14 -300 -14 -300 -26 -308 Z" fill="#6b5a4a"/>'
        o += '<g stroke-width="4"><rect x="-44" y="-384" width="36" height="20" rx="6" fill="#111"/><rect x="8" y="-384" width="36" height="20" rx="6" fill="#111"/><path d="M-8 -374 L8 -374"/></g>'
        o += '<text x="0" y="-150" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#f2c230" stroke="none">HODL</text>'
    return s + o + '</g>'

def wilted_flowers(x, y, rot=-20):
    s = f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="4">'
    for k, a in enumerate((-30, -10, 10, 30)):
        ex, ey = 60 * math.sin(math.radians(a)), -80 - 10 * (k % 2)
        s += f'<path d="M0 0 Q{ex / 2:.0f} -40 {ex:.0f} {ey}" fill="none" stroke="#5a7a3a" stroke-width="5"/>'
        s += f'<path d="M{ex:.0f} {ey} q-10 20 -18 26 q14 -2 18 8 q4 -10 18 -8 q-8 -6 -18 -26 Z" fill="#c98da0"/>'
    s += '<path d="M-24 -30 L24 -30 L14 20 L-14 20 Z" fill="#d8c49c"/><text x="0" y="4" text-anchor="middle" font-family="Arial Black" font-size="11" fill="#c0392b" stroke="none">$2.99</text>'
    return s + '</g>'

def porch(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2c2f4a"/>'                       # dusk sky
    s += '<circle cx="900" cy="560" r="60" fill="#e8d9a8" opacity="0.8"/>'
    s += '<rect x="-100" y="480" width="1300" height="1000" fill="#8c8478"/>'                         # siding
    for y in range(500, 1480, 46):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#7a7266" stroke-width="5"/>'
    s += '<path d="M-100 480 L540 380 L1200 480" fill="#5a4a44" stroke="#111" stroke-width="8"/>'       # roof edge
    s += ('<g stroke="#111" stroke-width="8"><rect x="400" y="760" width="280" height="580" fill="#6b4a33"/>'   # door frame
          '<rect x="380" y="740" width="320" height="30" fill="#f4f1ea"/></g>')
    s += '<path d="M420 780 L660 780 L660 1340 L420 1340 Z" fill="#ffe9a0" opacity="0.85"/>'          # warm light from the open door
    for wx in (90, 790):                                                                             # windows with family silhouettes
        s += f'<g stroke="#111" stroke-width="7"><rect x="{wx}" y="700" width="200" height="240" fill="#ffd76a"/><path d="M{wx + 100} 700 L{wx + 100} 940 M{wx} 820 L{wx + 200} 820" stroke-width="5"/></g>'
        s += f'<circle cx="{wx + 60}" cy="790" r="22" fill="#5a4a44" opacity="0.6"/><circle cx="{wx + 150}" cy="800" r="20" fill="#5a4a44" opacity="0.6"/>'
        s += f'<rect x="{wx - 20}" y="680" width="40" height="280" fill="#3a5a44" stroke="#111" stroke-width="5"/><rect x="{wx + 180}" y="680" width="40" height="280" fill="#3a5a44" stroke="#111" stroke-width="5"/>'
    s += ('<g transform="translate(540,640) rotate(-2)" stroke="#111" stroke-width="5"><rect x="-130" y="-40" width="260" height="80" fill="#f4f1ea"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#111" stroke="none">LIVE LAUGH</text>'
          '<text x="0" y="26" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#c0392b" stroke="none">GET A REAL JOB</text></g>')
    s += bulb(340, 820, t) + bulb(740, 820, t + 1)
    s += crack_free(250, 1000) + crack_free(900, 1060)
    s += string_lights([(-40, 500), (540, 560), (1120, 500)], t, cols=("#ffe9a0", "#ff4fa0", "#ffd76a"))
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#7a6a58" stroke="#111" stroke-width="6"/>'   # porch boards
    for y in range(1380, 2100, 70):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#665848" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="6"><path d="M380 1350 L700 1350 L730 1440 L350 1440 Z" fill="#8a6a3a"/></g>'
          '<text x="540" y="1410" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#3a2a1a">WELCOME (mostly)</text>')
    return s

def boat_trailer(x, y, sc=1.0):
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="7">'
            '<path d="M-260 -20 L260 -20 L200 80 L-200 80 Z" fill="#f4f4f4"/><path d="M-260 -20 L260 -20 L250 10 L-252 10 Z" fill="#2f6bff"/>'
            '<path d="M-60 -20 L-40 -110 L120 -110 L150 -20 Z" fill="#cfe8ff"/>'
            '<text x="0" y="60" text-anchor="middle" font-family="Georgia" font-style="italic" font-weight="bold" font-size="34" fill="#111" stroke="none">MOLAR EXPRESS</text>'
            '<path d="M-220 100 L220 100" stroke-width="10"/><circle cx="-130" cy="120" r="30" fill="#2b2b35"/><circle cx="130" cy="120" r="30" fill="#2b2b35"/></g>')

def porch_fg(t):
    s = ''
    for x in (-40, 120, 960, 1110):                                                                  # hedges
        s += f'<ellipse cx="{x}" cy="1880" rx="140" ry="110" fill="#3a5a34" stroke="#111" stroke-width="6"/>'
        s += f'<path d="M{x - 60} 1850 q20 -30 40 0 M{x + 10} 1830 q20 -30 40 0" fill="none" stroke="#2c4628" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="250" y="1700" width="16" height="230" fill="#6b4a33"/>'                  # mailbox
          '<path d="M200 1640 L320 1640 L320 1710 L200 1710 Z" fill="#8a919b"/><path d="M200 1640 C200 1600 320 1600 320 1640" fill="#8a919b"/>'
          '<rect x="316" y="1600" width="10" height="60" fill="#e0304a"/></g>'
          '<text x="260" y="1690" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111">BILLS</text>')
    s += ('<g transform="translate(830,1760)" stroke="#111" stroke-width="5"><path d="M0 0 L0 120 M-10 120 L10 120" stroke-width="6"/>'           # flamingo
          '<ellipse cx="0" cy="-20" rx="50" ry="30" fill="#ff8fb1"/><path d="M40 -30 C70 -100 30 -130 40 -150" fill="none" stroke="#ff8fb1" stroke-width="14"/>'
          '<path d="M40 -30 C70 -100 30 -130 40 -150" fill="none" stroke="#111" stroke-width="3"/><circle cx="44" cy="-156" r="14" fill="#ff8fb1"/></g>')
    s += ('<g transform="translate(680,1880)" stroke="#111" stroke-width="5"><path d="M-30 0 L30 0 L20 -60 L-20 -60 Z" fill="#2f6bff"/>'          # gnome
          '<circle cx="0" cy="-76" r="20" fill="#d9d9d9"/><path d="M-22 -86 L0 -150 L22 -86 Z" fill="#e0304a"/><path d="M-16 -66 C-10 -40 10 -40 16 -66" fill="#f4f1ea"/></g>')
    return s

def dining_room(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8a8466"/>'                         # tired floral wallpaper
    for i, y in enumerate(range(480, 1300, 110)):
        for x in range(-60 + (55 if i % 2 else 0), 1200, 110):
            s += f'<g transform="translate({x},{y})" opacity="0.5"><circle r="12" fill="#a39a74"/><circle cx="14" r="7" fill="#a39a74"/><circle cx="-14" r="7" fill="#a39a74"/></g>'
    s += '<rect x="-100" y="1180" width="1300" height="40" fill="#5a4a3a" stroke="#111" stroke-width="6"/>'   # chair rail
    s += '<rect x="-100" y="1220" width="1300" height="120" fill="#6b5a46"/>'
    # photo wall: cousin's diploma huge & gold, Jak's photo tiny & crooked
    s += ('<g stroke="#111" stroke-width="8"><rect x="300" y="500" width="300" height="340" fill="#f2c230"/><rect x="326" y="526" width="248" height="288" fill="#cfe8ff"/></g>'
          '<circle cx="450" cy="640" r="60" fill="#d9d9d9" stroke="#111" stroke-width="6"/><path d="M390 600 C400 560 500 560 510 600 Z" fill="#2b2b35" stroke="#111" stroke-width="5"/>'
          '<rect x="420" y="660" width="60" height="18" rx="5" fill="#ffffff" stroke="#111" stroke-width="3"/>'
          '<path d="M380 560 L450 530 L520 560 L450 590 Z" fill="#111"/>'
          '<text x="450" y="790" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="28" fill="#111">DR. KYLE, DDS</text>')
    s += ('<g transform="translate(700,560) rotate(14)" stroke="#111" stroke-width="5"><rect x="-44" y="-50" width="88" height="100" fill="#8a919b"/><rect x="-34" y="-40" width="68" height="64" fill="#cfd4dc"/>'
          '<text x="0" y="40" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#111" stroke="none">?</text></g>')
    s += ('<g transform="translate(160,600) rotate(-3)" stroke="#111" stroke-width="5"><rect x="-110" y="-60" width="220" height="120" fill="#f4f1ea"/>'
          '<text x="0" y="-14" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#111" stroke="none">BLESS THIS</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#c0392b" stroke="none">MESS (him)</text></g>')
    s += ('<g stroke="#111" stroke-width="7"><rect x="800" y="500" width="240" height="680" fill="#5a3e2b"/>'                    # china cabinet
          '<rect x="824" y="530" width="192" height="280" fill="#b9c8cf"/><rect x="824" y="840" width="192" height="300" fill="#4a3324"/></g>')
    for k in range(6):
        s += f'<ellipse cx="{860 + (k % 3) * 60}" cy="{620 + (k // 3) * 110}" rx="24" ry="30" fill="#f4f1ea" stroke="#111" stroke-width="4"/>'
    s += wall_clock(170, 820, t) + crack_free(240, 950) + crack_free(700, 760)
    s += ('<g stroke="#111" stroke-width="6"><path d="M540 380 L540 430" /><path d="M470 430 L610 430 L580 480 L500 480 Z" fill="#c9b07a"/></g>'
          '<ellipse cx="540" cy="500" rx="300" ry="90" fill="#ffe9a0" opacity="0.18"/>')
    s += string_lights([(-40, 470), (540, 500), (1120, 470)], t, cols=("#ffe9a0", "#ffd76a", "#fff3c4"))
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#7a6248" stroke="#111" stroke-width="6"/>'   # wood floor
    for x in range(-100, 1200, 90):
        s += f'<path d="M{x} 1340 L{x - 60} 2100" stroke="#6a5440" stroke-width="4"/>'
    return s

def family_table(t, turkey=True, plates=4):
    s = ('<g stroke="#111" stroke-width="7"><path d="M-20 1560 L1100 1560 L1140 2000 L-60 2000 Z" fill="#ece6da"/>'
         '<path d="M-20 1560 L1100 1560 L1106 1600 L-26 1600 Z" fill="#f8f4ea"/></g>')
    for x in range(40, 1080, 100):
        s += f'<path d="M{x} 1610 L{x - 20 + (x - 540) * 0.05:.0f} 1990" stroke="#d6cfc0" stroke-width="5"/>'
    if turkey:
        s += ('<g transform="translate(540,1560)" stroke="#111" stroke-width="6"><ellipse cx="0" cy="10" rx="170" ry="34" fill="#ffffff"/>'
              '<path d="M-120 0 C-120 -110 120 -110 120 0 Z" fill="#c9823a"/><path d="M-80 -40 C-40 -70 40 -70 80 -40" fill="none" stroke="#a8652a" stroke-width="5"/>'
              '<path d="M110 -20 L170 -60 M-110 -20 L-170 -60" stroke-width="16"/><circle cx="176" cy="-64" r="12" fill="#f4f1ea"/><circle cx="-176" cy="-64" r="12" fill="#f4f1ea"/></g>')
    for x in (110, 330, 760, 980)[:plates]:
        s += f'<g stroke="#111" stroke-width="5"><ellipse cx="{x}" cy="1580" rx="90" ry="22" fill="#ffffff"/><ellipse cx="{x}" cy="1580" rx="60" ry="12" fill="#f1efe9"/></g>'
    s += ('<g stroke="#111" stroke-width="5"><ellipse cx="250" cy="1660" rx="70" ry="26" fill="#f4f1ea"/><ellipse cx="250" cy="1650" rx="50" ry="24" fill="#fff8e0"/>'
          '<path d="M820 1680 L880 1680 L870 1640 L830 1640 Z" fill="#8a5a3a"/><ellipse cx="850" cy="1640" rx="22" ry="7" fill="#6b3a1a"/></g>'
          '<text x="250" y="1720" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#7a6248">MASHED</text>')
    for gx in (200, 440, 660, 900):
        s += (f'<g stroke="#111" stroke-width="4"><path d="M{gx - 20} 1500 L{gx + 20} 1500 L{gx + 14} 1540 C{gx + 8} 1552 {gx - 8} 1552 {gx - 14} 1540 Z" fill="#7a1530" opacity="0.9"/>'
              f'<path d="M{gx} 1550 L{gx} 1576" stroke-width="5"/></g>')
    return s

def dining_fg(t):
    s = ('<g transform="translate(110,1900)" stroke="#111" stroke-width="6"><ellipse cx="0" cy="0" rx="120" ry="70" fill="#8a919b"/>'           # fat cat on a chair
         '<circle cx="80" cy="-50" r="44" fill="#8a919b"/><path d="M50 -84 L60 -120 L80 -90 Z M96 -88 L116 -118 L118 -80 Z" fill="#8a919b"/>'
         '<path d="M66 -54 L76 -50 M92 -54 L102 -50" stroke-width="4"/><path d="M-110 10 C-170 0 -170 -60 -130 -70" fill="none" stroke-width="14"/></g>')
    s += ('<g transform="translate(960,1900) rotate(-6)" stroke="#111" stroke-width="5"><rect x="-110" y="-60" width="220" height="110" rx="10" fill="#f4f1ea"/>'
          '<text x="0" y="-10" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">KIDS TABLE</text>'
          '<text x="0" y="24" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#c0392b" stroke="none">(+ cousin\'s bro)</text></g>')
    return s

def kids_table(t):
    s = ('<g stroke="#111" stroke-width="6"><rect x="200" y="1560" width="680" height="40" fill="#ff8fb1"/>'
         '<path d="M240 1600 L240 1800 M840 1600 L840 1800" stroke-width="12"/></g>')
    s += ('<g stroke="#111" stroke-width="4"><rect x="300" y="1520" width="70" height="40" fill="#ffffff"/>'
          '<path d="M320 1530 L350 1550 M310 1550 L340 1530" stroke="#2f6bff" stroke-width="5"/>'
          '<rect x="640" y="1500" width="40" height="60" rx="8" fill="#39ff88"/><rect x="650" y="1484" width="20" height="18" fill="#e0304a"/></g>')
    for k, c in enumerate(("#e0304a", "#2f6bff", "#f2c230", "#2fae6a")):
        s += f'<rect x="{430 + k * 30}" y="1540" width="12" height="40" rx="3" fill="{c}" stroke="#111" stroke-width="3" transform="rotate({-20 + 14 * k} {436 + k * 30} 1560)"/>'
    return s

def moms_kitchen(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#9a9a7a"/>'
    for y in range(820, 1180, 50):                                                                   # backsplash tiles
        for x in range(-100 + (25 if (y // 50) % 2 else 0), 1200, 50):
            s += f'<rect x="{x}" y="{y}" width="50" height="50" fill="none" stroke="#86866a" stroke-width="3"/>'
    s += ('<g stroke="#111" stroke-width="7"><rect x="-20" y="480" width="520" height="300" fill="#a87a4a"/><path d="M240 480 L240 780" stroke-width="5"/>'
          '<rect x="640" y="480" width="440" height="740" fill="#e8e8e0"/><path d="M640 820 L1080 820" stroke-width="6"/>'
          '<path d="M680 600 L680 720 M680 880 L680 1040" stroke-width="12"/></g>')
    s += ('<g transform="translate(860,680)" stroke="#111" stroke-width="4"><rect x="-70" y="-80" width="140" height="160" fill="#cfe8ff"/>'      # fridge photo: cousin
          '<circle cx="0" cy="-10" r="40" fill="#d9d9d9"/><rect x="-20" y="4" width="40" height="12" fill="#ffffff"/>'
          '<text x="0" y="66" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="20" fill="#111" stroke="none">our DOCTOR</text></g>')
    s += ('<g transform="translate(900,960) rotate(5)" stroke="#111" stroke-width="4"><rect x="-60" y="-30" width="120" height="60" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="16" fill="#111" stroke="none">his drawing</text>'
          '<text x="0" y="18" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="16" fill="#c0392b" stroke="none">(age 6) A+</text></g>')
    for k, c in enumerate(("#e0304a", "#2f6bff", "#f2c230")):
        s += f'<circle cx="{760 + k * 90}" cy="{880 + 40 * (k % 2)}" r="14" fill="{c}" stroke="#111" stroke-width="4"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="40" y="840" width="200" height="200" fill="#1a2a4a"/><path d="M140 840 L140 1040 M40 940 L240 940" stroke-width="5"/></g>'
          '<circle cx="190" cy="890" r="20" fill="#e8d9a8"/>')
    s += ('<g transform="translate(400,900)" stroke="#111" stroke-width="5"><rect x="-70" y="-40" width="140" height="80" fill="#f4f1ea"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">KITCHEN CLOSED</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">(except for KYLE)</text></g>')
    s += fluorescent(300, 420, t) + crack_free(540, 500)
    s += '<g stroke="#111" stroke-width="7"><rect x="-100" y="1180" width="760" height="60" fill="#d8c49c"/><rect x="-100" y="1240" width="760" height="300" fill="#a87a4a"/></g>'
    for k in range(4):
        s += f'<g stroke="#111" stroke-width="5"><rect x="{60 + k * 110}" y="{1110 - (k % 2) * 20}" width="80" height="{70 + (k % 2) * 20}" rx="8" fill="#8a919b"/></g>'
    s += '<path d="M-100 1540 L1200 1540 L1200 2100 L-100 2100 Z" fill="#c8c0a8" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1540, 2100, 80)):
        for j, x in enumerate(range(-100, 1200, 80)):
            if (i + j) % 2:
                s += f'<rect x="{x}" y="{y}" width="80" height="80" fill="#b0a890"/>'
    s += ('<g stroke="#111" stroke-width="5"><rect x="120" y="1060" width="120" height="70" rx="10" fill="#f4f1ea"/><rect x="130" y="1046" width="100" height="18" fill="#e0304a"/></g>'
          '<text x="180" y="1104" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#111">LEFTOVERS</text>')
    return s

def backyard(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0e1230"/>'
    for k in range(30):
        s += f'<circle cx="{(k * 137) % 1100}" cy="{480 + (k * 71) % 500}" r="{2 + k % 3}" fill="#ffffff" opacity="{0.4 + 0.5 * ((k * 7) % 3) / 2:.2f}"/>'
    s += '<circle cx="180" cy="560" r="56" fill="#e8d9a8"/><circle cx="200" cy="548" r="50" fill="#0e1230"/>'
    s += '<path d="M-100 1000 L1200 1000 L1200 1300 L-100 1300 Z" fill="#3a3028"/>'                   # fence
    for x in range(-100, 1200, 70):
        s += f'<path d="M{x} 1300 L{x} 990 L{x + 30} 960 L{x + 60} 990 L{x + 60} 1300 Z" fill="#5a4a3a" stroke="#111" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="8"><rect x="620" y="760" width="440" height="560" fill="#6a6258"/><path d="M600 780 L840 640 L1080 780 Z" fill="#4a3a34"/>'
          '<rect x="700" y="880" width="260" height="200" fill="#ffd76a"/><path d="M830 880 L830 1080 M700 980 L960 980" stroke-width="5"/></g>')
    for k, (x, sz) in enumerate(((740, 26), (800, 24), (880, 28), (930, 20))):                       # family laughing inside
        s += f'<circle cx="{x}" cy="{940 + 6 * math.sin(t * 8 + k):.0f}" r="{sz}" fill="#5a4a44" opacity="0.65"/>'
    s += ('<g transform="translate(830,840)" stroke="#111" stroke-width="4"><text x="0" y="0" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#ffffff" stroke="none">HAHAHA</text></g>')
    s += string_lights([(-40, 960), (540, 1010), (1120, 960)], t, cols=("#ffe9a0", "#ff4fa0", "#ffd76a", "#39ff88"))
    s += '<path d="M-100 1300 L1200 1300 L1200 2100 L-100 2100 Z" fill="#26341e" stroke="#111" stroke-width="6"/>'
    for k in range(40):
        x, y = (k * 113) % 1200 - 60, 1340 + (k * 59) % 700
        s += f'<path d="M{x} {y} l6 -22 l6 22 l6 -18 l4 18" fill="none" stroke="#3a4a2c" stroke-width="4"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="80" y="1340" width="150" height="110" rx="20" fill="#2b2b35"/><path d="M100 1450 L80 1560 M210 1450 L230 1560" stroke-width="8"/>'
          '<path d="M60 1330 C80 1260 230 1260 250 1330 Z" fill="#3a3f4a"/></g>'
          '<text x="155" y="1410" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#f2c230">GRILL DAD</text>')
    return s

def backyard_fg(t):
    s = ('<g stroke="#111" stroke-width="6"><path d="M700 1900 C760 1820 900 1840 960 1900" fill="none" stroke="#2fae6a" stroke-width="16"/>'
         '<circle cx="640" cy="1880" r="56" fill="none" stroke="#2fae6a" stroke-width="16"/></g>')
    s += ('<g transform="translate(150,1880)" stroke="#111" stroke-width="5"><path d="M-30 0 L30 0 L20 -60 L-20 -60 Z" fill="#2f6bff"/>'
          '<circle cx="0" cy="-76" r="20" fill="#d9d9d9"/><path d="M-22 -86 L0 -150 L22 -86 Z" fill="#e0304a"/></g>')
    for x in (-40, 1100):
        s += f'<ellipse cx="{x}" cy="1900" rx="150" ry="120" fill="#1e2a18" stroke="#111" stroke-width="6"/>'
    return s

def dream_house_cloud(t, dy=140):
    """mom's new house drawn straight into the dream cloud (clipped to the cloud circles)"""
    import ep_rent as R
    clip = "".join(f'<circle cx="{x}" cy="{y + dy}" r="{r + 6}"/>' for x, y, r in R.CLOUD)
    s = f'<defs><clipPath id="dhc">{clip}</clipPath></defs><g clip-path="url(#dhc)">'
    s += f'<rect x="100" y="{300 + dy}" width="900" height="900" fill="#9fdcff"/>'
    s += f'<circle cx="840" cy="{430 + dy}" r="60" fill="#ffe14d" stroke="#111" stroke-width="5"/>'
    s += f'<rect x="100" y="{860 + dy}" width="900" height="300" fill="#6fd06a"/>'
    g = f'<g transform="translate(560,{780 + dy})" stroke="#111" stroke-width="7">'
    g += '<rect x="-230" y="-150" width="460" height="230" fill="#ffffff"/><path d="M-260 -140 L0 -290 L260 -140 Z" fill="#e05a4a"/>'
    for cx in (-170, -60, 60, 170):
        g += f'<rect x="{cx - 14}" y="-140" width="28" height="220" fill="#f4f1ea"/>'
    g += '<rect x="-30" y="-10" width="60" height="90" fill="#6b4a33"/>'
    for wx in (-120, 100):
        g += f'<rect x="{wx}" y="-110" width="44" height="40" fill="#ffe14d"/>'
    g += '<path d="M-60 -150 L60 -150 M0 -190 L0 -110" stroke="#e0304a" stroke-width="18"/><circle cx="0" cy="-150" r="22" fill="#e0304a"/>'
    g += '</g>'
    s += g
    s += relative("mom", 400, 1020 + dy, 0.55, "laugh", t, arm_up=True)
    s += ('<g transform="translate(760,%d) rotate(-6)" stroke="#111" stroke-width="5"><rect x="-70" y="-40" width="140" height="80" fill="#ffffff"/>' % (980 + dy) +
          '<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#e0304a" stroke="none">SOLD</text></g>')
    for k in range(6):
        ph = (t * 0.8 + k / 6) % 1
        x = 260 + k * 110
        s += f'<path d="M{x} {600 + dy - 30 * ph:.0f} l8 18 l20 4 l-16 12 l4 20 l-16 -10 l-16 10 l4 -20 l-16 -12 l20 -4 Z" fill="#ffe14d" stroke="#111" stroke-width="3" opacity="{1 - ph:.2f}"/>'
    return s + '</g>'

def scratch_ticket(k_scratch, reveal=False, t=0.0):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a2a1e"/>'
    s += '<path d="M-100 1500 L1200 1500 L1200 2100 L-100 2100 Z" fill="#a87a4a" stroke="#111" stroke-width="8"/>'
    s += ('<g transform="translate(540,1080) rotate(-3)" stroke="#111" stroke-width="10"><rect x="-360" y="-480" width="720" height="960" rx="20" fill="#f2c230"/>'
          '<rect x="-330" y="-450" width="660" height="900" rx="14" fill="none" stroke="#c0392b" stroke-width="8" stroke-dasharray="20 14"/>'
          '<text x="0" y="-350" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#c0392b" stroke="none">LUCKY CARROT</text>'
          '<text x="0" y="-270" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#111" stroke="none">WIN $1,000,000</text>'
          '<text x="0" y="-210" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#111" stroke="none">match 3 carrots</text>')
    carrot = '<path d="M-40 -50 L40 -50 L0 70 Z" fill="#ff8a1e" stroke-width="6"/><path d="M-20 -50 L-30 -90 M0 -50 L0 -96 M20 -50 L30 -90" stroke="#2fae6a" stroke-width="10"/>'
    for i, x in enumerate((-220, 0, 220)):
        s += f'<g transform="translate({x},20)"><rect x="-95" y="-120" width="190" height="240" rx="16" fill="#f4f1ea" stroke-width="7"/>'
        shown = k_scratch > i + 0.5 if i < 2 else reveal
        if shown and i < 2:
            s += carrot
        elif shown:
            s += '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#111" stroke="none">TRY</text><text x="0" y="44" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#111" stroke="none">AGAIN</text>'
        else:
            s += '<rect x="-80" y="-104" width="160" height="208" rx="10" fill="#9aa3ad" stroke-width="4"/>'
            if i == 2:
                s += '<text x="0" y="20" text-anchor="middle" font-family="Arial Black" font-size="80" fill="#6b7480" stroke="none">?</text>'
        s += '</g>'
    s += ('<text x="0" y="300" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="40" fill="#111" stroke="none">"for my favorite grandson"</text>'
          '<text x="0" y="370" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="32" fill="#c0392b" stroke="none">- grandma &lt;3</text></g>')
    return s

def tupperware(x, y, sc=1.0, note=True):
    s = (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="6"><rect x="-90" y="-50" width="180" height="90" rx="14" fill="#f4f1ea" opacity="0.95"/>'
         '<rect x="-96" y="-66" width="192" height="26" rx="8" fill="#2f6bff"/><ellipse cx="-30" cy="0" rx="34" ry="18" fill="#c9823a" stroke-width="4"/><ellipse cx="34" cy="4" rx="30" ry="16" fill="#fff8e0" stroke-width="4"/>')
    if note:
        s += ('<g transform="translate(40,-96) rotate(8)"><rect x="-80" y="-34" width="160" height="68" fill="#ffe14d" stroke-width="4"/>'
              '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
              '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    return s + '</g>'

# ---------- ep06 'Laid Off': HR office, cardboard box, HR Karen, security guard, unemployment office, CEO dream ----------
def role_npc(kind, x, y, sc=1.0, mood="meh", t=0.0, arm_up=False):
    """grey wojak NPCs with a job. kind: karen (HR) | guard | clerk | job (job seeker, random coat)"""
    if kind == "karen":
        s = npc_stand(x, y, sc, coat="#b07aa0", mood=mood, hair="#d9b36a", arm_up=arm_up)
        o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
             '<path d="M-56 -336 C-70 -300 -64 -276 -50 -268 M56 -336 C70 -300 64 -276 50 -268" fill="none" stroke="#d9b36a" stroke-width="16"/>'
             '<rect x="-36" y="-340" width="28" height="18" rx="4" fill="none" stroke-width="4"/><rect x="8" y="-340" width="28" height="18" rx="4" fill="none" stroke-width="4"/>'
             '<path d="M-30 -262 L0 -150 L30 -262" fill="none" stroke="#2f6bff" stroke-width="5"/><rect x="-22" y="-150" width="44" height="56" rx="4" fill="#f4f1ea" stroke-width="4"/>'
             '<text x="0" y="-116" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#c0392b" stroke="none">HR</text></g>')
        return s + o
    if kind == "guard":
        s = npc_stand(x, y, sc, coat="#2b3a66", mood=mood, hair="#2b2b35", arm_up=arm_up)
        o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
             '<path d="M-58 -356 C-50 -400 50 -400 58 -356 L70 -350 L-70 -350 Z" fill="#1d2440"/><rect x="-10" y="-394" width="20" height="16" fill="#f2c230" stroke-width="3"/>'
             '<rect x="-44" y="-340" width="36" height="20" rx="6" fill="#111" stroke-width="4"/><rect x="8" y="-340" width="36" height="20" rx="6" fill="#111" stroke-width="4"/>'
             '<path d="M-30 -200 L-10 -200 L-14 -176 L-26 -176 Z" fill="#f2c230" stroke-width="3"/>'
             '<text x="0" y="-100" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#f2c230" stroke="none">SECURITY</text></g>')
        return s + o
    if kind == "clerk":
        s = npc_stand(x, y, sc, coat="#7a8a6a", mood=mood, hair="#888888", arm_up=arm_up)
        o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
             '<path d="M-20 -300 L20 -300" stroke-width="6"/><path d="M-22 -312 C-10 -318 10 -318 22 -312" fill="none" stroke-width="3"/></g>')
        return s + o
    r = random.Random(int(x * 7 + y))
    coat = r.choice(["#7c838d", "#8a7a6a", "#6a7a8a", "#8a6a7a", "#7a8a7a"])
    hair = r.choice(["#4a3a2e", "#2b2b35", "#d9b36a", "#888888", "#6b4a33"])
    s = npc_stand(x, y, sc, coat=coat, mood=mood, hair=hair, arm_up=arm_up)
    return s

def cardboard_box(x, y, sc=1.0, items=True, broken=False):
    s = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
    if items:
        s += ('<path d="M-60 -60 C-90 -130 -110 -150 -96 -180 C-70 -150 -60 -110 -50 -60 Z" fill="#8a7a3a"/>'           # dead plant
              '<path d="M-40 -60 C-30 -140 -10 -160 -6 -190 C6 -150 -4 -110 -20 -60 Z" fill="#8a7a3a"/>'
              '<rect x="10" y="-110" width="44" height="54" rx="4" fill="#ffffff"/><path d="M54 -100 C74 -100 74 -74 54 -74" fill="none" stroke-width="5"/>'
              '<text x="32" y="-76" text-anchor="middle" font-family="Arial Black" font-size="11" fill="#111" stroke="none">#1 DAD</text>'
              '<rect x="64" y="-84" width="50" height="22" rx="6" fill="#c0392b"/>'                                         # stapler
              '<rect x="-14" y="-150" width="60" height="80" fill="#cfe8ff" transform="rotate(-10 16 -110)"/>')            # framed photo
    s += ('<path d="M-130 -60 L130 -60 L120 80 L-120 80 Z" fill="#c9a26a"/>'
          '<path d="M-130 -60 L-160 -100 L-110 -60 M130 -60 L160 -100 L110 -60" fill="#b88a5a"/>'
          '<path d="M-60 -10 L60 -10" stroke="#8a6a3a" stroke-width="4"/>'
          '<text x="0" y="40" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#6b4a33" stroke="none">YOUR STUFF</text>')
    if broken:
        s += '<path d="M-120 80 L-80 60 L-40 90 L0 64 L40 92 L80 62 L120 80" fill="none" stroke-width="6"/>'
    return s + '</g>'

def hr_office(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8c8a80"/>'
    for x in range(-100, 1200, 140):
        s += f'<path d="M{x} 460 L{x} 1300" stroke="#807e74" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="7"><rect x="40" y="520" width="360" height="300" fill="#bfd8e8"/></g>')          # window w/ blinds
    for y in range(530, 820, 26):
        s += f'<path d="M44 {y} L396 {y}" stroke="#8a919b" stroke-width="9"/>'
    s += '<path d="M220 520 L220 860" stroke="#111" stroke-width="3"/>'
    s += ('<g transform="translate(700,640) rotate(2)" stroke="#111" stroke-width="6"><rect x="-150" y="-110" width="300" height="220" fill="#f4f1ea"/>'
          '<text x="0" y="-60" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111" stroke="none">ORG CHART 2027</text>'
          '<rect x="-30" y="-44" width="60" height="30" fill="#ffe14d" stroke-width="3"/><path d="M0 -14 L0 10 M-90 10 L90 10 M-90 10 L-90 30 M0 10 L0 30 M90 10 L90 30" stroke-width="3"/>'
          '<rect x="-120" y="30" width="60" height="30" fill="#bfe3ff" stroke-width="3"/><rect x="-30" y="30" width="60" height="30" fill="#bfe3ff" stroke-width="3"/><rect x="60" y="30" width="60" height="30" fill="#ff8fb1" stroke-width="3"/>'
          '<text x="90" y="82" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">jak</text>'
          '<path d="M50 24 L130 92 M130 24 L50 92" stroke="#c0392b" stroke-width="8"/></g>')
    s += ('<g transform="translate(990,620) rotate(-3)" stroke="#111" stroke-width="5"><rect x="-90" y="-70" width="180" height="140" fill="#1d1d24"/>'
          '<text x="0" y="-20" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="26" fill="#f2c230" stroke="none">WE\'RE A</text>'
          '<text x="0" y="14" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="26" fill="#f2c230" stroke="none">FAMILY</text>'
          '<text x="0" y="46" text-anchor="middle" font-family="Arial" font-size="16" fill="#9aa3c7" stroke="none">(not legally)</text></g>')
    s += ('<g stroke="#111" stroke-width="5">' + "".join(f'<path d="M{80 + k * 120} 920 L{140 + k * 120} 960 L{200 + k * 120} 920 Z" fill="{c}"/>'
          for k, c in enumerate(("#ff8fb1", "#ffe14d", "#39ff88", "#21f3ff", "#ff8fb1", "#ffe14d", "#39ff88", "#21f3ff")))
          + '<path d="M60 918 L1060 918" stroke-width="4"/></g>'
          )
    s += wall_clock(470, 590, t, hour=9) + fluorescent(300, 420, t) + fluorescent(800, 430, t, flick=True)
    s += crack_free(420, 1040) + crack_free(960, 760)
    s += ('<g stroke="#111" stroke-width="6"><rect x="880" y="1040" width="180" height="300" fill="#8a919b"/>'                   # filing cabinet + shredder
          '<path d="M880 1140 L1060 1140 M880 1240 L1060 1240" stroke-width="5"/><rect x="940" y="1080" width="60" height="12" fill="#5a606a"/><rect x="940" y="1180" width="60" height="12" fill="#5a606a"/>'
          '<rect x="-20" y="1120" width="160" height="220" fill="#5a606a"/><rect x="-6" y="1090" width="132" height="36" fill="#3a3f48"/></g>'
          '<text x="60" y="1240" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#f2c230">SHREDDER</text>'
          '<text x="60" y="1270" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#f4f1ea">(your CV)</text>')
    for k in range(5):
        s += f'<path d="M{10 + k * 26} 1090 l6 -{30 + 10 * (k % 2)}" stroke="#f4f1ea" stroke-width="8"/>'
    s += plant(980, 1040, 0.8, dead=True)
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#6a6c72" stroke="#111" stroke-width="6"/>'
    for x in range(-100, 1200, 80):
        s += f'<path d="M{x} 1340 L{x - 40} 2100" stroke="#5c5e64" stroke-width="3"/>'
    return s

def hr_desk(t, box=True, envelope=False):
    s = ('<g stroke="#111" stroke-width="7"><path d="M-40 1540 L1120 1540 L1120 1600 L-40 1600 Z" fill="#c9b591"/>'
         '<path d="M-20 1600 L1100 1600 L1100 2000 L-20 2000 Z" fill="#a8956f"/></g>')
    s += ('<g transform="translate(560,1500)" stroke="#111" stroke-width="5"><path d="M-130 40 L130 40 L110 -10 L-110 -10 Z" fill="#3a3f48"/>'
          '<text x="0" y="28" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#f2c230" stroke="none">KAREN • PEOPLE &amp; CULTURE</text></g>')
    s += ('<g stroke="#111" stroke-width="5"><rect x="80" y="1460" width="120" height="80" fill="#bfe3ff"/><path d="M110 1460 C120 1420 150 1420 160 1460" fill="#ffffff"/></g>'
          '<text x="140" y="1514" text-anchor="middle" font-family="Arial Black" font-size="13" fill="#111">TISSUES</text>'
          '<text x="140" y="1532" text-anchor="middle" font-family="Arial Black" font-size="11" fill="#c0392b">(1 per person)</text>')
    s += ('<g stroke="#111" stroke-width="5"><ellipse cx="300" cy="1530" rx="56" ry="16" fill="#f4f1ea"/>'
          + "".join(f'<circle cx="{270 + k * 20}" cy="{1518 - (k % 2) * 6}" r="9" fill="{c}"/>' for k, c in enumerate(("#e0304a", "#ffffff", "#2fae6a", "#ffffff"))) + '</g>')
    if box:
        s += cardboard_box(860, 1470, 0.8, items=False)
    if envelope:
        s += ('<g transform="translate(560,1420) rotate(-4)" stroke="#111" stroke-width="6"><rect x="-120" y="-70" width="240" height="140" fill="#f4f1ea"/>'
              '<path d="M-120 -70 L0 10 L120 -70" fill="none"/><text x="0" y="52" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#c0392b" stroke="none">SEVERANCE</text></g>')
    for x in range(20, 1080, 110):
        s += f'<path d="M{x} 1620 L{x + 10} 1990" stroke="#97845f" stroke-width="4"/>'
    s += bill_paper(240, 1720, -8, "NDA") + bill_paper(760, 1760, 10, "SIGN HERE") + sticky(480, 1700, 6)
    return s

def unemployment_office(t, serving=3):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#7f8a80"/>'
    s += '<rect x="-100" y="1080" width="1300" height="260" fill="#6c7a6e"/><path d="M-100 1080 L1200 1080" stroke="#111" stroke-width="6"/>'
    for k in range(9):                                                                               # water stains
        s += f'<ellipse cx="{(k * 173) % 1200 - 50}" cy="{500 + (k * 97) % 160}" rx="{40 + k % 3 * 18}" ry="{18 + k % 2 * 10}" fill="#6f7a70" opacity="0.6"/>'
    s += ('<g stroke="#111" stroke-width="8"><rect x="300" y="500" width="480" height="150" rx="10" fill="#1d1d24"/></g>'
          '<text x="540" y="560" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">NOW SERVING</text>'
          f'<text x="540" y="630" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="64" fill="#ff3b5c">{serving:03d}</text>')
    s += ('<g stroke="#111" stroke-width="7"><rect x="-40" y="700" width="520" height="330" fill="#9aa39a"/><rect x="-20" y="720" width="480" height="230" fill="#cfe0e8" opacity="0.7"/>'
          '<rect x="620" y="700" width="460" height="330" fill="#9aa39a"/><rect x="640" y="720" width="420" height="230" fill="#2b2b35"/></g>'
          '<g transform="translate(850,830) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-120" y="-40" width="240" height="80" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b" stroke="none">CLOSED</text>'
          '<text x="0" y="28" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="18" fill="#111" stroke="none">(lunch. since 2019)</text></g>'
          '<text x="220" y="1000" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#111">WINDOW 1</text>')
    s += role_npc("clerk", 220, 960, 0.55, "meh", t)
    s += poster_free(110, 1180, "#ffe14d", ["PLEASE WAIT", "(forever)"], -3) + poster_free(470, 1190, "#bfe3ff", ["HAVE YOU TRIED", "HAVING MONEY?"], 2)
    s += poster_free(860, 1180, "#ff8fb1", ["JOBS!", "(none)"], -2)
    s += ('<g stroke="#111" stroke-width="5"><rect x="1000" y="1230" width="70" height="90" rx="8" fill="#e0304a"/><rect x="1014" y="1252" width="42" height="20" fill="#f4f1ea"/></g>'
          '<text x="1035" y="1222" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111">TAKE #</text>')
    s += wall_clock(150, 560, t, hour=4) + fluorescent(260, 420, t, flick=True) + fluorescent(820, 430, t)
    s += crack_free(880, 480) + crack_free(60, 1100)
    s += string_lights([(-40, 470), (540, 488), (1120, 470)], t, cols=("#e8f6ff", "#bfc6d0", "#ffe14d"))
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#9a9a86" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1340, 2100, 90)):
        for j, x in enumerate(range(-100, 1200, 90)):
            if (i + j) % 2:
                s += f'<rect x="{x}" y="{y}" width="90" height="90" fill="#8a8a76"/>'
    return s

def poster_free(x, y, col, lines, rot=0):
    s = (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="5"><rect x="-150" y="-60" width="300" height="120" fill="{col}"/>'
         '<circle cx="-130" cy="-46" r="6" fill="#c0392b"/><circle cx="130" cy="-46" r="6" fill="#c0392b"/>')
    for k, ln in enumerate(lines):
        s += f'<text x="0" y="{-6 + k * 36}" text-anchor="middle" font-family="Arial Black" font-size="{28 if k == 0 else 22}" fill="#111" stroke="none">{ln}</text>'
    return s + '</g>'

def plastic_chairs(y, xs, t):
    s = ""
    for x in xs:
        s += (f'<g stroke="#111" stroke-width="6"><path d="M{x - 60} {y - 120} L{x + 60} {y - 120} L{x + 56} {y - 20} L{x - 56} {y - 20} Z" fill="#e07a3a"/>'
              f'<rect x="{x - 66}" y="{y - 24}" width="132" height="24" rx="6" fill="#e07a3a"/><path d="M{x - 50} {y} L{x - 56} {y + 90} M{x + 50} {y} L{x + 56} {y + 90}" stroke-width="8"/></g>')
    return s

def unemp_fg(t):
    s = ""
    for x in (-20, 360, 720, 1100):                                                                  # stanchions + rope
        s += f'<g stroke="#111" stroke-width="6"><rect x="{x - 10}" y="1720" width="20" height="200" fill="#c9a24a"/><ellipse cx="{x}" cy="1925" rx="44" ry="12" fill="#c9a24a"/><circle cx="{x}" cy="1712" r="16" fill="#e0c060"/></g>'
    for a, b in ((-20, 360), (360, 720), (720, 1100)):
        s += f'<path d="M{a} 1740 Q{(a + b) / 2} 1810 {b} 1740" fill="none" stroke="#111" stroke-width="18"/><path d="M{a} 1740 Q{(a + b) / 2} 1810 {b} 1740" fill="none" stroke="#c0392b" stroke-width="10"/>'
    s += ('<g transform="translate(560,1900)" stroke="#111" stroke-width="5"><path d="M-60 0 L0 -150 L60 0 Z" fill="#ffe14d"/>'
          '<text x="0" y="-40" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">WET</text>'
          '<text x="0" y="-18" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">FLOOR</text></g>')
    s += bill_paper(200, 1880, -12, "FORM 27-B") + bill_paper(880, 1890, 9, "FORM 27-C")
    return s

def number_ticket(x, y, n, rot=-8, sc=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="4"><rect x="-56" y="-34" width="112" height="68" fill="#ff8fb1"/>'
            f'<text x="0" y="16" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="40" fill="#111" stroke="none">#{n}</text></g>')

def ceo_dream_cloud(t, dy=140):
    """being his own boss, drawn into the dream cloud: corner office, CEO nameplate, the old boss brings coffee"""
    import ep_rent as R, chars as CH, ep_9to5 as E
    clip = "".join(f'<circle cx="{x}" cy="{y + dy}" r="{r + 6}"/>' for x, y, r in R.CLOUD)
    s = f'<defs><clipPath id="ceo">{clip}</clipPath></defs><g clip-path="url(#ceo)">'
    s += f'<rect x="100" y="{300 + dy}" width="900" height="900" fill="#ffb347"/>'
    s += f'<rect x="100" y="{300 + dy}" width="900" height="300" fill="#ff8f6a"/>'
    for k, (bx, bh) in enumerate(((180, 260), (280, 360), (400, 220), (520, 400), (650, 300), (760, 380), (880, 250))):
        s += f'<rect x="{bx}" y="{820 + dy - bh}" width="90" height="{bh}" fill="#3a3a66" stroke="#111" stroke-width="4"/>'
        for w in range(3):
            s += f'<rect x="{bx + 14 + w * 24}" y="{840 + dy - bh}" width="12" height="16" fill="#ffd76a"/>'
    s += f'<path d="M100 {820 + dy} L1000 {820 + dy}" stroke="#111" stroke-width="8"/>'
    s += f'<rect x="100" y="{820 + dy}" width="900" height="400" fill="#5a3e2b"/>'
    s += (f'<g transform="translate(560,{700 + dy})" stroke="#111" stroke-width="6"><path d="M-110 -40 C-110 -150 110 -150 110 -40 L110 120 L-110 120 Z" fill="#7a1530"/></g>')  # big chair
    s += DT_head(560, 690 + dy, 0.62, t)
    s += (f'<g transform="translate(560,{900 + dy})" stroke="#111" stroke-width="7"><rect x="-300" y="-40" width="600" height="60" fill="#3a2418"/>'
          '<path d="M-150 -40 L150 -40 L130 -70 L-130 -70 Z" fill="#f2c230"/>'
          '<text x="0" y="-48" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111" stroke="none">CEO: BRERJAK</text></g>')
    for k in range(4):
        s += E.cash_stack(300 + k * 30, 845 + dy - k * 12, -6 + 4 * k, 0.9)
    s += CH.wrap(E.boss("shock", arm=((90, -420), (150, -470))), 860, 1130 + dy, 0.42)
    s += (f'<g transform="translate(925,{920 + dy})" stroke="#111" stroke-width="4"><path d="M-16 -24 L16 -24 L12 20 L-12 20 Z" fill="#ffffff"/>'
          '<path d="M-14 -30 C-6 -46 6 -46 14 -30" fill="none" stroke="#bfc6d0"/></g>')
    s += (f'<g transform="translate(820,{620 + dy}) rotate(4)" stroke="#111" stroke-width="4"><rect x="-90" y="-26" width="180" height="52" rx="10" fill="#ffffff"/>'
          '<text x="0" y="9" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">your latte, sir</text></g>')
    for k in range(6):
        ph = (t * 0.8 + k / 6) % 1
        x = 260 + k * 110
        s += f'<path d="M{x} {560 + dy - 30 * ph:.0f} l8 18 l20 4 l-16 12 l4 20 l-16 -10 l-16 10 l4 -20 l-16 -12 l20 -4 Z" fill="#ffe14d" stroke="#111" stroke-width="3" opacity="{1 - ph:.2f}"/>'
    return s + '</g>'

def DT_head(x, y, sc, t):
    import build_part3 as B
    shades = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
              '<rect x="-150" y="-40" width="130" height="60" rx="20" fill="#111"/><rect x="20" y="-40" width="130" height="60" rx="20" fill="#111"/>'
              '<path d="M-20 -20 L20 -20" stroke-width="10"/><path d="M-130 -30 L-60 -30" stroke="#ffffff" stroke-width="6" opacity="0.6"/></g>')
    return jak_head(x, y + 40 * sc, sc, B.sface("win")) + shades

# ---------- ep07 'Two Jobs': night security lobby, CCTV wall, coffee shop, guard cap / apron, sleep-in dream ----------
GUARD_CAP = ('<g stroke="#111" stroke-width="6"><path d="M-74 -372 C-70 -452 70 -452 74 -372 Z" fill="#1d2440"/>'
             '<path d="M-86 -374 L86 -374 L70 -352 L-70 -352 Z" fill="#111"/><path d="M-12 -432 L12 -432 L10 -404 L-10 -404 Z" fill="#f2c230" stroke-width="4"/></g>'
             '<g stroke="#111" stroke-width="4"><path d="M-30 -200 L-10 -200 L-14 -176 L-26 -176 Z" fill="#f2c230"/></g>')
APRON = ('<g stroke="#111" stroke-width="5"><path d="M-44 -252 C-30 -280 30 -280 44 -252" fill="none" stroke-width="7"/>'
         '<path d="M-50 -250 L50 -250 L60 -104 L-60 -104 Z" fill="#3f6b4a"/>'
         '<rect x="-36" y="-236" width="72" height="26" rx="6" fill="#f4f1ea" stroke-width="3"/>'
         '<text x="0" y="-217" text-anchor="middle" font-family="Arial Black" font-size="15" fill="#111" stroke="none">JAK :)</text>'
         '<text x="0" y="-170" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#f4f1ea" stroke="none">BEAN</text>'
         '<text x="0" y="-150" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#f4f1ea" stroke="none">THERE</text>'
         '<path d="M-40 -132 L40 -132" stroke="#2c4d35" stroke-width="5"/></g>')

def paper_cup(x, y, sc=1.0, lid=True, txt=""):
    s = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5"><path d="M-26 -60 L26 -60 L20 0 L-20 0 Z" fill="#f4f1ea"/>'
         '<rect x="-24" y="-40" width="48" height="18" fill="#6b4a33" stroke-width="3"/>')
    if lid:
        s += '<rect x="-30" y="-72" width="60" height="14" rx="5" fill="#ffffff"/>'
    if txt:
        s += f'<text x="0" y="-14" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="13" fill="#111" stroke="none">{txt}</text>'
    return s + '</g>'

def janitor(x, y, sc, t):
    s = npc_stand(x, y, sc, coat="#5a6a7a", mood="meh", hair="#888888")
    sw = 10 * math.sin(t * 5)
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
          f'<path d="M50 -200 L{120 + sw:.0f} 0" stroke-width="10"/><path d="M{90 + sw:.0f} 0 L{150 + sw:.0f} 0 L{140 + sw:.0f} 20 L{100 + sw:.0f} 20 Z" fill="#d8d0b8"/>'
          '<path d="M-150 -60 L-60 -60 L-70 20 L-140 20 Z" fill="#f2c230"/><path d="M-150 -40 L-60 -40" stroke-width="4"/>'
          '<text x="-105" y="-10" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">MOP</text></g>')
    return s

def security_lobby(t, hour=10):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#3d4352"/>'
    for x in range(-100, 1200, 180):
        s += f'<path d="M{x} 440 L{x} 1340" stroke="#353a48" stroke-width="6"/>'
    for k in range(7):                                                                              # water stains
        s += f'<ellipse cx="{(k * 191) % 1200 - 40}" cy="{1000 + (k * 83) % 240}" rx="{36 + k % 3 * 16}" ry="{16 + k % 2 * 8}" fill="#363b49" opacity="0.7"/>'
    # glass doors to the night street
    s += '<g stroke="#111" stroke-width="8"><rect x="-30" y="540" width="400" height="800" fill="#0f1426"/></g>'
    s += '<circle cx="300" cy="640" r="34" fill="#f4f1ea" opacity="0.85"/>'
    for k in range(9):
        s += f'<circle cx="{(k * 67) % 360}" cy="{580 + (k * 41) % 200}" r="3" fill="#ffffff"/>'
    s += ('<path d="M90 1340 L90 900 C90 870 150 870 150 900" fill="none" stroke="#111" stroke-width="10"/>'
          '<ellipse cx="150" cy="912" rx="26" ry="12" fill="#ffd76a"/><path d="M150 920 L80 1340 L230 1340 Z" fill="#ffd76a" opacity="0.12"/>'
          '<path d="M170 540 L170 1340" stroke="#111" stroke-width="8"/>'
          '<path d="M20 700 L120 600 M200 1200 L330 1070 M40 1250 L110 1180" stroke="#8fb3d9" stroke-width="5" opacity="0.4"/>')
    s += ('<g stroke="#111" stroke-width="4"><rect x="40" y="980" width="110" height="44" fill="#f4f1ea"/><rect x="200" y="980" width="110" height="44" fill="#f4f1ea"/></g>'
          '<text x="95" y="1012" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#111">PUSH</text>'
          '<text x="255" y="1012" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#111">PULL</text>'
          '<g transform="translate(180,780) rotate(-3)" stroke="#111" stroke-width="4"><rect x="-130" y="-34" width="260" height="68" fill="#ffe14d"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">NO LOITERING</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="16" fill="#111" stroke="none">(except the guard)</text></g>')
    # CCTV wall
    s += '<g stroke="#111" stroke-width="8"><rect x="450" y="520" width="600" height="380" rx="10" fill="#1d1d24"/></g>'
    for k in range(6):
        cx, cy = 470 + (k % 3) * 194, 540 + (k // 3) * 176
        on = 0.35 if (k == 4 and int(t * 9) % 5 == 0) else 1.0
        s += f'<rect x="{cx}" y="{cy}" width="176" height="160" fill="#2f4a3a" stroke="#111" stroke-width="5" opacity="{on}"/>'
        for j in range(0, 160, 16):
            s += f'<path d="M{cx} {cy + j} L{cx + 176} {cy + j}" stroke="#25382d" stroke-width="3"/>'
        s += f'<text x="{cx + 8}" y="{cy + 22}" font-family="Courier New, monospace" font-weight="bold" font-size="18" fill="#bfffd0">CAM{k + 1}</text>'
        s += f'<rect x="{cx + 40 + (k * 23) % 70}" y="{cy + 80}" width="50" height="60" fill="#3f6a52"/>'
    s += '<circle cx="1030" cy="536" r="8" fill="#ff3b5c"/>'
    s += poster_free(740, 990, "#ffe14d", ["SEE SOMETHING?", "SAY NOTHING."], 2)
    s += ('<g transform="translate(1000,1180) rotate(3)" stroke="#111" stroke-width="5"><rect x="-80" y="-90" width="160" height="180" fill="#8a7a3a"/>'
          '<rect x="-60" y="-70" width="120" height="110" fill="#d9d9d9"/><path d="M-30 -10 L-18 -10 M18 -10 L30 -10 M-12 20 L12 20" stroke-width="4"/>'
          '<text x="0" y="70" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#f4f1ea" stroke="none">EMPLOYEE OF</text>'
          '<text x="0" y="86" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#f4f1ea" stroke="none">THE MONTH (nobody)</text></g>')
    s += poster_free(560, 1160, "#bfe3ff", ["NIGHT SHIFT", "= FAMILY"], -3)
    s += wall_clock(420, 1090, t, hour=hour) + fluorescent(300, 420, t, flick=True) + fluorescent(820, 430, t)
    s += crack_free(430, 470) + crack_free(1060, 940)
    s += string_lights([(-40, 470), (540, 486), (1120, 470)], t, cols=("#e8f6ff", "#bfc6d0", "#ff3b5c"))
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#2f3440" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1340, 2100, 100)):
        for j, x in enumerate(range(-100, 1200, 100)):
            if (i + j) % 2:
                s += f'<rect x="{x}" y="{y}" width="100" height="100" fill="#2a2e39"/>'
    s += '<path d="M600 1360 L560 1700 M660 1360 L640 1600" stroke="#8fb3d9" stroke-width="8" opacity="0.15"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="380" y="1200" width="70" height="140" fill="#c0392b"/><rect x="392" y="1220" width="46" height="40" fill="#f4f1ea"/></g>'
          '<text x="415" y="1300" text-anchor="middle" font-family="Arial Black" font-size="12" fill="#f4f1ea">FIRE</text>')
    return s

def guard_desk_fg(t, cups=1, asleep=False):
    s = ('<g stroke="#111" stroke-width="7"><path d="M-40 1570 L1120 1570 L1120 1630 L-40 1630 Z" fill="#9aa0a8"/>'
         '<path d="M-20 1630 L1100 1630 L1100 2000 L-20 2000 Z" fill="#5a606a"/></g>')
    for x in range(40, 1080, 140):
        s += f'<path d="M{x} 1650 L{x} 1990" stroke="#4e535c" stroke-width="5"/>'
    s += ('<g transform="translate(540,1760)" stroke="#111" stroke-width="6"><rect x="-170" y="-46" width="340" height="92" rx="10" fill="#1d2440"/>'
          '<text x="0" y="16" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#f2c230" stroke="none">SECURITY</text></g>')
    for k in range(min(cups, 9)):                                                                   # coffee cups pile up
        s += paper_cup(840 + (k % 4) * 64, 1576 - (k // 4) * 70, 0.95, lid=k % 2 == 0)
    s += ('<g transform="translate(180,1560) rotate(-6)" stroke="#111" stroke-width="5"><rect x="-110" y="-30" width="220" height="40" fill="#f4f1ea"/>'
          '<text x="0" y="-2" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">INCIDENTS: 0</text></g>'
          '<g transform="translate(340,1540)" stroke="#111" stroke-width="5"><rect x="-18" y="-70" width="36" height="76" rx="6" fill="#2b2b35"/><path d="M8 -70 L8 -100" stroke-width="6"/>'
          '<circle cx="0" cy="-40" r="8" fill="#39ff88"/></g>'
          '<g transform="translate(700,1556) rotate(8)" stroke="#111" stroke-width="5"><rect x="-70" y="-30" width="140" height="44" fill="#ff8fb1"/>'
          '<circle cx="-30" cy="-34" r="16" fill="#c98a4a"/><circle cx="20" cy="-34" r="16" fill="#e0b4d0"/></g>'
          '<text x="700" y="1580" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#111" transform="rotate(8 700 1580)">DONUTS (old)</text>')
    s += sticky(120, 1850, -8) + sticky(980, 1880, 6, "#ff8fb1") + bill_paper(860, 1900, 10, "TIMESHEET")
    return s

def cctv_close(t, sleeping=True, k=1.0):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#101318"/>'
    s += '<g stroke="#111" stroke-width="12"><rect x="40" y="500" width="1000" height="1240" rx="20" fill="#1d1d24"/></g>'
    feeds = []
    for i in range(4):
        x, y = 70 + (i % 2) * 480, 530 + (i // 2) * 600
        s += f'<rect x="{x}" y="{y}" width="460" height="580" fill="#2f4a3a" stroke="#111" stroke-width="6"/>'
        feeds.append((x, y))
    def scan(x, y):
        return "".join(f'<path d="M{x} {y + j} L{x + 460} {y + j}" stroke="#25382d" stroke-width="4" opacity="0.8"/>' for j in range(0, 580, 18))
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = feeds
    # CAM1 parking lot: a raccoon in a trash can
    s += f'<path d="M{x0} {y0 + 420} L{x0 + 460} {y0 + 420}" stroke="#bfffd0" stroke-width="4" opacity="0.5"/>'
    s += (f'<g transform="translate({x0 + 230},{y0 + 470})" stroke="#111" stroke-width="5"><rect x="-70" y="-80" width="140" height="130" fill="#4f7a62"/>'
          f'<ellipse cx="{10 * math.sin(t * 8):.0f}" cy="-100" rx="44" ry="34" fill="#9ab8a6"/><rect x="{-28 + 10 * math.sin(t * 8):.0f}" y="-112" width="56" height="16" fill="#111"/>'
          f'<circle cx="{-14 + 10 * math.sin(t * 8):.0f}" cy="-104" r="5" fill="#bfffd0"/><circle cx="{14 + 10 * math.sin(t * 8):.0f}" cy="-104" r="5" fill="#bfffd0"/></g>')
    # CAM2 hallway: vending machine being shaken by a grey NPC
    s += (f'<g transform="translate({x1 + 160},{y1 + 520})"><rect x="-70" y="-300" width="140" height="300" fill="#4f7a62" stroke="#111" stroke-width="5" transform="rotate({4 * math.sin(t * 20):.1f})"/></g>')
    s += f'<g opacity="0.85">{npc_stand(x1 + 320, y1 + 540, 0.75, coat="#4f7a62", mood="meh", hair="#3a5a48", arm_up=True)}</g>'
    # CAM3 lobby: empty... a shadow
    s += f'<path d="M{x2} {y2 + 440} L{x2 + 460} {y2 + 440}" stroke="#bfffd0" stroke-width="4" opacity="0.5"/>'
    s += f'<g opacity="0.55">{npc_stand(x2 + 330, y2 + 470, 0.6, coat="#1d2a22", mood="meh", hair="#1d2a22")}</g>'
    s += f'<text x="{x2 + 330}" y="{y2 + 180}" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#bfffd0" opacity="0.8">?</text>'
    # CAM4 the security desk: the guard, asleep
    s += (f'<rect x="{x3 + 40}" y="{y3 + 380}" width="380" height="200" fill="#4f7a62" stroke="#111" stroke-width="5"/>'
          f'<g transform="translate({x3 + 230},{y3 + 360}) rotate({-14 if sleeping else 0})" stroke="#111" stroke-width="5">'
          '<ellipse cx="-40" cy="-90" rx="20" ry="60" fill="#9ab8a6" transform="rotate(-20 -40 -90)"/><ellipse cx="40" cy="-90" rx="20" ry="60" fill="#9ab8a6" transform="rotate(30 40 -90)"/>'
          '<ellipse cx="0" cy="0" rx="90" ry="76" fill="#9ab8a6"/><path d="M-40 0 L-14 0 M14 0 L40 0" stroke-width="6"/><path d="M-90 -40 C-80 -110 80 -110 90 -40 Z" fill="#1d2a22"/></g>')
    if sleeping:
        s += "".join(f'<text x="{x3 + 320 + 30 * j}" y="{y3 + 240 - 50 * j - 12 * math.sin(t * 4 + j):.0f}" font-family="Arial Black" font-size="{36 + 10 * j}" fill="#bfffd0">z</text>' for j in range(3))
    for (x, y), lab in zip(feeds, ("CAM1 PARKING", "CAM2 HALL", "CAM3 LOBBY", "CAM4 DESK")):
        s += scan(x, y)
        s += f'<text x="{x + 14}" y="{y + 36}" font-family="Courier New, monospace" font-weight="bold" font-size="30" fill="#bfffd0">{lab}</text>'
        s += f'<text x="{x + 446}" y="{y + 566}" text-anchor="end" font-family="Courier New, monospace" font-weight="bold" font-size="26" fill="#bfffd0">03:47:{int(t * 12) % 60:02d}</text>'
        if int(t * 3) % 2 == 0:
            s += f'<circle cx="{x + 430}" cy="{y + 26}" r="10" fill="#ff3b5c"/>'
    s += '<path d="M40 1740 L1040 1740 L1080 1900 L0 1900 Z" fill="#2b2b35" stroke="#111" stroke-width="8"/>'
    return s

def cafe(t, tickets=3):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#a89a86"/>'
    for i, y in enumerate(range(940, 1220, 40)):                                                   # subway tile
        for x in range(-100 + (i % 2) * 40, 1200, 80):
            s += f'<rect x="{x}" y="{y}" width="76" height="36" fill="#b7ab98" stroke="#9a8d79" stroke-width="2"/>'
    for k in range(6):
        s += f'<ellipse cx="{(k * 211) % 1200}" cy="{620 + (k * 59) % 200}" rx="{30 + k % 3 * 16}" ry="{14 + k % 2 * 8}" fill="#9d8f7b" opacity="0.6"/>'
    # chalk menu board
    s += '<g stroke="#111" stroke-width="10"><rect x="60" y="510" width="560" height="400" rx="8" fill="#1f2a24"/></g>'
    s += '<text x="340" y="580" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="46" fill="#f4f1ea">MENU</text>'
    for k, (a, b, c) in enumerate((("COFFEE", "$4", "#f4f1ea"), ("OAT MILK", "+$9", "#f4f1ea"), ("SMILE", "FREE*", "#ffe14d"),
                                   ("SLEEP", "SOLD OUT", "#ff8fb1"), ("FEELINGS", "N/A", "#bfe3ff"))):
        s += (f'<text x="100" y="{640 + k * 54}" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="34" fill="{c}">{a}</text>'
              f'<text x="580" y="{640 + k * 54}" text-anchor="end" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="34" fill="{c}">{b}</text>')
    # window: 5 AM, still dark
    s += '<g stroke="#111" stroke-width="10"><rect x="680" y="510" width="360" height="330" fill="#2b2a55"/></g>'
    s += '<rect x="685" y="720" width="350" height="115" fill="#6a4a6a"/><rect x="685" y="790" width="350" height="45" fill="#c97a5a"/>'
    for k, (bx, bh) in enumerate(((700, 120), (770, 180), (850, 100), (920, 160), (980, 130))):
        s += f'<rect x="{bx}" y="{835 - bh}" width="56" height="{bh}" fill="#232338"/>'
    s += '<path d="M860 510 L860 840 M680 670 L1040 670" stroke="#111" stroke-width="8"/>'
    s += '<text x="860" y="880" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#3a2f22">OPEN 5AM (why)</text>'
    # shelf with mugs + bean bags
    s += '<path d="M640 930 L1080 930" stroke="#111" stroke-width="12"/><path d="M640 930 L1080 930" stroke="#6b4a33" stroke-width="6"/>'
    for k in range(5):
        s += f'<rect x="{660 + k * 80}" y="880" width="50" height="50" rx="6" fill="{("#f4f1ea", "#ff8fb1", "#bfe3ff", "#ffe14d", "#f4f1ea")[k]}" stroke="#111" stroke-width="5"/>'
    s += poster_free(220, 1000, "#ff8fb1", ["SMILE!", "(mandatory)"], -3)
    # ticket rail with orders piling up
    s += '<path d="M540 1000 L1040 1000" stroke="#111" stroke-width="10"/>'
    for k in range(min(tickets, 9)):
        s += (f'<g transform="translate({580 + k * 52},{1050 + 6 * math.sin(t * 6 + k):.0f}) rotate({(-6, 4, -2, 7, -5)[k % 5]})" stroke="#111" stroke-width="4">'
              '<rect x="-24" y="-50" width="48" height="96" fill="#f4f1ea"/><path d="M-14 -24 L14 -24 M-14 -6 L14 -6 M-14 12 L8 12" stroke-width="3"/></g>')
    # back counter + espresso machine
    s += '<g stroke="#111" stroke-width="7"><rect x="-40" y="1200" width="1160" height="140" fill="#7a6248"/></g>'
    s += ('<g transform="translate(300,1200)" stroke="#111" stroke-width="7"><rect x="-200" y="-190" width="400" height="190" rx="14" fill="#c9ced6"/>'
          '<rect x="-180" y="-170" width="360" height="40" fill="#e8edf2"/><circle cx="-90" cy="-70" r="34" fill="#f4f1ea"/><circle cx="90" cy="-70" r="34" fill="#f4f1ea"/>'
          '<path d="M-90 -70 L-80 -92 M90 -70 L104 -60" stroke-width="5"/><rect x="-30" y="-120" width="60" height="40" fill="#2b2b35"/></g>')
    for k in range(3):
        ph = (t * 1.3 + k / 3) % 1
        s += f'<circle cx="{300 + 30 * math.sin(k + t * 3):.0f}" cy="{1000 - 120 * ph:.0f}" r="{20 + 20 * ph:.0f}" fill="#ffffff" opacity="{0.5 * (1 - ph):.2f}"/>'
    s += fluorescent(300, 420, t) + fluorescent(800, 430, t, flick=True)
    for x in (180, 540, 900):                                                                       # pendant lamps
        s += f'<path d="M{x} 440 L{x} 480" stroke="#111" stroke-width="5"/><path d="M{x - 40} 500 L{x + 40} 500 L{x + 24} 478 L{x - 24} 478 Z" fill="#3a3f48" stroke="#111" stroke-width="5"/>'
    s += crack_free(640, 960) + crack_free(40, 920)
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#8a6a4a" stroke="#111" stroke-width="6"/>'
    for y in range(1380, 2100, 70):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#7a5a3c" stroke-width="5"/>'
    return s

def cafe_counter_fg(t, x1=720):
    s = (f'<g stroke="#111" stroke-width="7"><path d="M-40 1560 L{x1} 1560 L{x1} 1620 L-40 1620 Z" fill="#c9b591"/>'
         f'<path d="M-20 1620 L{x1 - 20} 1620 L{x1 - 20} 2000 L-20 2000 Z" fill="#6b4a33"/></g>')
    for x in range(20, x1 - 20, 60):
        s += f'<path d="M{x} 1640 L{x} 1990" stroke="#5a3e2b" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="6"><rect x="40" y="1680" width="300" height="200" rx="10" fill="#cfe8ff" opacity="0.9"/></g>'
          + "".join(f'<path d="M{80 + k * 70} 1800 C{90 + k * 70} 1760 {130 + k * 70} 1760 {140 + k * 70} 1800 Z" fill="#e0a64a" stroke="#111" stroke-width="4"/>' for k in range(4))
          + '<text x="190" y="1860" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111">CROISSANT (day 4)</text>')
    s += ('<g transform="translate(620,1520)" stroke="#111" stroke-width="5"><path d="M-40 -70 L40 -70 L34 30 L-34 30 Z" fill="#cfe8ff" opacity="0.9"/>'
          '<text x="0" y="-26" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">TIPS</text>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#c0392b" stroke="none">(pls)</text>'
          '<circle cx="-10" cy="18" r="7" fill="#c9a24a"/></g>')
    s += ('<g transform="translate(470,1530)" stroke="#111" stroke-width="5"><rect x="-60" y="-50" width="120" height="80" fill="#2b2b35"/>'
          '<rect x="-46" y="-40" width="92" height="30" fill="#39ff88"/><text x="0" y="-18" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="18" fill="#111" stroke="none">$4.00</text></g>')
    for k in range(4):
        s += paper_cup(80 + k * 10, 1560 - k * 16, 0.8, lid=False)
    s += sticky(400, 1940, -6) + bill_paper(560, 1930, 8, "WIFI: ASK LATER")
    return s

def sleep_dream_cloud(t, dy=140):
    """sleeping in, drawn into the dream cloud: giant silk bed, sleep mask, WAKE UP: NEVER"""
    import ep_rent as R
    clip = "".join(f'<circle cx="{x}" cy="{y + dy}" r="{r + 6}"/>' for x, y, r in R.CLOUD)
    s = f'<defs><clipPath id="slp">{clip}</clipPath></defs><g clip-path="url(#slp)">'
    s += f'<rect x="100" y="{300 + dy}" width="900" height="900" fill="#2a1f55"/>'
    for k in range(14):
        s += f'<circle cx="{150 + (k * 131) % 800}" cy="{360 + dy + (k * 47) % 220}" r="4" fill="#ffffff" opacity="{0.5 + 0.5 * math.sin(t * 5 + k):.2f}"/>'
    s += f'<circle cx="820" cy="{430 + dy}" r="50" fill="#ffe9a8"/><circle cx="845" cy="{415 + dy}" r="44" fill="#2a1f55"/>'
    for k, (bx, bh) in enumerate(((140, 200), (240, 300), (360, 180), (480, 260), (620, 220), (740, 320), (880, 200))):
        s += f'<rect x="{bx}" y="{720 + dy - bh}" width="90" height="{bh}" fill="#3a3a66" stroke="#111" stroke-width="4"/>'
        for w in range(3):
            s += f'<rect x="{bx + 14 + w * 24}" y="{740 + dy - bh}" width="12" height="16" fill="#ffd76a"/>'
    s += f'<rect x="100" y="{720 + dy}" width="900" height="480" fill="#4a2d5a"/>'
    # the giant bed
    s += (f'<g transform="translate(560,{850 + dy})" stroke="#111" stroke-width="7"><rect x="-330" y="-150" width="660" height="80" rx="30" fill="#7a1530"/>'
          '<rect x="-340" y="-80" width="680" height="200" rx="40" fill="#b06bff"/>'
          '<ellipse cx="-180" cy="-70" rx="110" ry="50" fill="#f4f1ea"/><ellipse cx="40" cy="-74" rx="110" ry="50" fill="#f4f1ea"/>'
          '<path d="M-260 10 C-100 -30 100 -30 330 20 L330 120 L-260 120 Z" fill="#d6a6ff"/></g>')
    import detail as _D
    s += _D.jak_head(400, 800 + dy, 0.5, B.sface("smirk"), ears_up=False)
    s += (f'<g transform="translate(400,{790 + dy})" stroke="#111" stroke-width="5"><rect x="-80" y="-30" width="160" height="44" rx="20" fill="#ff8fb1"/>'
          '<text x="0" y="0" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111" stroke="none">DO NOT</text></g>')
    s += "".join(f'<text x="{500 + 40 * j}" y="{720 + dy - 50 * j - 10 * math.sin(t * 4 + j):.0f}" font-family="Arial Black" font-size="{38 + 10 * j}" fill="#bfe3ff" stroke="#111" stroke-width="4" paint-order="stroke">z</text>' for j in range(3))
    s += (f'<g transform="translate(860,{770 + dy}) rotate(6)" stroke="#111" stroke-width="5"><rect x="-110" y="-46" width="220" height="92" rx="14" fill="#111"/>'
          '<text x="0" y="-8" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#39ff88" stroke="none">WAKE UP:</text>'
          '<text x="0" y="28" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#39ff88" stroke="none">NEVER</text></g>')
    s += (f'<g transform="translate(250,{1010 + dy})" stroke="#111" stroke-width="5"><rect x="-90" y="-20" width="180" height="30" fill="#f2c230"/>'
          '<path d="M-60 -20 C-50 -60 -10 -60 0 -20 Z" fill="#e0a64a"/><ellipse cx="50" cy="-30" rx="22" ry="14" fill="#f4f1ea"/></g>')
    return s + '</g>'

# ---------- ep08 'The Course Scam': guru, phone ad, pawn shop, laptop download, the PDF, strip-mall 'HQ' ----------
def guru(x, y, sc=1.0, t=0.0, mood="smug", fan=True):
    """grey wojak guru: slick hair, shades, open white shirt, gold chain, fan of (prop) cash"""
    s = npc_stand(x, y, sc, coat="#f4f1ea", mood=mood, hair="#111111", arm_up=fan)
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<path d="M-56 -350 C-40 -400 40 -404 60 -356 C30 -372 -20 -372 -56 -350 Z" fill="#111"/>'
          '<rect x="-46" y="-342" width="40" height="24" rx="8" fill="#111"/><rect x="6" y="-342" width="40" height="24" rx="8" fill="#111"/>'
          '<path d="M-6 -332 L6 -332" stroke-width="4"/><path d="M-40 -336 L-20 -336" stroke="#ffffff" stroke-width="3" opacity="0.7"/>'
          '<path d="M-26 -262 L0 -200 L26 -262 Z" fill="#c9a98a"/>'
          '<path d="M-24 -258 C-14 -214 14 -214 24 -258" fill="none" stroke="#f2c230" stroke-width="7"/>'
          '<circle cx="0" cy="-222" r="10" fill="#f2c230"/>'
          '<path d="M-58 -120 L58 -120" stroke="#2b2b35" stroke-width="14"/><rect x="-12" y="-128" width="24" height="16" fill="#f2c230" stroke-width="3"/></g>')
    if fan:
        w = 6 * math.sin(t * 9)
        s += f'<g transform="translate({x + 110 * sc:.0f},{y - 330 * sc:.0f}) scale({sc}) rotate({w:.1f})" stroke="#111" stroke-width="4">'
        for k in range(5):
            s += f'<rect x="-14" y="-90" width="40" height="86" rx="4" fill="#5fbf6a" transform="rotate({-40 + k * 20})"/>'
        s += '</g>'
    return s

def guru_ad(t, spots=3, cap=0):
    """phone-screen guru ad (inside the phone_frame screen 228..852 x 380..1580)"""
    s = '<clipPath id="adclip"><rect x="228" y="380" width="624" height="1200" rx="30"/></clipPath><g clip-path="url(#adclip)">'
    s += '<rect x="228" y="380" width="624" height="1200" fill="#ffb347"/><rect x="228" y="380" width="624" height="420" fill="#ff8f6a"/>'
    for k, (bx, bh) in enumerate(((240, 220), (330, 320), (440, 180), (540, 360), (660, 260), (760, 300))):
        s += f'<rect x="{bx}" y="{900 - bh}" width="80" height="{bh}" fill="#6a4a7a" stroke="#111" stroke-width="4"/>'
    s += '<rect x="228" y="900" width="624" height="700" fill="#8a8a96"/>'
    import ep_rent as R
    s += '<g transform="translate(560,1180) scale(0.72)">' + R.supercar(0, 0) + '</g>'
    s += guru(430, 1500, 0.95, t, "smug")
    for k in range(7):                                                                  # money rain
        ph = (t * 0.9 + k / 7) % 1
        s += f'<rect x="{260 + (k * 89) % 560}" y="{400 + 1100 * ph:.0f}" width="44" height="24" fill="#5fbf6a" stroke="#111" stroke-width="3" transform="rotate({30 * math.sin(t * 4 + k):.0f} {282 + (k * 89) % 560} {412 + 1100 * ph:.0f})"/>'
    s += ('<rect x="228" y="380" width="624" height="70" fill="#111" opacity="0.75"/>'
          '<circle cx="270" cy="415" r="22" fill="#ffe14d" stroke="#111" stroke-width="3"/>'
          '<text x="306" y="426" font-family="Arial Black" font-size="28" fill="#ffffff">GuruTrades</text>'
          '<text x="820" y="426" text-anchor="end" font-family="Arial" font-weight="bold" font-size="24" fill="#bfc6d0">Sponsored</text>')
    caps = ["TURN $997", "INTO $1,000,000", "IN 30 DAYS!!"]
    for k in range(min(cap, 3)):
        s += (f'<text x="540" y="{660 + k * 76}" text-anchor="middle" font-family="Arial Black" font-size="{54 if k else 60}" fill="{("#ffffff", "#39ff88", "#ffe14d")[k]}" '
              f'stroke="#111" stroke-width="8" paint-order="stroke">{caps[k]}</text>')
    blink = 1.0 if int(t * 6) % 2 == 0 else 0.6
    s += (f'<rect x="268" y="1420" width="544" height="120" rx="24" fill="#e0304a" stroke="#111" stroke-width="6" opacity="{blink}"/>'
          f'<text x="540" y="1500" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff">ONLY {spots} SPOT{"S" if spots != 1 else ""} LEFT!</text>')
    return s + '</g>'

def pawn_shop(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#7d776a"/>'
    for y in range(470, 1340, 60):                                                               # wood panelling (cheap)
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#726c60" stroke-width="4"/>'
    for k in range(6):
        s += f'<ellipse cx="{(k * 197) % 1200}" cy="{1180 + (k * 37) % 120}" rx="{40 + k % 3 * 14}" ry="{14 + k % 2 * 8}" fill="#6e685c" opacity="0.7"/>'
    # barred window to the street
    s += '<g stroke="#111" stroke-width="8"><rect x="30" y="560" width="330" height="330" fill="#9aa6b2"/></g>'
    s += '<rect x="34" y="760" width="322" height="126" fill="#6f747c"/><rect x="60" y="700" width="90" height="190" fill="#5e636b"/><rect x="200" y="660" width="120" height="230" fill="#555a62"/>'
    for x in range(70, 360, 50):
        s += f'<path d="M{x} 560 L{x} 890" stroke="#2b2b35" stroke-width="10"/>'
    s += ('<text x="195" y="940" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#111">CASH 4 GOLD</text>')
    # neon sign
    on = 0.4 if int(t * 7) % 6 == 0 else 1.0
    s += (f'<rect x="440" y="520" width="600" height="96" rx="16" fill="#1d1d24" stroke="#111" stroke-width="6"/>'
          f'<text x="740" y="586" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ff4fa0" opacity="{on}" stroke="#ff9fd0" stroke-width="2">WE BUY ANYTHING</text>'
          f'<ellipse cx="740" cy="570" rx="330" ry="80" fill="#ff4fa0" opacity="{0.10 * on:.2f}"/>')
    # pegboard wall of other people's dreams
    s += '<g stroke="#111" stroke-width="7"><rect x="420" y="650" width="640" height="470" fill="#b8a27c"/></g>'
    for i in range(8):
        for j in range(5):
            s += f'<circle cx="{450 + i * 82}" cy="{680 + j * 92}" r="4" fill="#8a7656"/>'
    s += ('<g transform="translate(500,880) rotate(-12)" stroke="#111" stroke-width="6"><ellipse cx="0" cy="80" rx="56" ry="70" fill="#c0653a"/>'
          '<circle cx="0" cy="70" r="18" fill="#2b2b35"/><rect x="-10" y="-160" width="20" height="170" fill="#6b4a33"/><rect x="-18" y="-190" width="36" height="40" fill="#3a2418"/></g>')   # guitar
    s += ('<g transform="translate(650,800)" stroke="#111" stroke-width="5"><rect x="-60" y="-40" width="120" height="80" rx="8" fill="#3a3a44"/>'
          '<rect x="-46" y="-28" width="92" height="56" rx="6" fill="#7d8894"/></g>'
          '<g transform="translate(650,800)"><text x="0" y="80" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111">$9 (works?)</text></g>')
    s += ('<g transform="translate(800,790)" stroke="#111" stroke-width="5"><path d="M-30 50 L30 50 L20 30 L-20 30 Z" fill="#f2c230"/><rect x="-6" y="-10" width="12" height="40" fill="#f2c230"/>'
          '<path d="M-40 -60 L40 -60 C40 0 -40 0 -40 -60 Z" fill="#f2c230"/></g>'
          '<text x="800" y="880" text-anchor="middle" font-family="Arial Black" font-size="15" fill="#111">"#1 TRADER"</text>'
          '<text x="800" y="900" text-anchor="middle" font-family="Arial Black" font-size="15" fill="#c0392b">(pawned)</text>')
    s += ('<g stroke="#111" stroke-width="6"><path d="M940 700 L960 1000 M980 700 L990 1000 M1020 700 L1010 1000" stroke-width="7"/>'
          '<rect x="920" y="980" width="110" height="40" rx="10" fill="#c0392b"/></g>'
          '<text x="975" y="1050" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111">GOLF (sad)</text>')
    s += ('<g transform="translate(700,1010) rotate(4)" stroke="#111" stroke-width="5"><rect x="-120" y="-50" width="240" height="100" fill="#f4f1ea"/>'
          '<text x="0" y="-12" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#c0392b" stroke="none">NO REFUNDS.</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">NO FEELINGS.</text></g>')
    s += poster_free(200, 1060, "#ffe14d", ["WEDDING RINGS", "50% OFF (why)"], -4)
    s += wall_clock(420, 1180, t, hour=11) + fluorescent(300, 420, t) + fluorescent(820, 430, t, flick=True)
    s += crack_free(400, 620) + crack_free(1060, 1150)
    s += string_lights([(-40, 470), (540, 488), (1120, 470)], t, cols=("#ffe14d", "#e8f6ff", "#ff4fa0"))
    s += '<path d="M-100 1340 L1200 1340 L1200 2100 L-100 2100 Z" fill="#6a5f50" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1340, 2100, 90)):
        for j, x in enumerate(range(-100, 1200, 90)):
            if (i + j) % 2:
                s += f'<rect x="{x}" y="{y}" width="90" height="90" fill="#5f5546"/>'
    s += f'<g transform="translate(130,1330)">' + '<rect x="-60" y="-120" width="120" height="120" rx="10" fill="#3a3f48" stroke="#111" stroke-width="6"/><circle cx="0" cy="-60" r="30" fill="#8a919b" stroke="#111" stroke-width="5"/><text x="0" y="-10" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#f2c230">SAFE</text></g>'
    return s

def pawn_item(kind, x, y, price, t=0.0):
    s = f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="5">'
    if kind == "tv":
        s += '<rect x="-80" y="-130" width="160" height="120" rx="14" fill="#3a3a44"/><rect x="-64" y="-116" width="128" height="92" rx="10" fill="#7d8894"/><rect x="-50" y="-10" width="100" height="10" fill="#2b2b35"/>'
    elif kind == "chair":
        s += '<path d="M-50 -170 L50 -170 L46 -70 L-46 -70 Z" fill="#c0392b"/><rect x="-60" y="-74" width="120" height="22" rx="8" fill="#c0392b"/><path d="M0 -52 L0 -10 M-40 -6 L40 -6" stroke-width="8"/>'
    elif kind == "micro":
        s += '<rect x="-90" y="-100" width="180" height="100" rx="8" fill="#e8e8e8"/><rect x="-74" y="-86" width="110" height="72" fill="#2b2b35"/><circle cx="62" cy="-70" r="8" fill="#8a919b"/><circle cx="62" cy="-40" r="8" fill="#8a919b"/>'
    elif kind == "guitar":
        s += '<g transform="rotate(-70)"><ellipse cx="0" cy="40" rx="44" ry="56" fill="#e0a64a"/><circle cx="0" cy="34" r="14" fill="#2b2b35"/><rect x="-8" y="-130" width="16" height="140" fill="#6b4a33"/></g>'
    elif kind == "ring":
        s += '<rect x="-60" y="-70" width="120" height="70" rx="10" fill="#7a1530"/><circle cx="0" cy="-50" r="26" fill="none" stroke="#f2c230" stroke-width="9"/><path d="M-10 -84 L0 -100 L10 -84 Z" fill="#bfe3ff"/>'
    s += (f'<g transform="translate(70,-120) rotate(12)"><path d="M-10 0 L50 -20 L50 20 Z" fill="#f4f1ea" stroke-width="3"/><rect x="0" y="-20" width="96" height="40" fill="#f4f1ea" stroke-width="3"/>'
          f'<text x="48" y="10" text-anchor="middle" font-family="Arial Black" font-size="22" fill="{"#2fae6a" if price.startswith("+") else "#c0392b"}" stroke="none">{price}</text></g>')
    return s + '</g>'

def pawnbroker(x, y, sc, t, mood="smug"):
    s = npc_stand(x, y, sc, coat="#5a5040", mood=mood, hair="#888888")
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<circle cx="-22" cy="-326" r="16" fill="#bfe3ff" opacity="0.6"/><path d="M-6 -326 L60 -300" stroke-width="3"/>'
          '<path d="M-40 -286 C-30 -240 30 -240 40 -286" fill="#888888"/>'
          '<path d="M-60 -200 L60 -200" stroke="#f2c230" stroke-width="6"/></g>')
    return s

def pawn_fg(t):
    s = ('<g stroke="#111" stroke-width="7"><path d="M500 1600 L1120 1600 L1120 1640 L500 1640 Z" fill="#c9b591"/>'
         '<path d="M510 1640 L1110 1640 L1110 2000 L510 2000 Z" fill="#cfe8ff" opacity="0.92"/></g>')
    for k in range(6):                                                                             # watches + rings in the case
        x = 560 + k * 92
        s += f'<circle cx="{x}" cy="1740" r="26" fill="#f2c230" stroke="#111" stroke-width="5"/><circle cx="{x}" cy="1740" r="16" fill="#f4f1ea" stroke="#111" stroke-width="3"/>'
        s += f'<circle cx="{x + 30}" cy="1830" r="14" fill="none" stroke="#f2c230" stroke-width="7"/>'
    s += '<path d="M520 1660 L620 1960 M700 1660 L780 1900" stroke="#ffffff" stroke-width="10" opacity="0.4"/>'
    s += ('<g transform="translate(820,1910) rotate(-3)" stroke="#111" stroke-width="4"><rect x="-150" y="-30" width="300" height="56" fill="#ffe14d"/>'
          '<text x="0" y="8" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">TODAY\'S RATE: LOW</text></g>')
    s += ('<g transform="translate(1000,1580)" stroke="#111" stroke-width="5"><rect x="-50" y="-60" width="100" height="60" fill="#2b2b35"/><rect x="-40" y="-52" width="80" height="22" fill="#39ff88"/>'
          '<text x="0" y="-34" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="16" fill="#111" stroke="none">$$$</text></g>')
    s += cardboard_box(250, 1930, 0.8, items=False) + trash_bag(60, 1960, 0.9) + bill_paper(420, 1960, -8, "PAWN TICKET")
    return s

def laptop_close(t, inner, bg="#1d2440"):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1b1b28"/>'
    s += f'<ellipse cx="540" cy="1000" rx="560" ry="520" fill="#8fb3ff" opacity="0.08"/>'
    s += ('<g stroke="#111" stroke-width="10"><rect x="110" y="560" width="860" height="660" rx="30" fill="#3a3f48"/>'
          f'<rect x="150" y="600" width="780" height="580" rx="10" fill="{bg}"/>'
          '<path d="M30 1230 L1050 1230 L1000 1380 L80 1380 Z" fill="#5a606a"/></g>')
    for i in range(4):
        for j in range(12):
            s += f'<rect x="{150 + j * 66 + i * 8}" y="{1250 + i * 30}" width="54" height="20" rx="4" fill="#3a3f48" stroke="#111" stroke-width="3"/>'
    s += inner
    s += sticky(120, 520, -12) + sticky(900, 520, 10, "#ff8fb1")
    s += ('<text x="133" y="546" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="13" fill="#111" transform="rotate(-12 133 533)">no bad</text>'
          '<text x="913" y="546" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="13" fill="#111" transform="rotate(10 913 533)">pay rent</text>')
    s += ('<g transform="translate(900,1560)" stroke="#111" stroke-width="5"><path d="M-40 -80 L40 -80 L34 0 L-34 0 Z" fill="#f4f1ea"/>'
          '<path d="M-38 -60 L38 -60" stroke="#c0392b" stroke-width="7"/></g>' + bill_paper(200, 1560, -10, "OVERDUE") + bill_paper(380, 1620, 8, "FINAL NOTICE"))
    return s

def download_screen(p, frozen=False, t=0.0):
    s = ('<text x="540" y="700" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ffffff">GURU ACADEMY</text>'
         '<text x="540" y="760" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#9aa3c7">downloading your $1,000,000 system...</text>'
         '<rect x="220" y="860" width="640" height="70" rx="35" fill="#0b0f22" stroke="#111" stroke-width="6"/>'
         f'<rect x="232" y="872" width="{max(10, 616 * p):.0f}" height="46" rx="23" fill="#39ff88"/>'
         f'<text x="540" y="1020" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#ffffff">{int(p * 100)}%</text>'
         '<text x="540" y="1110" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="26" fill="#9aa3c7">COURSE_FINAL_v2.pdf  (12 KB)</text>')
    if frozen:
        a = t * 8
        s += f'<circle cx="540" cy="1150" r="0" fill="none"/><path d="M{540 + 30 * math.cos(a):.0f} {1150 + 30 * math.sin(a):.0f} A30 30 0 1 1 {540 + 30 * math.cos(a + 4):.0f} {1150 + 30 * math.sin(a + 4):.0f}" fill="none" stroke="#9aa3c7" stroke-width="8"/>'
    return s

def pdf_page(n, t=0.0):
    s = ('<g stroke="#111" stroke-width="8"><rect x="170" y="500" width="740" height="1060" fill="#f4f1ea"/></g>'
         '<rect x="170" y="500" width="740" height="70" fill="#c9ced6" stroke="#111" stroke-width="6"/>'
         '<text x="200" y="548" font-family="Courier New, monospace" font-weight="bold" font-size="28" fill="#111">COURSE_FINAL_v2.pdf</text>'
         '<text x="540" y="660" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="46" fill="#111">THE $1,000,000</text>'
         '<text x="540" y="716" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="46" fill="#111">SYSTEM™</text>'
         '<path d="M240 750 L840 750" stroke="#111" stroke-width="4"/>')
    lines = [("STEP 1: buy low.", "#111"), ("STEP 2: sell high.", "#111"), ("STEP 3: ???", "#111"), ("STEP 4: profit.", "#2fae6a")]
    for k in range(min(n, 4)):
        s += f'<text x="250" y="{850 + k * 90}" font-family="Georgia" font-size="52" fill="{lines[k][1]}">{lines[k][0]}</text>'
    if n >= 5:
        s += ('<text x="540" y="1290" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="44" fill="#111">THE END.</text>'
              '<text x="540" y="1360" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="34" fill="#c0392b">no refunds :)</text>')
    s += '<text x="540" y="1530" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#9aa3c7">page 1 of 1</text>'
    return s

def strip_mall(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#b8bcc4"/>'
    for k in range(4):
        s += f'<ellipse cx="{(k * 330 + t * 20) % 1300 - 100:.0f}" cy="{540 + (k % 2) * 40}" rx="140" ry="36" fill="#c9ccd2"/>'
    s += '<path d="M-100 1330 L1200 1330" stroke="#111" stroke-width="6"/>'
    s += '<g stroke="#111" stroke-width="7"><rect x="-60" y="640" width="1200" height="690" fill="#a89e8a"/><rect x="-60" y="600" width="1200" height="60" fill="#8a7e6a"/></g>'
    for x in range(-60, 1140, 90):
        s += f'<path d="M{x} 660 L{x} 1330" stroke="#9a907c" stroke-width="3"/>'
    # store 1: 'GURU ACADEMY HQ' paper banner taped over an old sign
    s += ('<g stroke="#111" stroke-width="7"><rect x="0" y="760" width="380" height="570" fill="#3a3f48"/><rect x="30" y="900" width="150" height="430" fill="#1d2440"/>'
          '<rect x="210" y="900" width="140" height="240" fill="#2b3156"/></g>'
          '<g transform="translate(190,700) rotate(-2)" stroke="#111" stroke-width="5"><rect x="-190" y="-50" width="380" height="100" fill="#f4f1ea"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="40" fill="#c0392b" stroke="none">GURU ACADEMY</text>'
          '<text x="0" y="36" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#111" stroke="none">HQ (global)</text>'
          '<rect x="-200" y="-58" width="40" height="18" fill="#d8c49c" opacity="0.9"/><rect x="160" y="-58" width="40" height="18" fill="#d8c49c" opacity="0.9"/></g>'
          '<text x="280" y="1020" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#f2c230">OPEN 24/7</text>'
          '<text x="280" y="1046" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#bfc6d0">(by appointment)</text>')
    # store 2: coin laundry
    s += ('<g stroke="#111" stroke-width="7"><rect x="400" y="760" width="330" height="570" fill="#cfe0e8"/></g>'
          '<text x="565" y="740" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#111">COIN LAUNDRY</text>')
    for k in range(3):
        s += f'<g stroke="#111" stroke-width="5"><rect x="{420 + k * 102}" y="1160" width="90" height="160" fill="#f4f1ea"/><circle cx="{465 + k * 102}" cy="1230" r="32" fill="#8fb3d9"/></g>'
    # store 3: for lease
    s += ('<g stroke="#111" stroke-width="7"><rect x="750" y="760" width="380" height="570" fill="#5e636b"/></g>'
          '<g transform="translate(930,900) rotate(4)" stroke="#111" stroke-width="5"><rect x="-130" y="-50" width="260" height="100" fill="#e0304a"/>'
          '<text x="0" y="14" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ffffff" stroke="none">FOR LEASE</text></g>')
    s += crack_free(420, 640) + crack_free(1000, 1100) + crack_free(80, 1150)
    s += string_lights([(-40, 640), (540, 660), (1120, 640)], t, cols=("#ffe14d", "#e8f6ff"))
    s += '<path d="M-100 1330 L1200 1330 L1200 2100 L-100 2100 Z" fill="#4a4c52" stroke="#111" stroke-width="6"/>'
    for x in range(-200, 1300, 260):
        s += f'<path d="M{x} 1360 L{x - 120} 2100" stroke="#e8e8e8" stroke-width="10" opacity="0.7"/>'
    s += '<ellipse cx="300" cy="1640" rx="120" ry="26" fill="#3a3c42"/><ellipse cx="300" cy="1640" rx="90" ry="16" fill="#6f8aa6" opacity="0.5"/>'
    return s

def mansion_cutout(x, y, sc=1.0, t=0.0):
    w = 3 * math.sin(t * 3)
    return (f'<g transform="translate({x},{y}) scale({sc}) rotate({w:.1f})" stroke="#111" stroke-width="6">'
            '<path d="M-60 0 L-120 200 M60 0 L120 200" stroke="#8a6a3a" stroke-width="12"/>'
            '<path d="M-260 0 L-260 -260 L0 -400 L260 -260 L260 0 Z" fill="#f4f1ea"/>'
            '<rect x="-220" y="-220" width="70" height="80" fill="#8fd3ff"/><rect x="150" y="-220" width="70" height="80" fill="#8fd3ff"/>'
            '<rect x="-220" y="-110" width="70" height="80" fill="#8fd3ff"/><rect x="150" y="-110" width="70" height="80" fill="#8fd3ff"/>'
            '<rect x="-40" y="-130" width="80" height="130" fill="#6b4a33"/><path d="M-120 -260 L0 -330 L120 -260" fill="none"/>'
            '<path d="M240 -40 L280 -20 L262 10" fill="#c9a26a"/></g>')

def ring_light(x, y, t):
    return (f'<g stroke="#111" stroke-width="6"><path d="M{x} {y} L{x - 50} {y + 220} M{x} {y} L{x + 50} {y + 220} M{x} {y} L{x} {y + 220}" stroke-width="6"/>'
            f'<circle cx="{x}" cy="{y - 90}" r="80" fill="none" stroke-width="22"/><circle cx="{x}" cy="{y - 90}" r="80" fill="none" stroke="#fffbe0" stroke-width="12"/>'
            f'<path d="M{x} {y - 10} L{x} {y}" stroke-width="8"/></g><circle cx="{x}" cy="{y - 90}" r="140" fill="#fffbe0" opacity="0.12"/>')

def rental_tag(x, y):
    return (f'<g transform="translate({x},{y}) rotate(-8)" stroke="#111" stroke-width="5"><path d="M0 -60 L0 -10" stroke-width="4"/>'
            '<rect x="-110" y="-10" width="220" height="80" rx="10" fill="#ffe14d"/>'
            '<text x="0" y="24" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#111" stroke="none">RENTAL</text>'
            '<text x="0" y="54" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#c0392b" stroke="none">$40 / HOUR</text></g>')

def camera_guy(x, y, sc, t):
    s = npc_stand(x, y, sc, coat="#6a7a8a", mood="meh", hair="#6b4a33")
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<rect x="10" y="-360" width="120" height="80" rx="10" fill="#2b2b35"/><circle cx="130" cy="-320" r="30" fill="#3a3f48"/>'
          f'<circle cx="40" cy="-344" r="8" fill="{"#ff3b5c" if int(t * 4) % 2 == 0 else "#5a2030"}"/></g>')
    return s

def lot_fg(t):
    s = ('<g transform="translate(980,1960)" stroke="#111" stroke-width="6"><path d="M-60 0 L0 -180 L60 0 Z" fill="#ff7a1a"/>'
         '<path d="M-36 -70 L36 -70 M-20 -120 L20 -120" stroke="#f4f1ea" stroke-width="14"/><rect x="-80" y="-10" width="160" height="20" fill="#ff7a1a"/></g>')
    s += ('<g transform="translate(560,1990)" stroke="#111" stroke-width="6"><rect x="-150" y="-50" width="300" height="50" rx="8" fill="#bfc6d0"/>'
          '<path d="M-120 -26 L120 -26" stroke="#e0c060" stroke-width="10"/></g>')
    s += ('<g transform="translate(1040,1740) rotate(6)" stroke="#111" stroke-width="6"><path d="M-80 -120 L80 -120 L60 0 L-60 0 Z" fill="none"/>'
          + "".join(f'<path d="M{-70 + k * 28} -120 L{-52 + k * 22} 0" stroke-width="3"/>' for k in range(6))
          + '<circle cx="-40" cy="20" r="14" fill="#2b2b35"/><circle cx="40" cy="20" r="14" fill="#2b2b35"/><path d="M80 -120 L120 -160" stroke-width="8"/></g>')
    s += trash_bag(380, 1980, 0.8) + bill_paper(160, 1960, -12, "$997 RECEIPT") + bill_paper(760, 1950, 9, "PARKING FINE")
    return s

def library_card(x, y, rot=-6):
    return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="6"><rect x="-200" y="-120" width="400" height="240" rx="20" fill="#bfe3ff"/>'
            '<text x="0" y="-50" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#111" stroke="none">PUBLIC LIBRARY</text>'
            '<text x="0" y="10" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#2f6bff" stroke="none">MEMBER: BRERJAK</text>'
            '<text x="0" y="70" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#2fae6a" stroke="none">COST: $0</text></g>')

# ---------------- ep09 First Green Day: public library, librarian, $1 bills, party props ----------------
def bookshelf(x, y, w, h, seed=1, t=0.0):
    import random
    r = random.Random(seed)
    s = f'<g stroke="#111" stroke-width="6"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#6b5a46"/>'
    rows = max(1, int(h // 130))
    rh = h / rows
    cols = ("#8a6f6f", "#6f7f8a", "#7f8a6f", "#9a8a6a", "#6e6a80", "#8a7a5a", "#5f6f6a")
    for i in range(rows):
        yy = y + i * rh
        s += f'<rect x="{x + 10}" y="{yy + 10:.0f}" width="{w - 20}" height="{rh - 20:.0f}" fill="#4a3e31" stroke-width="4"/>'
        xx = x + 14
        while xx < x + w - 34:
            bw = r.choice((18, 22, 26, 30))
            bh = rh - 26 - r.choice((0, 6, 12, 18))
            if r.random() < 0.08:          # a leaning book
                s += f'<rect x="{xx:.0f}" y="{yy + rh - 12 - bh:.0f}" width="{bw}" height="{bh:.0f}" fill="{r.choice(cols)}" stroke-width="3" transform="rotate(14 {xx:.0f} {yy + rh - 12:.0f})"/>'
                xx += bw + 22
                continue
            s += f'<rect x="{xx:.0f}" y="{yy + rh - 12 - bh:.0f}" width="{bw}" height="{bh:.0f}" fill="{r.choice(cols)}" stroke-width="3"/>'
            if r.random() < 0.4:
                s += f'<path d="M{xx + 4:.0f} {yy + rh - 40:.0f} L{xx + bw - 4:.0f} {yy + rh - 40:.0f}" stroke="#d8c49c" stroke-width="3"/>'
            xx += bw + 2
    return s + '</g>'

def library(t, sign_shh=True):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#7d7a68"/>'
    for k in range(8):                                                                           # water stains
        s += f'<ellipse cx="{(k * 191) % 1200 - 40}" cy="{520 + (k * 83) % 180}" rx="{36 + k % 3 * 16}" ry="{16 + k % 2 * 8}" fill="#6f6c5c" opacity="0.6"/>'
    s += bookshelf(-60, 560, 330, 720, 3, t) + bookshelf(810, 560, 330, 720, 4, t)
    # tall window in the middle with the city outside
    s += ('<g stroke="#111" stroke-width="8"><rect x="350" y="520" width="380" height="380" fill="#9fb7c9"/>'
          '<path d="M540 520 L540 900 M350 710 L730 710" stroke-width="6"/></g>')
    for k in range(6):
        s += f'<rect x="{370 + k * 60}" y="{760 - (k * 37) % 90}" width="44" height="{140 + (k * 37) % 90}" fill="#7f8ea0" stroke="#111" stroke-width="3"/>'
    s += poster_free(540, 980, "#f4f1ea", ["QUIET PLEASE", "(we mean it)"], -2)
    s += ('<g transform="translate(940,500) rotate(4)" stroke="#111" stroke-width="4"><rect x="-90" y="-36" width="180" height="72" fill="#ffe14d"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">PRINTING</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#c0392b" stroke="none">$0.10/page</text></g>'
          '<g transform="translate(150,500) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-96" y="-36" width="192" height="72" fill="#bfe3ff"/>'
          '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">FREE WIFI</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="18" fill="#2f6bff" stroke="none">pw: readabook</text></g>')
    s += fluorescent(260, 430, t, flick=True) + fluorescent(820, 430, t)
    s += crack_free(330, 1180) + crack_free(760, 470)
    # back row of public PCs with grey NPCs
    s += '<g stroke="#111" stroke-width="6"><rect x="-100" y="1240" width="1300" height="40" fill="#8c7a5e"/></g>'
    for k, x in enumerate((90, 330, 750, 990)):
        s += (f'<g stroke="#111" stroke-width="5"><rect x="{x - 70}" y="1110" width="140" height="100" rx="6" fill="#c9c4b4"/>'
              f'<rect x="{x - 58}" y="1120" width="116" height="78" fill="#2b3550"/><rect x="{x - 14}" y="1210" width="28" height="30" fill="#c9c4b4"/></g>')
        if k != 1:
            s += npc_back(x, 1330, 0.75, ("#2b2b35", "#d9b36a", "#4a3a2e", "#8a8a8a")[k], t, k)
    # carpet
    s += '<path d="M-100 1280 L1200 1280 L1200 2100 L-100 2100 Z" fill="#6d6a5a" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1300, 2100, 70)):
        for j, x in enumerate(range(-100, 1200, 70)):
            if (i + j) % 3 == 0:
                s += f'<circle cx="{x + 35}" cy="{y + 35}" r="9" fill="#5f5c4e"/>'
    return s

def librarian(x, y, sc=1.0, t=0.0, angry=True):
    s = npc_stand(x, y, sc, coat="#8a6f8a", mood="meh", hair="#9a9a9a", arm_up=angry)
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<circle cx="0" cy="-392" r="30" fill="#9a9a9a"/>'                                               # bun
          '<circle cx="-14" cy="-326" r="16" fill="none" stroke-width="5"/><circle cx="18" cy="-326" r="16" fill="none" stroke-width="5"/>'
          '<path d="M2 -326 L4 -326" stroke-width="4"/>'
          '<path d="M-8 -298 C-4 -306 4 -306 8 -298" fill="#7a1530"/>'
          '<path d="M-60 -120 L60 -120" stroke="#f4f1ea" stroke-width="8"/></g>')
    return s

def library_fg(t):
    s = ('<g stroke="#111" stroke-width="6"><rect x="-40" y="1700" width="360" height="150" rx="8" fill="#8c6a4a"/>'
         '<rect x="-40" y="1680" width="360" height="30" fill="#a07a56"/>'
         '<circle cx="20" cy="1870" r="26" fill="#2b2b35"/><circle cx="260" cy="1870" r="26" fill="#2b2b35"/></g>')
    import random
    r = random.Random(11)
    xx = -20
    while xx < 300:
        bw = r.choice((22, 28, 34)); bh = r.choice((90, 110, 130))
        s += f'<rect x="{xx}" y="{1680 - bh}" width="{bw}" height="{bh}" fill="{r.choice(("#8a6f6f", "#6f7f8a", "#9a8a6a", "#6e6a80"))}" stroke="#111" stroke-width="4"/>'
        xx += bw + 3
    s += '<text x="140" y="1790" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#f4f1ea">RETURNS</text>'
    # stacked books + a sleeping NPC's arm, front right
    for k in range(5):
        s += f'<rect x="{830 + (k % 2) * 14}" y="{1870 - k * 36}" width="230" height="34" fill="{("#6f7f8a", "#8a6f6f", "#7f8a6f", "#9a8a6a", "#6e6a80")[k]}" stroke="#111" stroke-width="5"/>'
    s += ('<g transform="translate(950,1680) rotate(-8)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">HOW TO TRADE</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="14" fill="#c0392b" stroke="none">(due 1998)</text></g>')
    return s

def dollar_bill(x, y, rot=0, sc=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc})" stroke="#111" stroke-width="4">'
            '<rect x="-60" y="-28" width="120" height="56" rx="4" fill="#9fd88a"/><rect x="-50" y="-19" width="100" height="38" fill="none" stroke="#3f7a3a" stroke-width="3"/>'
            '<circle cx="0" cy="0" r="14" fill="#cfeec2" stroke="#3f7a3a" stroke-width="3"/>'
            '<text x="-38" y="-4" font-family="Arial Black" font-size="14" fill="#3f7a3a" stroke="none">1</text>'
            '<text x="30" y="16" font-family="Arial Black" font-size="14" fill="#3f7a3a" stroke="none">1</text></g>')

def party_hat(col="#ff4fa0"):
    return (f'<g transform="translate(30,-470) rotate(14)" stroke="#111" stroke-width="5"><path d="M-40 0 L0 -110 L40 0 Z" fill="{col}"/>'
            '<path d="M-26 -36 L26 -36 M-14 -72 L14 -72" stroke="#ffe14d" stroke-width="8"/><circle cx="0" cy="-114" r="12" fill="#ffe14d"/></g>')

def soda_spray(x, y, t):
    s = (f'<g transform="translate({x},{y}) rotate(-30)" stroke="#111" stroke-width="5"><rect x="-22" y="-50" width="44" height="80" rx="8" fill="#c0392b"/>'
         '<rect x="-22" y="-30" width="44" height="18" fill="#f4f1ea"/></g>')
    for k in range(10):
        ph = (t * 2.2 + k / 10) % 1
        s += f'<circle cx="{x + 40 + 260 * ph:.0f}" cy="{y - 80 - 300 * ph + 380 * ph * ph:.0f}" r="{10 + 6 * (k % 3)}" fill="#f4f1ea" stroke="#111" stroke-width="3" opacity="{1 - 0.6 * ph:.2f}"/>'
    return s

def calc_screen(lines, t=0.0):
    """a calculator close-up listing compounding money, last line big"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1b1b28"/>'
    s += ('<g stroke="#111" stroke-width="10"><rect x="170" y="520" width="740" height="1300" rx="50" fill="#3a3f48"/>'
          '<rect x="220" y="580" width="640" height="640" rx="14" fill="#a9c49a"/></g>')
    for k, ln in enumerate(lines[-7:]):
        last = k == len(lines[-7:]) - 1
        s += (f'<text x="830" y="{660 + k * 80}" text-anchor="end" font-family="Courier New, monospace" font-weight="bold" '
              f'font-size="{62 if last else 46}" fill="#1d2a17">{ln}</text>')
    for i in range(3):
        for j in range(4):
            s += f'<rect x="{230 + j * 160}" y="{1270 + i * 170}" width="140" height="140" rx="18" fill="{"#f2a33a" if j == 3 else "#5a606a"}" stroke="#111" stroke-width="6"/>'
            s += f'<text x="{300 + j * 160}" y="{1360 + i * 170}" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#f4f1ea">{"789x456-123=" [i * 4 + j]}</text>'
    return s

# ---------------- ep10 Studying Charts: library at night (outside), conspiracy wall, vending hallway ----------------
def streetlamp(x, y, t, sc=1.0):
    f = 0.8 + 0.2 * math.sin(t * 17) * (1 if int(t * 5) % 4 else 0)
    return (f'<ellipse cx="{x + 60 * sc}" cy="{y - 260 * sc + 380 * sc}" rx="{230 * sc}" ry="{360 * sc}" fill="#ffd76a" opacity="{0.10 * f:.2f}"/>'
            f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="7"><path d="M0 0 L0 -560 C0 -620 60 -620 90 -600" fill="none" stroke-width="16"/>'
            '<path d="M60 -600 L130 -600 L120 -570 L70 -570 Z" fill="#3a3f48"/>'
            f'<ellipse cx="95" cy="-566" rx="26" ry="10" fill="#fff3b0" opacity="{f:.2f}"/><rect x="-24" y="-10" width="48" height="16" fill="#3a3f48"/></g>')

def raccoon(x, y, sc, t):
    bob = 4 * math.sin(t * 10)
    return (f'<g transform="translate({x},{y + bob:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
            '<path d="M60 -20 C120 -30 140 -70 120 -100" fill="none" stroke="#6b6b70" stroke-width="22"/>'
            '<path d="M60 -20 C120 -30 140 -70 120 -100" fill="none" stroke="#2b2b35" stroke-width="22" stroke-dasharray="14 14"/>'
            '<ellipse cx="0" cy="-40" rx="70" ry="50" fill="#7a7a80"/><circle cx="-60" cy="-90" r="40" fill="#8a8a90"/>'
            '<path d="M-92 -116 L-84 -146 L-70 -122 Z M-48 -124 L-36 -150 L-30 -118 Z" fill="#7a7a80"/>'
            '<path d="M-96 -96 C-80 -110 -40 -110 -26 -96 L-40 -80 L-82 -80 Z" fill="#2b2b35"/>'
            '<circle cx="-74" cy="-94" r="6" fill="#fff" stroke="none"/><circle cx="-46" cy="-94" r="6" fill="#fff" stroke="none"/>'
            '<circle cx="-98" cy="-76" r="7" fill="#111"/></g>')

def library_outside(t, closed=True):
    """the public library at 3 AM, from the sidewalk: brick facade, CLOSED door, BOOK RETURN slot"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#141a30"/>'
    for k in range(14):                                                                   # stars
        s += f'<circle cx="{(k * 173) % 1100}" cy="{480 + (k * 61) % 120}" r="{2 + k % 2}" fill="#dfe6ff" opacity="{0.5 + 0.4 * math.sin(t * 3 + k):.2f}"/>'
    s += '<circle cx="930" cy="540" r="40" fill="#f4f1ea" stroke="#111" stroke-width="5"/><circle cx="946" cy="530" r="34" fill="#141a30"/>'
    # brick facade
    s += '<rect x="-100" y="620" width="1300" height="900" fill="#6a4a40" stroke="#111" stroke-width="8"/>'
    for i, yy in enumerate(range(640, 1500, 44)):
        for xx in range(-100 + (i % 2) * 50, 1200, 100):
            s += f'<rect x="{xx}" y="{yy}" width="96" height="40" fill="#74524a" stroke="#4e352f" stroke-width="3"/>'
    s += ('<g stroke="#111" stroke-width="8"><rect x="140" y="640" width="800" height="110" fill="#4a3e31"/></g>'
          '<text x="540" y="718" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="66" fill="#d8c49c">PUBLIC LIBRARY</text>')
    # columns
    for x in (150, 870):
        s += f'<g stroke="#111" stroke-width="6"><rect x="{x}" y="760" width="60" height="660" fill="#b9b1a0"/><rect x="{x - 14}" y="760" width="88" height="26" fill="#cfc7b4"/></g>'
        for k in range(3):
            s += f'<path d="M{x + 15 + k * 15} 790 L{x + 15 + k * 15} 1410" stroke="#9a927f" stroke-width="3"/>'
    # dark windows
    for x in (270, 690):
        s += (f'<g stroke="#111" stroke-width="7"><rect x="{x}" y="800" width="120" height="200" fill="#1b2238"/>'
              f'<path d="M{x + 60} 800 L{x + 60} 1000 M{x} 900 L{x + 120} 900" stroke-width="5"/></g>')
    # door with CLOSED sign
    s += ('<g stroke="#111" stroke-width="8"><rect x="420" y="820" width="240" height="600" fill="#3b2a22"/>'
          '<path d="M540 820 L540 1420" stroke-width="5"/><circle cx="520" cy="1130" r="10" fill="#d8c49c"/><circle cx="560" cy="1130" r="10" fill="#d8c49c"/></g>'
          '<g transform="translate(540,930) rotate(-3)" stroke="#111" stroke-width="5"><rect x="-90" y="-36" width="180" height="72" fill="#c0392b"/>'
          '<text x="0" y="14" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#fff" stroke="none">CLOSED</text></g>'
          '<g transform="translate(540,1030)" stroke="#111" stroke-width="4"><rect x="-80" y="-30" width="160" height="60" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111" stroke="none">HOURS</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111" stroke="none">9 AM - 5 PM</text></g>')
    # BOOK RETURN slot box on the right wall
    s += ('<g stroke="#111" stroke-width="7"><rect x="720" y="1150" width="170" height="270" rx="10" fill="#2f5a8a"/>'
          '<rect x="745" y="1190" width="120" height="34" rx="6" fill="#0b0f22"/></g>'
          '<text x="805" y="1270" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#f4f1ea">BOOK</text>'
          '<text x="805" y="1300" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#f4f1ea">RETURN</text>')
    s += poster_free(250, 1110, "#ffe14d", ["CHESS CLUB", "tue 6pm (bring snacks)"], -4)
    s += ('<g transform="translate(230,1290) rotate(5)" stroke="#111" stroke-width="4"><rect x="-90" y="-40" width="180" height="80" fill="#bfe3ff"/>'
          '<text x="0" y="-8" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111" stroke="none">LOST CAT</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="16" fill="#111" stroke="none">answers to "Kevin"</text></g>')
    s += crack_free(120, 800) + crack_free(990, 860, 7) + crack_free(640, 1200, 9)
    s += ('<text x="1000" y="1380" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#39ff88" transform="rotate(-8 1000 1380)">HODL</text>')
    # sidewalk
    s += '<path d="M-100 1420 L1200 1420 L1200 2100 L-100 2100 Z" fill="#5a5c62" stroke="#111" stroke-width="8"/>'
    for x in range(-100, 1200, 180):
        s += f'<path d="M{x} 1420 L{x - 120} 2100" stroke="#4a4c52" stroke-width="5"/>'
    s += '<path d="M-100 1700 L1200 1700" stroke="#4a4c52" stroke-width="5"/>'
    s += streetlamp(40, 1520, t, 1.0)
    return s

def outside_fg(t):
    s = ('<g stroke="#111" stroke-width="7"><rect x="760" y="1640" width="330" height="230" fill="#2f5f3a"/>'
         '<path d="M760 1640 L1090 1640 L1060 1590 L790 1590 Z" fill="#3a7046"/></g>'
         '<text x="925" y="1780" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#bfe3c0">DUMPSTER</text>')
    s += raccoon(860, 1600, 0.9, t)
    s += trash_bag(1040, 1890, 0.9) + trash_bag(120, 1880, 0.8)
    for k, (x, y, r) in enumerate([(300, 1850, -14), (420, 1900, 10), (640, 1880, -6)]):
        s += bill_paper(x, y, r, ["OVERDUE", "FINAL NOTICE", "LATE FEE"][k])
    s += ('<g transform="translate(560,1960)" stroke="#111" stroke-width="6"><rect x="-200" y="-40" width="400" height="30" fill="#8c6a4a"/>'
          '<path d="M-170 -10 L-170 60 M170 -10 L170 60" stroke-width="12"/></g>')
    return s

def chart_print(x, y, rot, kind, sc=1.0):
    """a printed chart pattern pinned to the wall"""
    paths = {"hs": "M-70 40 L-50 0 L-30 20 L0 -40 L30 20 L50 0 L70 40",
             "cup": "M-70 -30 C-60 40 -10 40 10 -30 L30 -10 L50 -30 L70 -50",
             "db": "M-70 -30 L-40 30 L-10 -10 L20 30 L50 -20 L70 -50",
             "flag": "M-70 40 L-30 -40 L-10 -30 L10 -40 L30 -30 L70 -60",
             "wedge": "M-70 -40 L-40 20 L-20 -20 L0 10 L20 -10 L40 0 L70 40"}
    cap = {"hs": "HEAD &amp; SHOULDERS", "cup": "CUP &amp; HANDLE", "db": "DOUBLE BOTTOM", "flag": "BULL FLAG", "wedge": "FALLING WEDGE"}[kind]
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="4"><rect x="-90" y="-70" width="180" height="150" fill="#f4f1ea"/>'
            f'<path d="{paths[kind]}" fill="none" stroke="#2f6bff" stroke-width="6"/>'
            f'<text x="0" y="66" text-anchor="middle" font-family="Arial Black" font-size="15" fill="#c0392b" stroke="none">{cap}</text>'
            '<circle cx="0" cy="-62" r="7" fill="#e0304a"/></g>')

WALL_PINS = [(200, 640, -6, "hs"), (540, 600, 4, "cup"), (880, 660, -3, "flag"), (330, 920, 7, "db"), (760, 940, -8, "wedge"),
             (160, 1200, 5, "S1"), (540, 1180, -5, "MOON?"), (900, 1220, 6, "S2"), (330, 1420, -7, "S3"), (760, 1440, 8, "S4")]
NOTE_TXT = {"S1": ("BUY LOW", "#ffe14d"), "S2": ("SELL HIGH?", "#ff8fb1"), "S3": ("RSI = ??", "#39ff88"), "S4": ("FIBONACCI", "#bfe3ff"),
            "MOON?": ("MOON?", "#ffe14d")}

def conspiracy_wall(n, t):
    """cork wall of the library study room; n pins appear one by one and red strings connect them"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#5e5a4c"/>'
    s += fluorescent(540, 440, t, flick=True)
    s += ('<g stroke="#111" stroke-width="10"><rect x="40" y="500" width="1000" height="1100" rx="10" fill="#a07a4c"/>'
          '<rect x="60" y="520" width="960" height="1060" fill="#c99d6c" stroke-width="4"/></g>')
    for k in range(70):
        s += f'<circle cx="{80 + (k * 97) % 930}" cy="{540 + (k * 59) % 1020}" r="3" fill="#a07a4c"/>'
    pins = WALL_PINS[:n]
    for a in range(len(pins)):                                                    # red strings
        for b in range(a + 1, len(pins)):
            if (a * 3 + b) % 3 == 0 or b == a + 1:
                (x0, y0, _, _), (x1, y1, _, _) = pins[a], pins[b]
                s += f'<path d="M{x0} {y0 - 62} L{x1} {y1 - 62}" stroke="#e0304a" stroke-width="4"/>'
    for (x, y, r, k) in pins:
        if k in NOTE_TXT:
            txt, c = NOTE_TXT[k]
            s += (f'<g transform="translate({x},{y}) rotate({r})" stroke="#111" stroke-width="4"><rect x="-80" y="-70" width="160" height="130" fill="{c}"/>'
                  f'<text x="0" y="6" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#111" stroke="none">{txt}</text>'
                  '<circle cx="0" cy="-62" r="7" fill="#e0304a"/></g>')
        else:
            s += chart_print(x, y, r, k)
    # tiny stickies everywhere
    for k in range(min(18, n * 2)):
        s += sticky(100 + (k * 151) % 880, 560 + (k * 233) % 980, (k * 37) % 30 - 15, ("#ffe14d", "#ff8fb1", "#39ff88", "#bfe3ff")[k % 4])
    s += '<path d="M-100 1600 L1200 1600 L1200 2100 L-100 2100 Z" fill="#6d6a5a" stroke="#111" stroke-width="6"/>'
    return s

def wall_fg(t):
    s = ('<g stroke="#111" stroke-width="7"><path d="M-60 1700 L1140 1700 L1140 1760 L-60 1760 Z" fill="#8c6a4a"/>'
         '<path d="M0 1760 L0 1960 M1080 1760 L1080 1960" stroke-width="16"/></g>')
    for k in range(5):
        s += f'<rect x="{40 + (k % 2) * 12}" y="{1660 - k * 32}" width="210" height="30" fill="{("#6f7f8a", "#8a6f6f", "#7f8a6f", "#9a8a6a", "#6e6a80")[k]}" stroke="#111" stroke-width="4"/>'
    for k in range(4):                                                            # crumpled paper balls
        s += f'<circle cx="{340 + k * 70}" cy="{1680 - (k % 2) * 8}" r="22" fill="#f4f1ea" stroke="#111" stroke-width="4"/><path d="M{326 + k * 70} {1676} l14 8 l10 -12" stroke="#999" stroke-width="3" fill="none"/>'
    for k in range(3):
        s += energy_can(780 + k * 70, 1700, (k - 1) * 8, 0.8)
    s += ('<g transform="translate(1010,1660)" stroke="#111" stroke-width="5"><rect x="-30" y="-60" width="60" height="60" rx="8" fill="#c0392b"/>'
          '<text x="0" y="-24" text-anchor="middle" font-family="Arial Black" font-size="14" fill="#fff" stroke="none">PINS</text></g>')
    return s

def energy_can(x, y, rot=0, sc=1.0, crushed=False):
    h = 50 if crushed else 110
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<rect x="-26" y="{-h}" width="52" height="{h}" rx="8" fill="#2b2b35"/>'
            f'<path d="M-26 {-h * 0.7:.0f} L26 {-h * 0.4:.0f}" stroke="#b6ff3a" stroke-width="10"/>'
            f'<text x="0" y="{-h * 0.15:.0f}" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#b6ff3a" stroke="none">ZAP</text></g>')

def vending_hall(t, cans=7, hour="4:47"):
    """library basement hallway at 4 AM: vending machine, flickering light, janitor, posters"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#6f7466"/>'
    for i, yy in enumerate(range(560, 1400, 60)):                                  # cinder blocks
        for xx in range(-100 + (i % 2) * 70, 1200, 140):
            s += f'<rect x="{xx}" y="{yy}" width="136" height="56" fill="#787d6e" stroke="#5f6457" stroke-width="3"/>'
    s += fluorescent(300, 470, t, flick=True) + fluorescent(860, 470, t)
    # vending machine
    s += ('<g stroke="#111" stroke-width="9"><rect x="560" y="620" width="400" height="800" rx="14" fill="#c0392b"/>'
          '<rect x="590" y="660" width="250" height="560" fill="#1b2238"/><rect x="860" y="700" width="70" height="160" fill="#2b2b35"/>'
          '<rect x="600" y="1260" width="240" height="90" fill="#0b0f22"/></g>'
          '<text x="760" y="1400" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#f4f1ea">ZAP ENERGY</text>')
    for r in range(4):
        for c in range(4):
            empty = r * 4 + c < cans + 6
            if not empty:
                s += f'<rect x="{605 + c * 58}" y="{690 + r * 130}" width="40" height="90" rx="6" fill="#2b2b35" stroke="#111" stroke-width="3"/><path d="M{605 + c * 58} {720 + r * 130} l40 20" stroke="#b6ff3a" stroke-width="6"/>'
            s += f'<path d="M{595 + c * 58} {790 + r * 130} L{655 + c * 58} {790 + r * 130}" stroke="#9aa3c7" stroke-width="4"/>'
    s += ('<g transform="translate(895,900)" stroke="#111" stroke-width="4"><rect x="-34" y="-18" width="68" height="36" fill="#0b0f22"/>'
          '<text x="0" y="8" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="20" fill="#ff3b5c" stroke="none">$1.00</text></g>'
          '<g transform="translate(760,610) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-120" y="-30" width="240" height="56" fill="#ffe14d"/>'
          '<text x="0" y="8" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">NO REFUNDS. EVER.</text></g>')
    # wall clock with the hour + posters
    s += ('<g transform="translate(260,720)" stroke="#111" stroke-width="6"><rect x="-130" y="-60" width="260" height="120" rx="14" fill="#0b0f22"/>'
          f'<text x="0" y="28" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="78" fill="#ff3b5c" stroke="none">{hour}</text></g>'
          '<text x="260" y="830" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#2b2b35">AM</text>')
    s += poster_free(260, 960, "#f4f1ea", ["SLEEP IS FOR", "the poor (- management)"], 3)
    s += poster_free(250, 1160, "#bfe3ff", ["STAFF ONLY", "(that means you, rabbit)"], -4)
    s += crack_free(470, 600) + crack_free(1000, 1000, 3)
    # floor
    s += '<path d="M-100 1420 L1200 1420 L1200 2100 L-100 2100 Z" fill="#8a8e80" stroke="#111" stroke-width="6"/>'
    for i, y in enumerate(range(1420, 2100, 90)):
        for j, x in enumerate(range(-100, 1200, 90)):
            if (i + j) % 2 == 0:
                s += f'<rect x="{x}" y="{y}" width="90" height="90" fill="#7d8173"/>'
    s += janitor(120, 1640, 0.8, t)
    return s

def vending_fg(t, cans=7):
    s = ""
    for k in range(cans):
        s += energy_can(120 + (k * 137) % 860, 1880 - (k % 3) * 40, (k * 47) % 80 - 40, 0.9, crushed=k % 2 == 0)
    s += ('<g stroke="#111" stroke-width="6"><path d="M880 1960 L900 1740 L1060 1740 L1080 1960 Z" fill="#f2c230"/></g>'
          '<text x="980" y="1830" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111">CAUTION</text>'
          '<text x="980" y="1866" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111">WET FLOOR</text>')
    return s

def cup_chart(k, called=False):
    """monitor inner: a cup & handle forming; k in 0..1 reveals the candles"""
    vals = [300, 240, 190, 150, 130, 135, 160, 200, 250, 300, 280, 265, 270, 290]
    n = max(2, int(len(vals) * k))
    s = ('<text x="540" y="660" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#ffffff">$CARROT  1H</text>')
    for i, h in enumerate(vals[:n]):
        x = 180 + i * 52
        s += f'<rect x="{x}" y="{1150 - h * 1.5:.0f}" width="34" height="{40}" fill="{"#39ff88" if i > 4 else "#ff3b5c"}" stroke="#111" stroke-width="3"/>'
    if called:
        s += ('<path d="M190 700 C250 1060 560 1060 640 700" fill="none" stroke="#ffe14d" stroke-width="8" stroke-dasharray="18 10"/>'
              '<path d="M640 700 L720 760 L860 720" fill="none" stroke="#ffe14d" stroke-width="8" stroke-dasharray="18 10"/>'
              '<text x="420" y="1000" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="40" fill="#ffe14d">cup</text>'
              '<text x="780" y="820" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="40" fill="#ffe14d">handle</text>')
    return s

# ---------- ep11 'Side Hustle': delivery bag, kid bike, night street, apartment door wall, sneaker store, savings jar ----------
def delivery_bag(x, y, sc=1.0, rot=0):
    """giant cube delivery backpack (no real brand: HUNGRY HARE)"""
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="7">'
            '<rect x="-120" y="-130" width="240" height="250" rx="16" fill="#ff8a3d"/><path d="M-120 -80 L120 -80" stroke-width="5"/>'
            '<rect x="-80" y="-60" width="160" height="120" rx="14" fill="#f4f1ea" stroke-width="5"/>'
            '<path d="M-20 20 L10 -30 L22 -22 Z" fill="#ff8a3d" stroke-width="4"/><path d="M12 -30 l10 -16 M16 -28 l18 -8" stroke="#2fae6a" stroke-width="5"/>'
            '<text x="0" y="46" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#111" stroke="none">HUNGRY HARE</text>'
            '<text x="0" y="104" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#111" stroke="none">fast-ish</text></g>')

def kid_bike(x, y, t, sc=1.0):
    """tiny pink kid's bike with streamers, basket and a bell. (x, y) = ground under the middle"""
    a = t * 14
    spk = "".join(f'<path d="M0 0 L{56 * math.cos(a + k * 1.05):.0f} {56 * math.sin(a + k * 1.05):.0f}" stroke-width="3"/>' for k in range(3))
    s = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="7">'
    for wx in (-120, 120):
        s += f'<g transform="translate({wx},-62)"><circle r="62" fill="none" stroke-width="12"/><circle r="62" fill="none" stroke="#ff8fb1" stroke-width="4"/>{spk}<circle r="8" fill="#bfc6d0"/></g>'
    s += ('<path d="M-120 -62 L-20 -62 L60 -170 L-60 -170 Z" fill="none" stroke="#ff4fa0" stroke-width="16"/>'
          '<path d="M-120 -62 L-20 -62 L60 -170 L-60 -170 Z" fill="none" stroke="#111" stroke-width="3"/>'
          '<path d="M60 -170 L120 -62 M60 -170 L70 -230 L110 -240" fill="none" stroke="#ff4fa0" stroke-width="14"/>'
          '<path d="M-60 -170 L-70 -200" stroke-width="10"/><ellipse cx="-74" cy="-206" rx="44" ry="14" fill="#7b8cff"/>'
          '<rect x="104" y="-232" width="70" height="50" rx="8" fill="#e6c98a"/><path d="M110 -220 L168 -220 M110 -204 L168 -204" stroke-width="3"/>'
          '<circle cx="96" cy="-244" r="10" fill="#f2c230" stroke-width="4"/>')
    for k in range(3):
        w = 14 * math.sin(t * 30 + k)
        s += f'<path d="M112 -240 C140 {-236 + w:.0f} 170 {-226 - w:.0f} {200 + k * 8} {-220 + k * 10 + w:.0f}" fill="none" stroke="{("#ff4fa0", "#39ff88", "#21f3ff")[k]}" stroke-width="6"/>'
    # training wheels
    s += '<path d="M-120 -62 L-150 -20" stroke-width="6"/><circle cx="-150" cy="-20" r="20" fill="#f4f1ea" stroke-width="5"/>'
    return s + '</g>'

def night_street(t):
    """the strip of shops at night: dark sky, lit windows, neon OPEN 24H, wet road"""
    s = storefronts(t)
    s += '<rect x="-100" y="-100" width="1300" height="2200" fill="#0b1030" opacity="0.5"/>'
    for x, w in ((-80, 320), (250, 300), (560, 300), (870, 320)):
        s += f'<rect x="{x + 40}" y="980" width="{w - 80}" height="230" fill="#ffd76a" opacity="0.35"/>'
    s += ('<g transform="translate(400,1050) rotate(-3)"><rect x="-120" y="-40" width="240" height="80" rx="20" fill="none" stroke="#ff4fa0" stroke-width="8"/>'
          '<text x="0" y="16" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ff8fc8">OPEN 24H</text></g>'
          '<text x="710" y="1140" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#39ff88">WINGS 2 FOR $1*</text>'
          '<text x="710" y="1170" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="18" fill="#bfe3ff">*not chicken</text>')
    for k in range(12):
        s += f'<circle cx="{(k * 211) % 1100}" cy="{300 + (k * 37) % 100}" r="3" fill="#dfe6ff" opacity="0.7"/>'
    s += '<ellipse cx="540" cy="1760" rx="420" ry="60" fill="#ffd76a" opacity="0.10"/>'
    for x in range(-60, 1200, 260):
        s += f'<rect x="{x}" y="1850" width="140" height="20" fill="#e8e8e8" opacity="0.8"/>'
    s += streetlamp(1000, 1600, t, 1.0)
    return s

def apt_door_wall(t, number="4B", door_open=False, notices=False):
    """a flat apartment hallway wall: wallpaper stripes, door with number plate + peephole, neighbor door, sconces, carpet"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#7f7a63"/>'
    for x in range(-100, 1200, 60):
        s += f'<rect x="{x}" y="480" width="26" height="1320" fill="#746f5a"/>'
    s += '<path d="M-100 1080 L1200 1080" stroke="#5e5a48" stroke-width="12"/>'                               # chair rail
    s += crack_free(560, 520) + crack_free(1010, 1150, 3) + crack_free(80, 1180, 8)
    s += '<ellipse cx="760" cy="700" rx="90" ry="60" fill="#6a6448" opacity="0.6"/>'                          # water stain
    s += fluorescent(540, 470, t, flick=True)
    # main door
    if door_open:
        s += ('<g stroke="#111" stroke-width="8"><rect x="110" y="880" width="360" height="920" fill="#2a2420"/>'
              '<path d="M110 880 L40 840 L40 1840 L110 1800 Z" fill="#6b4a33"/></g>'
              '<rect x="130" y="900" width="320" height="880" fill="#ffd76a" opacity="0.18"/>'
              '<rect x="200" y="960" width="80" height="110" fill="#3a5a8a" stroke="#111" stroke-width="5"/>')   # TV glow inside
    else:
        s += ('<g stroke="#111" stroke-width="8"><rect x="110" y="880" width="360" height="920" fill="#6b4a33"/>'
              '<rect x="150" y="930" width="280" height="360" fill="#7d5a40" stroke-width="5"/><rect x="150" y="1340" width="280" height="400" fill="#7d5a40" stroke-width="5"/>'
              '<circle cx="430" cy="1320" r="16" fill="#f2c230"/><circle cx="290" cy="960" r="10" fill="#111"/></g>')
    s += (f'<g stroke="#111" stroke-width="5"><rect x="240" y="830" width="100" height="44" rx="6" fill="#c9a24a"/></g>'
          f'<text x="290" y="864" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#111">{number}</text>')
    s += '<rect x="80" y="1800" width="420" height="40" fill="#5a4a3a" stroke="#111" stroke-width="5"/>'
    # neighbor door at the right edge
    s += ('<g stroke="#111" stroke-width="8"><rect x="880" y="880" width="360" height="920" fill="#5e4a3a"/></g>'
          '<g stroke="#111" stroke-width="4" transform="translate(960,1000) rotate(4)"><rect x="-70" y="-50" width="140" height="100" fill="#f4f1ea"/>'
          '<text x="0" y="-12" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#c0392b" stroke="none">NO</text>'
          '<text x="0" y="16" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">SOLICITING</text>'
          '<text x="0" y="38" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="13" fill="#111" stroke="none">(or eye contact)</text></g>')
    for k, (x, y) in enumerate([(620, 760), (1020, 760)]):                                                      # sconces
        s += f'<ellipse cx="{x}" cy="{y + 40}" rx="90" ry="110" fill="#ffd76a" opacity="0.13"/><path d="M{x - 30} {y} L{x + 30} {y} L{x + 20} {y + 50} L{x - 20} {y + 50} Z" fill="#e8d9a8" stroke="#111" stroke-width="5"/>'
    s += poster_free(660, 960, "#bfe3ff", ["QUIET HOURS:", "ALWAYS. - mgmt"], -3)
    s += ('<g transform="translate(690,1240) rotate(5)" stroke="#111" stroke-width="4"><rect x="-110" y="-50" width="220" height="100" fill="#ffe14d"/>'
          '<text x="0" y="-10" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#111" stroke="none">WHO KEEPS</text>'
          '<text x="0" y="22" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#c0392b" stroke="none">STEALING MY MAIL</text></g>')
    s += '<text x="700" y="1520" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="34" fill="#2b2b35" opacity="0.8" transform="rotate(-6 700 1520)">rent is theft</text>'
    if notices:
        for k, (x, y, r) in enumerate([(220, 1150, -8), (360, 1180, 6), (290, 1420, -3)]):
            s += bill_paper(x, y, r, ["OVERDUE", "FINAL NOTICE", "EVICTION?"][k]).replace("scale(1)", "")
    # carpet
    s += '<path d="M-100 1800 L1200 1800 L1200 2100 L-100 2100 Z" fill="#7a3a3a" stroke="#111" stroke-width="6"/>'
    for k in range(9):
        s += f'<path d="M{-100 + k * 160} 1820 l60 30 l60 -30 l60 30" fill="none" stroke="#6a2e2e" stroke-width="5"/>'
    s += '<ellipse cx="760" cy="1900" rx="90" ry="22" fill="#5a2a22" opacity="0.8"/>'
    return s

def hallway_fg(t):
    s = trash_bag(1010, 1960, 1.0) + trash_bag(60, 1980, 0.9)
    s += ('<g transform="translate(560,1950)" stroke="#111" stroke-width="5"><rect x="-110" y="-30" width="220" height="60" fill="#8a6a3a"/></g>'
          '<text x="560" y="1960" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#3a2a1a">GO AWAY</text>')
    s += roach(820, 1990, t)
    return s

def sneaker(x, y, sc=1.0, rot=0, crusty=False, col="#f4f1ea", acc="#ff3b5c", t=0.0):
    body = "#8a7a5a" if crusty else col
    a2 = "#5a5040" if crusty else acc
    s = (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="6">'
         f'<path d="M-110 0 L-110 -40 C-110 -70 -80 -80 -60 -80 L-20 -100 L30 -70 C70 -60 110 -40 120 -10 L120 0 Z" fill="{body}"/>'
         '<path d="M-116 0 L126 0 L126 18 L-116 18 Z" fill="#f4f1ea"/>'
         f'<path d="M-60 -40 C-20 -60 30 -40 70 -30" fill="none" stroke="{a2}" stroke-width="12"/>'
         '<path d="M-30 -86 L-10 -70 M-14 -92 L6 -76 M2 -96 L22 -80" stroke-width="4"/>')
    if crusty:
        s += '<path d="M60 -60 L80 -40 L50 -30 Z" fill="#2a2420"/><circle cx="-60" cy="-30" r="8" fill="#5a5040"/>'
        for k in range(3):
            w = 8 * math.sin(t * 8 + k)
            s += f'<path d="M{-60 + k * 50} -110 C{-80 + k * 50 + w:.0f} -150 {-40 + k * 50 - w:.0f} -170 {-60 + k * 50} -210" fill="none" stroke="#9ab83a" stroke-width="6"/>'
    return s + '</g>'

def shoebox(x, y, sc=1.0, rot=0, label="AIR HARES"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="6">'
            '<rect x="-130" y="-80" width="260" height="110" fill="#f2c230"/><rect x="-140" y="-100" width="280" height="36" fill="#e0b020"/>'
            f'<text x="0" y="-10" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#111" stroke="none">{label}</text>'
            '<text x="0" y="18" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="16" fill="#111" stroke="none">LIMITED (to everyone)</text></g>')

def jar(x, y, k, l1="TRADING FUND", l2="DO NOT TOUCH", sc=1.0):
    """glass savings jar, base at (x, y), filled to k (0..1) with green bills and coins"""
    h = 300
    fill = max(0.0, min(1.0, k)) * (h - 40)
    s = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="7">'
    s += f'<rect x="-110" y="{-fill:.0f}" width="220" height="{fill:.0f}" fill="#5fae5a" stroke="none"/>'
    for j in range(int(fill / 34)):
        s += f'<rect x="{-90 + (j % 3) * 20}" y="{-30 - j * 34}" width="150" height="26" rx="4" fill="#8fd18a" stroke-width="3" transform="rotate({(j * 23) % 30 - 15} {-15 + (j % 3) * 20} {-17 - j * 34})"/>'
    s += (f'<path d="M-120 -{h} L-120 -16 C-120 10 120 10 120 -16 L120 -{h}" fill="#cfe8f2" fill-opacity="0.35"/>'
          f'<rect x="-130" y="-{h + 40}" width="260" height="44" rx="10" fill="#c9a24a"/>'
          f'<rect x="-100" y="-{h - 50}" width="200" height="90" fill="#f4f1ea" stroke-width="5"/>'
          f'<text x="0" y="-{h - 86}" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#111" stroke="none">{l1}</text>'
          f'<text x="0" y="-{h - 120}" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="20" fill="#c0392b" stroke="none">{l2}</text>'
          f'<path d="M-96 -{h - 20} L-96 -40" stroke="#ffffff" stroke-width="8" opacity="0.5"/>')
    return s + '</g>'

def sneaker_store(t, line=True):
    """concrete sneaker shop at 5 AM: glowing window with one sneaker on a pedestal, a long line of grey NPCs with tents"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a2f4a"/>'
    s += '<rect x="-100" y="420" width="1300" height="560" fill="#c96a5a" opacity="0.25"/>'                     # dawn
    s += '<rect x="-100" y="520" width="1300" height="900" fill="#6e7078" stroke="#111" stroke-width="8"/>'
    for y in range(560, 1420, 120):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#5e6068" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="8"><rect x="200" y="560" width="680" height="110" fill="#1d1d24"/></g>'
          '<text x="540" y="638" text-anchor="middle" font-family="Arial Black" font-size="62" fill="#21f3ff">KICK VAULT</text>')
    s += ('<g stroke="#111" stroke-width="8"><rect x="260" y="720" width="560" height="440" fill="#1b2238"/></g>'
          '<ellipse cx="540" cy="940" rx="240" ry="190" fill="#ffe9a0" opacity="0.25"/>'
          '<g stroke="#111" stroke-width="6"><path d="M440 1080 L640 1080 L660 1150 L420 1150 Z" fill="#f4f1ea"/></g>')
    s += sneaker(540, 1050, 1.2, -8, t=t)
    s += '<text x="540" y="790" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffe14d">DROP: 6:00 AM</text>'
    s += poster_free(130, 820, "#ffe14d", ["LIMIT 1", "per human"], -5)
    s += poster_free(960, 860, "#ff8fb1", ["NO REFUNDS", "no feelings"], 4)
    s += '<text x="960" y="1110" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#39ff88" transform="rotate(-8 960 1110)">resellers welcome :)</text>'
    s += crack_free(90, 1000) + crack_free(1040, 600, 4)
    s += '<path d="M-100 1420 L1200 1420 L1200 2100 L-100 2100 Z" fill="#5a5c62" stroke="#111" stroke-width="8"/>'
    for x in range(-100, 1200, 180):
        s += f'<path d="M{x} 1420 L{x - 120} 2100" stroke="#4a4c52" stroke-width="5"/>'
    # velvet rope
    s += ('<g stroke="#111" stroke-width="6"><rect x="-20" y="1460" width="16" height="120" fill="#c9a24a"/><rect x="380" y="1460" width="16" height="120" fill="#c9a24a"/></g>'
          '<path d="M-4 1480 C120 1560 260 1560 388 1480" fill="none" stroke="#c0392b" stroke-width="14"/>')
    if line:
        s += ('<g stroke="#111" stroke-width="6"><path d="M560 1620 L700 1420 L840 1620 Z" fill="#3a7046"/><path d="M700 1420 L700 1620" stroke-width="4"/></g>')  # tent
        for k, (x, c) in enumerate([(110, "#7c838d"), (250, "#8d7c7c"), (400, "#7c8d80"), (900, "#7c7f8d")]):
            s += npc_stand(x, 1700 + (k % 2) * 30, 0.78, coat=c, mood="meh" if k % 2 else "smug")
        s += shoebox(400, 1720, 0.5) + '<text x="250" y="1300" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#bfe3ff">day 3 in line</text>'
    return s

def grandma(x, y, sc=1.0, t=0.0, arm=True):
    s = npc_stand(0, 0, 1.0, coat="#e8a0c0", mood="smug", hair="#e8e8e8")
    s += ('<g stroke="#111" stroke-width="5"><circle cx="0" cy="-392" r="30" fill="#e8e8e8"/>'
          '<circle cx="-14" cy="-326" r="16" fill="none" stroke-width="4"/><circle cx="16" cy="-326" r="16" fill="none" stroke-width="4"/>'
          '<path d="M-40 -230 C-20 -200 20 -200 40 -230" fill="none" stroke="#f4f1ea" stroke-width="8"/></g>')
    if arm:
        s += ('<path d="M40 -220 L140 -230" stroke="#111" stroke-width="24"/><path d="M40 -220 L140 -230" stroke="#e8a0c0" stroke-width="14"/>'
              '<g transform="translate(170,-236) rotate(-10)" stroke="#111" stroke-width="4"><rect x="-44" y="-22" width="88" height="44" fill="#8fd18a"/>'
              '<text x="0" y="10" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#1a5a1a" stroke="none">$20</text></g>')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})">' + s + '</g>'

# ================= ep12 'Discipline Arc' =================
def dumbbell(x, y, sc=1.0, rot=0, col="#3a3d44"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<rect x="-46" y="-8" width="92" height="16" fill="#9aa0a8"/><rect x="-70" y="-26" width="30" height="52" rx="6" fill="{col}"/>'
            f'<rect x="40" y="-26" width="30" height="52" rx="6" fill="{col}"/></g>')

def gym_bro(x, y, sc=1.0, t=0.0, mood="smug", tank="#c0c4cc", curl=False):
    """grey wojak-style NPC with a huge triangle torso and a tiny head"""
    mouth = {"meh": "M-10 -470 L10 -470", "smug": "M-12 -472 C-4 -464 8 -464 14 -476", "laugh": "M-14 -476 C-8 -458 10 -458 16 -476 Z"}[mood]
    a = 30 * math.sin(t * 6) if curl else 0
    s = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="6">'
         '<path d="M-60 0 L-50 -170 L50 -170 L60 0 Z" fill="#4a4e58"/>'                                   # shorts/legs
         '<path d="M-150 -400 L150 -400 L60 -170 L-60 -170 Z" fill="#d9d9d9"/>'                           # V torso
         f'<path d="M-100 -400 L100 -400 L50 -190 L-50 -190 Z" fill="{tank}"/>'
         '<path d="M-40 -330 C-20 -320 20 -320 40 -330 M-30 -280 L30 -280" fill="none" stroke-width="4"/>'
         '<ellipse cx="-180" cy="-330" rx="50" ry="80" fill="#d9d9d9"/>'
         f'<g transform="rotate({-a:.0f} 180 -380)"><ellipse cx="180" cy="-330" rx="50" ry="80" fill="#d9d9d9"/>'
         + (f'<g transform="translate(190,-250)">' + dumbbell(0, 0, 1.0, 90) + '</g>' if curl else '') + '</g>'
         '<circle cx="0" cy="-470" r="40" fill="#d9d9d9"/>'
         '<path d="M-40 -484 C-40 -526 40 -526 40 -484 C20 -500 -20 -500 -40 -484 Z" fill="#3a3a3a"/>'
         '<path d="M-16 -478 L-4 -478 M4 -478 L16 -478" stroke-width="5"/>'
         f'<path d="{mouth}" fill="#7a1530" stroke-width="4"/></g>')
    return s

def gym(t):
    """grimy 24h basement gym at 5 AM: concrete, mirror strip, motivational posters, rack, grey bros, chalk dust"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#585b62"/>'
    for i, y in enumerate(range(460, 1400, 60)):                                                   # cinder blocks
        for x in range(-100 + (i % 2) * 70, 1200, 140):
            s += f'<rect x="{x}" y="{y}" width="136" height="56" fill="#62656c" stroke="#4c4f56" stroke-width="3"/>'
    s += '<rect x="-100" y="760" width="1300" height="14" fill="#c0392b"/>'
    s += fluorescent(260, 470, t) + fluorescent(820, 480, t, flick=True)
    # mirror strip
    s += '<g stroke="#111" stroke-width="8"><rect x="300" y="820" width="760" height="440" fill="#8fa6b4"/></g>'
    s += '<path d="M360 840 L460 1240 M520 840 L560 1000 M900 840 L1000 1240" stroke="#c9dbe6" stroke-width="10" opacity="0.6"/>'
    s += crack_free(960, 880, 3)
    s += '<text x="680" y="1230" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#2a3a46" transform="rotate(-3 680 1230)">pls wipe the mirror after kissing it</text>'
    # posters
    s += poster_free(150, 580, "#ffe14d", ["NO PAIN", "NO GAIN"], -4)
    s += poster_free(560, 600, "#ff8fb1", ["5 AM CLUB", "members: 2"], 3)
    s += poster_free(930, 580, "#bfe3ff", ["DO YOU", "EVEN LIFT?"], -2)
    s += '<text x="140" y="740" font-family="Arial Black" font-size="22" fill="#2a2a2a" transform="rotate(-3 140 740)">LEG DAY: CANCELLED</text>'
    # dumbbell rack (left)
    s += '<g stroke="#111" stroke-width="7"><rect x="20" y="1030" width="260" height="30" fill="#2b2b35"/><rect x="20" y="1160" width="260" height="30" fill="#2b2b35"/>'
    s += '<path d="M40 1060 L40 1400 M260 1060 L260 1400" stroke-width="14"/></g>'
    for k in range(3):
        s += dumbbell(80 + k * 80, 1010, 0.7) + dumbbell(80 + k * 80, 1140, 0.85, col="#5a3a3a")
    # clock
    s += '<g stroke="#111" stroke-width="6"><circle cx="1000" cy="760" r="0" fill="none"/></g>'
    # rubber floor
    s += '<path d="M-100 1400 L1200 1400 L1200 2100 L-100 2100 Z" fill="#2e3036" stroke="#111" stroke-width="8"/>'
    for x in range(-100, 1300, 200):
        s += f'<path d="M{x} 1400 L{x - 160} 2100" stroke="#24262b" stroke-width="5"/>'
    for y in (1560, 1780):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#24262b" stroke-width="5"/>'
    # treadmill w/ grey npc in the back right
    s += ('<g stroke="#111" stroke-width="7"><path d="M780 1430 L1080 1430 L1100 1480 L760 1480 Z" fill="#3a3d44"/>'
          '<path d="M1040 1430 L1040 1240 L1000 1220" fill="none" stroke-width="10"/><rect x="960" y="1200" width="90" height="40" fill="#21f3ff"/></g>')
    s += npc_stand(900, 1440, 0.62, coat="#8a8f99", mood="meh")
    # chalk dust
    for k in range(6):
        ph = (t * 0.4 + k / 6) % 1
        s += f'<circle cx="{(k * 197 + 80) % 1080}" cy="{1300 - 200 * ph:.0f}" r="{18 + 16 * ph:.0f}" fill="#f4f1ea" opacity="{0.25 * (1 - ph):.2f}"/>'
    return s

def gym_fg(t):
    s = dumbbell(120, 1880, 1.3, -12) + dumbbell(980, 1900, 1.2, 18, col="#5a3a3a")
    s += ('<g stroke="#111" stroke-width="6"><path d="M840 1800 L900 1800 L910 1900 L830 1900 Z" fill="#bfe3ff" opacity="0.9"/>'
          '<rect x="850" y="1770" width="40" height="30" fill="#2f6bff"/></g>')
    s += '<path d="M200 1910 C260 1860 360 1880 420 1920 L420 1960 L200 1960 Z" fill="#e8e8e8" stroke="#111" stroke-width="6"/>'   # towel
    s += '<text x="300" y="1950" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#c0392b">SWEAT</text>'
    return s

def barbell(x, y, sc=1.0, rot=0, plates="#ff8fb1", label="2.5 lb"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({sc})" stroke="#111" stroke-width="5">'
            '<rect x="-300" y="-8" width="600" height="16" fill="#9aa0a8"/>'
            f'<rect x="-290" y="-34" width="22" height="68" rx="4" fill="{plates}"/><rect x="268" y="-34" width="22" height="68" rx="4" fill="{plates}"/>'
            f'<text x="-279" y="62" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#ffffff" stroke="none">{label}</text></g>')

def bathroom(t, mirror_sparkle=False, steam=False):
    """mouldy tiny bathroom: green-grey tiles, duck shower curtain, mirror cabinet, toilet, flickering bulb"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8a9488"/>'
    for y in range(460, 1420, 66):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#76806f" stroke-width="3"/>'
    for x in range(-100, 1200, 66):
        s += f'<path d="M{x} 460 L{x} 1420" stroke="#76806f" stroke-width="3"/>'
    for k in range(9):                                                                              # mould
        s += f'<ellipse cx="{(k * 173 + 40) % 1100}" cy="{480 + (k * 89) % 120}" rx="{26 + k % 3 * 14}" ry="{12 + k % 2 * 6}" fill="#4f5a3a" opacity="0.55"/>'
    s += crack_free(120, 900, 2) + crack_free(1020, 700, 6)
    s += bulb(540, 470, t, flicker=True)
    # mirror cabinet (right)
    s += '<g stroke="#111" stroke-width="8"><rect x="700" y="640" width="320" height="420" rx="10" fill="#d9d9d9"/><rect x="722" y="662" width="276" height="376" fill="#a9c3cf"/></g>'
    s += '<path d="M740 700 L820 1000 M860 690 L900 840" stroke="#e6f3f8" stroke-width="10" opacity="0.7"/>'
    s += '<text x="860" y="1100" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="24" fill="#2a2a2a" transform="rotate(-4 860 1100)">u got this king</text>'
    if mirror_sparkle:
        for k in range(5):
            a = t * 4 + k
            xx, yy = 760 + (k * 61) % 220, 700 + (k * 97) % 300
            r = 14 + 8 * math.sin(a)
            s += f'<path d="M{xx} {yy - r:.0f} L{xx + 5} {yy - 5} L{xx + r:.0f} {yy} L{xx + 5} {yy + 5} L{xx} {yy + r:.0f} L{xx - 5} {yy + 5} L{xx - r:.0f} {yy} L{xx - 5} {yy - 5} Z" fill="#fff6a0" stroke="#111" stroke-width="3"/>'
    # sink
    s += ('<g stroke="#111" stroke-width="7"><path d="M720 1180 L1000 1180 L970 1260 L750 1260 Z" fill="#f4f1ea"/><rect x="840" y="1260" width="40" height="160" fill="#d9d9d9"/>'
          '<path d="M860 1180 L860 1140 L900 1140" fill="none" stroke-width="10"/></g>')
    s += '<g stroke="#111" stroke-width="5"><rect x="760" y="1120" width="34" height="60" rx="6" fill="#ff8fb1"/><path d="M930 1130 L990 1170" stroke-width="10"/></g>'
    # shower curtain rail + duck curtain (left), shower head
    s += '<path d="M-100 560 L560 560" stroke="#111" stroke-width="12"/><path d="M-100 560 L560 560" stroke="#c9ced6" stroke-width="6"/>'
    s += ('<path d="M420 570 C440 800 400 1100 450 1440 L560 1440 C520 1100 560 800 540 570 Z" fill="#bfe3ff" stroke="#111" stroke-width="7"/>')
    for k in range(4):
        yy = 680 + k * 200
        s += f'<g transform="translate(490,{yy})" stroke="#111" stroke-width="3"><ellipse rx="22" ry="14" fill="#ffe14d"/><circle cx="16" cy="-14" r="10" fill="#ffe14d"/><path d="M24 -14 L36 -10 L24 -8 Z" fill="#ff9f1a"/></g>'
    s += '<g stroke="#111" stroke-width="8"><path d="M200 470 L200 600 L260 640" fill="none" stroke-width="12"/><path d="M230 620 L310 660 L290 690 L210 650 Z" fill="#c9ced6"/></g>'
    # tub/shower floor + bathroom floor
    s += '<path d="M-100 1420 L1200 1420 L1200 2100 L-100 2100 Z" fill="#6f7a78" stroke="#111" stroke-width="8"/>'
    for i, y in enumerate(range(1420, 2100, 90)):
        for x in range(-100 + (i % 2) * 45, 1200, 90):
            s += f'<rect x="{x}" y="{y}" width="88" height="88" fill="{"#7b8684" if (x // 90 + i) % 2 else "#68726f"}"/>'
    s += '<g stroke="#111" stroke-width="7"><rect x="-80" y="1380" width="560" height="70" rx="20" fill="#e8e8e8"/></g>'
    if steam:
        for k in range(5):
            ph = (t * 0.6 + k / 5) % 1
            s += f'<circle cx="{120 + k * 70}" cy="{900 - 200 * ph:.0f}" r="{40 + 40 * ph:.0f}" fill="#ffffff" opacity="{0.35 * (1 - ph):.2f}"/>'
    return s

def toilet(x, y, sc=1.0):
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="7"><rect x="-70" y="-260" width="140" height="120" rx="12" fill="#f4f1ea"/>'
            '<path d="M-90 -140 L90 -140 C90 -60 50 -20 30 0 L-30 0 C-50 -20 -90 -60 -90 -140 Z" fill="#f4f1ea"/>'
            '<ellipse cx="0" cy="-140" rx="90" ry="24" fill="#e8e8e8"/><rect x="40" y="-240" width="24" height="10" fill="#c9ced6"/></g>')

def bathroom_fg(t):
    s = toilet(980, 1980, 1.1)
    s += ('<g stroke="#111" stroke-width="5"><rect x="60" y="1860" width="120" height="90" rx="10" fill="#f4f1ea"/>'
          '<ellipse cx="120" cy="1860" rx="60" ry="16" fill="#e8e8e8"/></g>'
          '<text x="120" y="1920" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111">SCALE</text>')
    s += '<path d="M780 1900 C820 1870 870 1880 900 1920 L900 1960 L780 1960 Z" fill="#ff8fb1" stroke="#111" stroke-width="6"/>'   # bathmat
    s += roach(640, 1940, t)
    return s

def cold_water(x, y, t, n=16):
    """icy shower spray from (x,y) downward with ice crystals"""
    s = ""
    for k in range(n):
        ph = (t * 3 + k / n) % 1
        xx = x + (k - n / 2) * 14 + 60 * ph * ((k % 3) - 1)
        yy = y + 700 * ph
        s += f'<path d="M{xx:.0f} {yy:.0f} l-4 26" stroke="#bfe3ff" stroke-width="7" stroke-linecap="round"/>'
    for k in range(6):
        ph = (t * 1.5 + k / 6) % 1
        xx, yy = x - 120 + k * 50, y + 100 + 500 * ph
        s += (f'<g transform="translate({xx:.0f},{yy:.0f}) rotate({t * 90 + k * 30:.0f})" stroke="#e8f6ff" stroke-width="4">'
              '<path d="M-14 0 L14 0 M0 -14 L0 14 M-10 -10 L10 10 M-10 10 L10 -10"/></g>')
    return s

def icicles(x, y, sc=1.0):
    return f'<g transform="translate({x},{y}) scale({sc})" stroke="#111" stroke-width="4">' + "".join(
        f'<path d="M{-60 + k * 30} 0 L{-48 + k * 30} {40 + (k * 17) % 30} L{-36 + k * 30} 0 Z" fill="#dff4ff"/>' for k in range(5)) + '</g>'

def donut(x, y, sc=1.0, icing="#ff8fb1", bite=False):
    s = (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="4"><ellipse rx="46" ry="30" fill="#d9a05a"/>'
         f'<ellipse rx="40" ry="24" fill="{icing}"/><ellipse rx="12" ry="7" fill="#7a5a3a"/>')
    s += "".join(f'<path d="M{(k * 23) % 60 - 30} {(k * 13) % 30 - 15} l8 3" stroke="{("#ffe14d", "#21f3ff", "#39ff88")[k % 3]}" stroke-width="4"/>' for k in range(7))
    if bite:
        s += '<circle cx="40" cy="-14" r="16" fill="#a89a86" stroke="none"/>'
    return s + '</g>'

def croissant(x, y, sc=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="4">'
            '<path d="M-60 10 C-50 -30 50 -30 60 10 C40 0 20 -6 0 -6 C-20 -6 -40 0 -60 10 Z" fill="#e0a64a"/>'
            '<path d="M-30 -14 L-24 4 M0 -20 L0 0 M30 -14 L24 4" stroke-width="3"/></g>')

def pastry_case_fg(t, free_sign=True):
    """glass pastry case across the bottom of the frame"""
    s = '<g stroke="#111" stroke-width="8"><rect x="-40" y="1540" width="1160" height="420" fill="#6b4a33"/>'
    s += '<path d="M-40 1540 L-40 1300 L1120 1300 L1120 1540" fill="#dff4ff" fill-opacity="0.35"/></g>'
    s += '<path d="M-40 1420 L1120 1420" stroke="#111" stroke-width="6"/>'
    for k in range(7):
        s += donut(80 + k * 150, 1395, 0.8, ("#ff8fb1", "#7a4a2a", "#f4f1ea", "#ffe14d")[k % 4])
        s += croissant(120 + k * 150, 1515, 0.8) if k % 2 else f'<g transform="translate({120 + k * 150},1510)" stroke="#111" stroke-width="4"><path d="M-36 0 L-28 -40 L28 -40 L36 0 Z" fill="#8a5a3a"/><ellipse cx="0" cy="-44" rx="40" ry="22" fill="#a86a3a"/></g>'
    s += '<path d="M40 1330 L200 1420 M700 1320 L780 1380" stroke="#ffffff" stroke-width="10" opacity="0.5"/>'
    if free_sign:
        s += ('<g transform="translate(860,1270) rotate(6)" stroke="#111" stroke-width="5"><rect x="-150" y="-44" width="300" height="88" fill="#ffe14d"/>'
              '<text x="0" y="-6" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#c0392b" stroke="none">FREE FOR STAFF</text>'
              '<text x="0" y="28" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#111" stroke="none">(day-old, still slaps)</text></g>')
    s += '<text x="300" y="1760" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#f4e0c0">BAKED FRESH*</text>'
    s += '<text x="300" y="1800" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="22" fill="#d9c0a0">*last tuesday</text>'
    return s

def celery(x, y, sc=1.0, rot=0, bitten=0):
    h = 160 - bitten * 40
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<path d="M-12 0 L-10 {-h} L10 {-h} L12 0 Z" fill="#9fd65a"/><path d="M-4 -10 L-3 {-h + 10} M4 -10 L3 {-h + 10}" stroke="#6aa63a" stroke-width="3"/>'
            + ('' if bitten else f'<path d="M0 {-h} C-30 {-h - 40} -40 {-h - 20} -30 {-h - 50} M0 {-h} C30 {-h - 40} 40 {-h - 20} 30 {-h - 50}" fill="none" stroke="#5aa63a" stroke-width="8"/>')
            + '</g>')

def pizza_box(x, y, sc=1.0, rot=0, open_=False):
    s = f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="5">'
    if open_:
        s += ('<path d="M-110 -10 L110 -10 L130 40 L-130 40 Z" fill="#c9a27a"/><path d="M-100 -6 L100 -6 L116 34 L-116 34 Z" fill="#e8b84a"/>'
              '<circle cx="-40" cy="12" r="10" fill="#c0392b"/><circle cx="30" cy="6" r="10" fill="#c0392b"/><circle cx="70" cy="24" r="9" fill="#c0392b"/>'
              '<path d="M-110 -10 L-90 -110 L130 -110 L110 -10 Z" fill="#d9b48a"/>')
    else:
        s += ('<path d="M-120 -20 L120 -20 L120 20 L-120 20 Z" fill="#c9a27a"/><path d="M-120 -20 L-80 -50 L160 -50 L120 -20 Z" fill="#d9b48a"/>'
              '<path d="M120 -20 L160 -50 L160 -10 L120 20 Z" fill="#b08a62"/>'
              '<text x="0" y="10" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#c0392b" stroke="none">PIZZA</text>')
    return s + '</g>'

def habit_calendar(n_x, t=0.0, fail_day=None):
    """big paper wall calendar 'DISCIPLINE' with day boxes, X's appear one by one"""
    s = ('<g transform="translate(540,1030) rotate(-2)" stroke="#111" stroke-width="8"><rect x="-380" y="-360" width="760" height="720" fill="#f4f1ea"/>'
         '<rect x="-380" y="-360" width="760" height="120" fill="#c0392b"/></g>')
    s += '<text x="540" y="745" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#ffffff" transform="rotate(-2 540 1030)">DISCIPLINE</text>'
    g = '<g transform="rotate(-2 540 1030)">'
    for k in range(14):
        cx, cy = 230 + (k % 7) * 104, 870 + (k // 7) * 200
        g += f'<rect x="{cx - 46}" y="{cy - 60}" width="92" height="170" fill="none" stroke="#111" stroke-width="4"/>'
        g += f'<text x="{cx - 36}" y="{cy - 30}" font-family="Arial Black" font-size="24" fill="#111">{k + 1}</text>'
        if k < n_x:
            col = "#c0392b"
            g += f'<path d="M{cx - 34} {cy - 10} L{cx + 34} {cy + 90} M{cx + 34} {cy - 10} L{cx - 34} {cy + 90}" stroke="{col}" stroke-width="12" stroke-linecap="round"/>'
        if fail_day is not None and k == fail_day:
            g += f'<text x="{cx}" y="{cy + 60}" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#c0392b">?</text>'
    g += '</g>'
    return s + g

def park_dawn(t):
    """city park at dawn: pink sky, rising sun, skyline, trees, pond with ducks, bench, joggers, joke signs"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#e9a08a"/>'
    s += '<rect x="-100" y="-100" width="1300" height="700" fill="#b07aa0"/><rect x="-100" y="500" width="1300" height="300" fill="#f0b08a"/>'
    s += '<circle cx="760" cy="900" r="150" fill="#ffd76a" opacity="0.9"/><circle cx="760" cy="900" r="230" fill="#ffd76a" opacity="0.2"/>'
    for k, (bx, bh) in enumerate(((0, 300), (120, 420), (240, 260), (360, 480), (520, 340), (640, 380), (820, 300), (940, 460), (1060, 280))):
        s += f'<rect x="{bx - 60}" y="{1000 - bh}" width="130" height="{bh}" fill="#6a5a7a" stroke="#111" stroke-width="5"/>'
        for w in range(4):
            s += f'<rect x="{bx - 40 + (w % 2) * 50}" y="{1030 - bh + 20 + (w // 2) * 60}" width="22" height="28" fill="#ffd76a" opacity="0.7"/>'
    s += '<path d="M-100 1000 L1200 1000 L1200 2100 L-100 2100 Z" fill="#6f8a5a" stroke="#111" stroke-width="8"/>'
    for k in range(30):
        s += f'<path d="M{(k * 137) % 1200 - 60} {1060 + (k * 71) % 500} l6 -18 l6 18" fill="none" stroke="#5a7448" stroke-width="4"/>'
    # trees
    for x, sc in ((60, 1.1), (1010, 1.0), (330, 0.7)):
        s += (f'<g transform="translate({x},1100) scale({sc})" stroke="#111" stroke-width="7"><rect x="-22" y="-260" width="44" height="270" fill="#6b4a33"/>'
              '<circle cx="-60" cy="-300" r="90" fill="#4f7a46"/><circle cx="60" cy="-310" r="90" fill="#4f7a46"/><circle cx="0" cy="-390" r="100" fill="#5a8a4f"/></g>')
    # pond
    s += '<ellipse cx="760" cy="1180" rx="300" ry="80" fill="#7aa6c0" stroke="#111" stroke-width="7"/>'
    for k in range(3):
        dx = 640 + k * 90 + 20 * math.sin(t * 2 + k)
        s += f'<g transform="translate({dx:.0f},1170)" stroke="#111" stroke-width="4"><ellipse rx="26" ry="14" fill="#f4f1ea"/><circle cx="20" cy="-14" r="11" fill="#f4f1ea"/><path d="M29 -14 L42 -10 L29 -8 Z" fill="#ff9f1a"/></g>'
    # path
    s += '<path d="M-100 1500 C300 1420 700 1440 1200 1380 L1200 1600 C700 1640 300 1640 -100 1720 Z" fill="#c9b591" stroke="#111" stroke-width="7"/>'
    s += poster_free(200, 1260, "#ffe14d", ["PARK RULES:", "no crying"], -5)
    s += '<text x="200" y="1360" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="22" fill="#2a2a2a">(after 6 AM)</text>'
    # bench
    s += ('<g stroke="#111" stroke-width="7"><rect x="430" y="1300" width="220" height="24" fill="#8a6a4a"/><rect x="430" y="1250" width="220" height="24" fill="#8a6a4a"/>'
          '<path d="M450 1324 L450 1380 M630 1324 L630 1380" stroke-width="10"/></g>')
    s += npc_stand(540, 1350, 0.45, coat="#8a8f99", mood="meh")
    s += streetlamp(980, 1420, t, 0.7)
    for k in range(3):
        s += bird(150 + k * 300 + 40 * math.sin(t * 2 + k), 640 + 30 * k, t + k, 0.8)
    return s

def park_fg(t):
    s = ""
    for x, y, r in ((-20, 1960, 160), (1100, 1940, 170), (260, 2010, 110)):
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3f6a3a" stroke="#111" stroke-width="7"/><circle cx="{x + 40}" cy="{y - 60}" r="{r * 0.6:.0f}" fill="#4f7a46" stroke="#111" stroke-width="6"/>'
    s += trash_can(860, 1960, t)
    return s

# ---------- ep13 'The $1,000 Account': bank lobby, teller, coin counter, DM bubbles ----------
def bank(t):
    """drab bank lobby: beige marble wall, teller windows behind glass, rope line, joke signs, clock, plant, grey NPC queue"""
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#b9b29f"/>'
    for x in range(-100, 1200, 180):
        s += f'<path d="M{x} 420 L{x} 1180" stroke="#a8a08c" stroke-width="5"/>'
    s += crack_free(150, 600) + crack_free(900, 640, 3)
    s += fluorescent(300, 470, t) + fluorescent(780, 470, t, flick=True)
    s += ('<g stroke="#111" stroke-width="8"><rect x="-60" y="560" width="1200" height="80" fill="#6b5a48"/></g>'
          '<text x="540" y="618" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="48" fill="#e8d9a8">FIRST NATIONAL BANK OF MEH</text>')
    s += wall_clock(930, 780, t, 9) + poster_free(170, 800, "#f4f1ea", ("NO LOLLIPOPS", "FOR ADULTS"), -3)
    s += poster_free(560, 790, "#ffe14d", ("COIN COUNTER", "FEE: 8%"), 2)
    s += '<rect x="-100" y="1000" width="1300" height="260" fill="#7a6a58" stroke="#111" stroke-width="8"/>'      # counter
    for x in (60, 420, 780):
        s += (f'<g stroke="#111" stroke-width="7"><rect x="{x}" y="880" width="280" height="120" fill="#cfe8f2" fill-opacity="0.45"/>'
              f'<path d="M{x + 40} 900 L{x + 80} 990" stroke="#ffffff" stroke-width="6" opacity="0.6"/></g>')
    s += ('<g transform="translate(920,940) rotate(4)" stroke="#111" stroke-width="5"><rect x="-90" y="-26" width="180" height="52" fill="#e0304a"/>'
          '<text x="0" y="10" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#fff" stroke="none">CLOSED</text></g>')
    s += '<path d="M-100 1260 L1200 1260 L1200 2100 L-100 2100 Z" fill="#8a8478" stroke="#111" stroke-width="6"/>'
    for x in range(-200, 1300, 200):
        s += f'<path d="M{x} 1260 L{x - 120} 2100" stroke="#7a7468" stroke-width="5"/>'
    for y in range(1400, 2100, 180):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#7a7468" stroke-width="5"/>'
    s += plant(1020, 1300, 1.0, dead=True)
    return s

def bank_fg(t):
    s = ''
    for x in (60, 1020):
        s += (f'<g stroke="#111" stroke-width="6"><rect x="{x - 14}" y="1700" width="28" height="260" fill="#c9a24a"/>'
              f'<ellipse cx="{x}" cy="1700" rx="30" ry="14" fill="#c9a24a"/><ellipse cx="{x}" cy="1960" rx="60" ry="18" fill="#a8842a"/></g>')
    s += '<path d="M74 1720 C300 1800 760 1800 1006 1720" fill="none" stroke="#8a1a2a" stroke-width="18"/>'
    s += '<path d="M74 1720 C300 1800 760 1800 1006 1720" fill="none" stroke="#c0392b" stroke-width="10"/>'
    s += bill_paper(240, 1960, -8, "DEPOSIT SLIP") + bill_paper(820, 1990, 10, "OVERDRAFT")
    return s

def teller(x, y, sc=1.0, mood="meh", t=0.0):
    s = npc_stand(x, y, sc, coat="#5a6a7a", mood=mood, hair="#2b2b35")
    s += (f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
          '<path d="M-26 -262 L0 -200 L26 -262" fill="#c0392b"/>'
          '<rect x="-44" y="-340" width="36" height="20" rx="4" fill="none" stroke-width="4"/><rect x="8" y="-340" width="36" height="20" rx="4" fill="none" stroke-width="4"/>'
          '<rect x="20" y="-200" width="56" height="30" rx="4" fill="#f4f1ea" stroke-width="3"/>'
          '<text x="48" y="-180" text-anchor="middle" font-family="Arial Black" font-size="12" fill="#111" stroke="none">DEB</text></g>')
    return s

def coin_pile(x, y, n=20, sc=1.0):
    s = f'<g transform="translate({x:.0f},{y:.0f}) scale({sc})" stroke="#111" stroke-width="4">'
    for k in range(n):
        cx = ((k * 53) % 260) - 130
        cy = -((k * 7) % 5) * 14 - (k // 8) * 12
        s += f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="11" fill="{"#c9a24a" if k % 3 else "#b07a4a"}"/>'
    return s + '</g>'

def dm_bubble(x, y, who, msg, rot=0, sc=1.0, col="#2a3150"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<rect x="-250" y="-60" width="500" height="120" rx="26" fill="{col}"/>'
            '<circle cx="-200" cy="0" r="34" fill="#d9d9d9"/><path d="M-214 -6 L-206 -6 M-194 -6 L-186 -6 M-210 12 L-190 12" stroke-width="4"/>'
            f'<text x="-150" y="-16" font-family="Arial Black" font-size="22" fill="#ff8fb1" stroke="none">{who}</text>'
            f'<text x="-150" y="28" font-family="Arial" font-weight="bold" font-size="28" fill="#ffffff" stroke="none">{msg}</text></g>')
