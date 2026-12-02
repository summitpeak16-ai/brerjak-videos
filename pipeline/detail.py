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
