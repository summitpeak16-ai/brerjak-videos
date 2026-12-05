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
