"""Notebook-tutorial Shorts ("dad helping with homework" style) — shared library.
Look: top-down dark wood desk, spiral notebook with light-blue grid paper, handwriting that writes itself on
in sync with the narration, a hand holding a red pen that follows the line being written, a black rounded hook
box with white bold text in the middle, the channel signature bottom-right.
Voice: Gemini 3.8 Flash TTS when GEMINI_API_KEY works (warm 'dad explaining' style), otherwise Kokoro (am_michael).
No music, no sound effects.

A script defines TITLE (hook box text), PAGE (list of scenes). Each scene = dict(line=narration, items=[...]);
items are written on one after another during that scene. Item kinds:
  T(text, x, y, size=40, color=BLUE, font="Kalam")      handwritten text (left-aligned at x, baseline y)
  H(num, text, y)                                        step heading: circled number + text
  C(text, y, color=BLUE)                                 red checkbox bullet + text (indented)
  U(x0, x1, y, color=RED)                                hand-drawn underline (wavy)
  HL(x, y, w, h, color)                                  highlighter box (drawn behind text that follows)
  HEART(x, y), ARROW(x0, y0, x1, y1)
"""
import os, math, json, base64, io, wave, subprocess, shutil, random
import numpy as np
from PIL import Image, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
W, HGT = 1080, 1920
BLUE, BLACK, RED, GREEN, GREY = "#1d3c97", "#23232b", "#d42a2a", "#1d8a4a", "#6b6b74"
HLC = {"yellow": "#fff06a", "green": "#9bf09a", "blue": "#9fdcff", "pink": "#ffb3d9", "orange": "#ffc27a"}
PAGE_X0, PAGE_Y0, PAGE_X1, PAGE_Y1 = 78, 150, 1012, 1660
SIGN = "@DonBrerFinance"

def install_fonts():
    d = os.path.expanduser("~/.fonts"); os.makedirs(d, exist_ok=True)
    new = False
    for f in os.listdir(FONTS):
        if not os.path.exists(os.path.join(d, f)):
            shutil.copy(os.path.join(FONTS, f), d); new = True
    if new:
        subprocess.run(["fc-cache", "-f"], check=False)

_FC = {}
def tw(text, size, font="Kalam", bold=False):
    """text width in px (measured with the real font file)"""
    fn = {"Kalam": "Kalam-Bold.ttf" if bold else "Kalam-Regular.ttf", "Caveat": "Caveat[wght].ttf"}[font]
    k = (fn, size)
    if k not in _FC:
        _FC[k] = ImageFont.truetype(os.path.join(FONTS, fn), size)
    return _FC[k].getlength(text)

# ---------- item constructors ----------
def T(text, x, y, size=40, color=BLUE, font="Kalam", bold=False):
    return dict(k="t", text=text, x=x, y=y, size=size, color=color, font=font, bold=bold, w=tw(text, size, font, bold))
def H(num, text, y, color=BLUE, size=50):
    return dict(k="h", num=str(num), text=text, x=150, y=y, size=size, color=color, w=70 + tw(text, size, "Kalam", True))
def C(text, y, color=BLUE, size=36, x=200, hl=None, hlc="yellow"):
    """checkbox bullet; hl = a substring of text to mark with a highlighter (colour hlc)"""
    d = dict(k="c", text=text, x=x, y=y, size=size, color=color, w=44 + tw(text, size))
    if hl:
        i = text.index(hl)
        d["hl"] = (x + 44 + tw(text[:i], size) - 6, tw(hl, size) + 12, HLC.get(hlc, hlc))
    return d
def U(x0, x1, y, color=RED):
    return dict(k="u", x=x0, y=y, x1=x1, color=color, w=x1 - x0)
def HL(x, y, w, h, color="yellow"):
    return dict(k="hl", x=x, y=y, wd=w, ht=h, color=HLC.get(color, color), w=w)
def HEART(x, y, s=1.0):
    return dict(k="heart", x=x, y=y, s=s, w=60 * s)
def ARROW(x0, y0, x1, y1, color=BLUE):
    return dict(k="arrow", x=x0, y=y0, x1=x1, y1=y1, color=color, w=math.hypot(x1 - x0, y1 - y0))

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------- static background (desk + notebook), rendered once ----------
def make_background(path):
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:HGT, 0:W].astype(np.float32)
    # walnut desk: vertical planks, wavy grain
    warp = np.sin(y / 140.0 + np.sin(x / 90.0) * 1.3) * 9 + np.sin(y / 37.0) * 2
    grain = np.sin((x + warp) / 5.5) * 0.5 + np.sin((x + warp * 1.7) / 2.3) * 0.25
    noise = rng.normal(0, 1, (HGT // 4, W // 4)).astype(np.float32)
    noise = np.array(Image.fromarray(noise).resize((W, HGT), Image.BICUBIC))
    t = 0.55 + 0.10 * grain + 0.05 * noise
    plank = ((x // 270) % 2) * 0.05
    t = t - plank
    base = np.array([92, 58, 36], np.float32)
    img = base[None, None, :] * t[..., None] * 1.25
    seams = (np.abs((x % 270) - 0) < 2)
    img[seams] *= 0.55
    img = np.clip(img, 0, 255).astype(np.uint8)
    bg = Image.fromarray(img, "RGB")
    # paper shadow + paper
    sh = Image.new("L", (W, HGT), 0)
    from PIL import ImageDraw, ImageFilter
    ImageDraw.Draw(sh).rectangle([PAGE_X0 + 10, PAGE_Y0 + 16, PAGE_X1 + 14, PAGE_Y1 + 22], fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    bg = Image.composite(Image.new("RGB", (W, HGT), (20, 12, 6)), bg, sh)
    paper = np.full((PAGE_Y1 - PAGE_Y0, PAGE_X1 - PAGE_X0, 3), [250, 249, 243], np.float32)
    pn = rng.normal(0, 2.2, paper.shape[:2]).astype(np.float32)
    paper += pn[..., None]
    py, px = np.mgrid[0:paper.shape[0], 0:paper.shape[1]]
    paper *= (1 - 0.05 * (px / paper.shape[1]))[..., None]  # soft light falloff to the right
    gx = ((px + 6) % 30) < 2
    gy = ((py + 10) % 30) < 2
    grid = gx | gy
    paper[grid] = paper[grid] * 0.80 + np.array([150, 185, 220]) * 0.20
    bg.paste(Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)), (PAGE_X0, PAGE_Y0))
    d = ImageDraw.Draw(bg)
    # spiral binding on the left edge
    for yy in range(PAGE_Y0 + 30, PAGE_Y1 - 20, 44):
        d.ellipse([PAGE_X0 + 18, yy - 7, PAGE_X0 + 32, yy + 7], fill=(60, 50, 44))
        d.arc([PAGE_X0 - 30, yy - 16, PAGE_X0 + 34, yy + 14], 150, 350, fill=(55, 55, 60), width=9)
        d.arc([PAGE_X0 - 30, yy - 17, PAGE_X0 + 34, yy + 12], 160, 330, fill=(190, 192, 200), width=3)
    bg.save(path)

# ---------- drawing a written item at progress p (0..1) ----------
_cid = [0]
def clip_reveal(x, y0, y1, w, p, inner):
    _cid[0] += 1; c = f"rv{_cid[0]}"
    return (f'<defs><clipPath id="{c}"><rect x="{x - 30}" y="{y0}" width="{30 + w * p + 6}" height="{y1 - y0}"/></clipPath></defs>'
            f'<g clip-path="url(#{c})">{inner}</g>')

def draw_item(it, p):
    if p <= 0:
        return ""
    k = it["k"]
    if k == "t":
        fam = "Kalam" if it["font"] == "Kalam" else "Caveat"
        fw = "bold" if it["bold"] or fam == "Caveat" else "normal"
        inner = (f'<text x="{it["x"]}" y="{it["y"]}" font-family="{fam}" font-weight="{fw}" font-size="{it["size"]}" '
                 f'fill="{it["color"]}">{esc(it["text"])}</text>')
        return clip_reveal(it["x"], it["y"] - it["size"] * 1.1, it["y"] + it["size"] * 0.5, it["w"], p, inner)
    if k == "h":
        x, y, s = it["x"], it["y"], it["size"]
        inner = (f'<circle cx="{x + 24}" cy="{y - s * 0.33}" r="27" fill="none" stroke="{it["color"]}" stroke-width="3.5"/>'
                 f'<text x="{x + 24}" y="{y - s * 0.33 + 13}" text-anchor="middle" font-family="Kalam" font-weight="bold" font-size="36" fill="{it["color"]}">{it["num"]}</text>'
                 f'<text x="{x + 70}" y="{y}" font-family="Kalam" font-weight="bold" font-size="{s}" fill="{it["color"]}">{esc(it["text"])}</text>')
        return clip_reveal(x, y - s * 1.2, y + s * 0.5, it["w"], p, inner)
    if k == "c":
        x, y, s = it["x"], it["y"], it["size"]
        mark = ""
        if it.get("hl"):
            hx, hw, hc = it["hl"]
            mark = f'<rect x="{hx:.1f}" y="{y - s * 0.95:.1f}" width="{hw:.1f}" height="{s * 1.15:.1f}" rx="5" fill="{hc}" opacity="0.8"/>'
        inner = (mark + f'<rect x="{x}" y="{y - s * 0.72}" width="26" height="26" fill="none" stroke="{RED}" stroke-width="3.2"/>'
                 f'<path d="M{x + 4} {y - s * 0.72 + 13} L{x + 11} {y - s * 0.72 + 21} L{x + 30} {y - s * 0.72 - 4}" fill="none" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
                 f'<text x="{x + 44}" y="{y}" font-family="Kalam" font-size="{s}" fill="{it["color"]}">{esc(it["text"])}</text>')
        return clip_reveal(x, y - s * 1.2, y + s * 0.5, it["w"], p, inner)
    if k == "u":
        x0, x1, y = it["x"], it["x1"], it["y"]
        pts = " ".join(f"{x0 + (x1 - x0) * i / 40:.1f},{y + 4 * math.sin(i * 0.9):.1f}" for i in range(41))
        inner = f'<polyline points="{pts}" fill="none" stroke="{it["color"]}" stroke-width="4" stroke-linecap="round"/>'
        return clip_reveal(x0, y - 20, y + 20, it["w"], p, inner)
    if k == "hl":
        return f'<rect x="{it["x"]}" y="{it["y"]}" width="{it["wd"] * p:.1f}" height="{it["ht"]}" fill="{it["color"]}" opacity="0.75" rx="4"/>'
    if k == "heart":
        x, y, s = it["x"], it["y"], it["s"]
        inner = (f'<path transform="translate({x},{y}) scale({s})" d="M30 50 C10 35 0 25 0 14 C0 4 8 -2 16 -2 C23 -2 28 3 30 8 '
                 f'C32 3 37 -2 44 -2 C52 -2 60 4 60 14 C60 25 50 35 30 50 Z" fill="{RED}" stroke="#8f1414" stroke-width="2"/>')
        return clip_reveal(x, y - 10, y + 60 * s, it["w"], p, inner)
    if k == "arrow":
        x0, y0, x1, y1 = it["x"], it["y"], it["x1"], it["y1"]
        xe, ye = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        a = math.atan2(y1 - y0, x1 - x0)
        head = ""
        if p > 0.95:
            hx1, hy1 = x1 - 16 * math.cos(a - 0.5), y1 - 16 * math.sin(a - 0.5)
            hx2, hy2 = x1 - 16 * math.cos(a + 0.5), y1 - 16 * math.sin(a + 0.5)
            head = f'<path d="M{hx1:.1f} {hy1:.1f} L{x1} {y1} L{hx2:.1f} {hy2:.1f}" fill="none" stroke="{it["color"]}" stroke-width="3.5" stroke-linecap="round"/>'
        return f'<path d="M{x0} {y0} L{xe:.1f} {ye:.1f}" stroke="{it["color"]}" stroke-width="3.5" stroke-linecap="round"/>' + head
    return ""

def pen_tip(it, p):
    """where the pen tip is while writing item `it` at progress p"""
    k = it["k"]
    if k == "arrow":
        return it["x"] + (it["x1"] - it["x"]) * p, it["y"] + (it["y1"] - it["y"]) * p
    if k == "hl":
        return it["x"] + it["wd"] * p, it["y"] + it["ht"] * 0.8
    if k == "heart":
        return it["x"] + 30 * it["s"], it["y"] + 20 * it["s"]
    base = it["y"] - (it.get("size", 30) * 0.25)
    wob = math.sin(p * 60) * it.get("size", 30) * 0.12
    return it["x"] + 30 + it["w"] * p, base + wob

def _smooth(pts, closed=True):
    """Catmull-Rom spline through pts -> SVG path data (organic, hand-drawn curves)"""
    P = list(pts); n = len(P)
    if closed:
        P = [P[-1]] + P + [P[0], P[1]]
    else:
        P = [P[0]] + P + [P[-1]]
    d = f"M{P[1][0]:.1f} {P[1][1]:.1f}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + (" Z" if closed else "")

# hand modelled on a classic pen-and-ink sketch of a right hand writing: pen tip at (0,0), pen rising to the
# upper right, index finger over the pen, thumb in front of it, the other fingers curled under, wrist and
# forearm leaving the frame at the lower right. White fill, black ink outline, cross-hatched shadows.
_HB = [(150, -98), (205, -112), (258, -95), (302, -55), (338, 5), (365, 80), (405, 180), (450, 330), (560, 1150), (330, 1180), (250, 420), (225, 230), (185, 150), (140, 112), (98, 80)]
_CURL1 = [(78, 40), (122, 34), (162, 58), (168, 95), (132, 110), (92, 96)]
_CURL2 = [(108, 88), (152, 92), (180, 122), (156, 146), (116, 132)]
_MID = [(26, 10), (70, 0), (112, 20), (118, 52), (82, 58), (40, 38)]
_THUMB = [(46, 6), (82, -6), (142, 10), (196, 42), (216, 84), (172, 96), (120, 64), (70, 38), (44, 24)]
_THNAIL = [(50, 8), (76, 2), (84, 18), (58, 24)]
_INDEX = [(28, -18), (60, -42), (106, -72), (162, -102), (190, -80), (142, -44), (96, -18), (54, 2), (30, -2)]
_INAIL = [(32, -16), (52, -30), (60, -16), (40, -6)]
_cnt = [0]
def _hatch(shape, x0, y0, x1, y1, step=9, ang=1.0, color="#1b1b1b", w=1.6, op=0.75):
    _cnt[0] += 1; c = f"hc{_cnt[0]}"
    lines = "".join(f'<path d="M{x:.0f} {y1} L{x + (y1 - y0) * ang:.0f} {y0}"/>' for x in range(int(x0 - (y1 - y0) * ang), int(x1), step))
    # fade the hatching in from the lit side (top-left) so it has no hard edge
    return (f'<defs><clipPath id="{c}"><path d="{_smooth(shape)}"/></clipPath>'
            f'<linearGradient id="{c}g" x1="{x0}" y1="{y0}" x2="{x0 + (x1 - x0) * 0.7}" y2="{y0 + (y1 - y0) * 0.7}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
            f'<mask id="{c}m" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="5000" height="5000"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#{c}g)"/></mask></defs>'
            f'<g clip-path="url(#{c})"><g mask="url(#{c}m)" stroke="{color}" stroke-width="{w}" opacity="{op}">{lines}</g></g>')

def hand(tx, ty, k=1.55):
    ink, skin = "#1b1b1b", "#fbf3ea"
    a = math.radians(-21)
    ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    L = 400
    def P(t, n): return ux * t + nx * n, uy * t + ny * n
    def poly(lst): return " ".join(f"{x:.1f},{y:.1f}" for x, y in (P(t, n) for t, n in lst))
    pen = (f'<polygon points="{poly([(0, 0), (30, -8), (30, 8)])}" fill="#e6e1d8" stroke="{ink}" stroke-width="3"/>'
           f'<polygon points="{poly([(30, -11), (L, -12), (L, 12), (30, 11)])}" fill="#d62424" stroke="{ink}" stroke-width="3.5"/>'
           f'<polygon points="{poly([(30, -11), (L, -12), (L, -5), (30, -5)])}" fill="#f36b6b"/>'
           f'<polygon points="{poly([(30, -11), (100, -12), (100, 12), (30, 11)])}" fill="#2a2a2a" stroke="{ink}" stroke-width="3"/>'
           f'<polygon points="{poly([(L - 130, -12), (L - 14, -12), (L - 14, -21), (L - 120, -21)])}" fill="#f6f6f6" stroke="{ink}" stroke-width="2.5"/>'
           f'<circle cx="0" cy="0" r="2.6" fill="{ink}"/>')
    def shape(p, fill=skin, sw=3.6): return f'<path d="{_smooth(p)}" fill="{fill}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'
    s = f'<path d="{_smooth([(x + 16, y + 22) for x, y in _HB])}" fill="#000" opacity="0.22"/>'
    s += shape(_HB)
    s += _hatch(_HB, 230, 30, 600, 1200, 9, 0.9)                 # shadow side of hand + forearm
    s += _hatch(_HB, 300, 140, 600, 1200, 9, -0.9, op=0.5)       # cross-hatch deeper shadow
    s += f'<path d="{_smooth([(170, -60), (215, -70), (262, -52)], False)}" fill="none" stroke="{ink}" stroke-width="2.2"/>'  # knuckle line
    s += f'<path d="{_smooth([(250, 230), (300, 205), (360, 200)], False)}" fill="none" stroke="{ink}" stroke-width="2"/>'     # wrist crease
    s += shape(_CURL2) + _hatch(_CURL2, 100, 100, 190, 150, 7, 0.8)
    s += shape(_CURL1) + _hatch(_CURL1, 120, 60, 175, 115, 7, 0.8)
    s += shape(_MID) + _hatch(_MID, 70, 25, 125, 60, 7, 0.8)
    s += pen
    s += shape(_THUMB) + _hatch(_THUMB, 120, 50, 220, 100, 7, 0.8)
    s += shape(_THNAIL, "#fffaf5", 2.2)
    s += shape(_INDEX) + _hatch(_INDEX, 110, -60, 195, -20, 7, 0.8, op=0.55)
    s += shape(_INAIL, "#fffaf5", 2.2)
    s += f'<path d="{_smooth([(98, -58), (104, -44), (100, -30)], False)}" fill="none" stroke="{ink}" stroke-width="2"/>'  # finger joint
    return f'<g transform="translate({tx:.1f},{ty:.1f}) scale({k})">{s}</g>'

HAND_PNG = [None]
HAND_OX, HAND_OY, HAND_W, HAND_H = 60, 260, 1000, 2150
HAND_ASSET = os.path.join(HERE, "assets", "hand.png")   # the user's own hand (photo cut-out) holding a red pen
HAND_ASSET_TIP = (171.6, 565.8)                          # pen tip position inside that image (px)
def prerender_hand(path):
    global HAND_OX, HAND_OY, HAND_W, HAND_H
    if os.path.exists(HAND_ASSET):
        HAND_OX, HAND_OY = HAND_ASSET_TIP
        HAND_W, HAND_H = Image.open(HAND_ASSET).size
        shutil.copy(HAND_ASSET, path)  # the SVG renderer only loads images from the frame's own folder
        HAND_PNG[0] = path
        return
    open(path[:-4] + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{HAND_W}" height="{HAND_H}">{hand(HAND_OX, HAND_OY)}</svg>')
    subprocess.run(["rsvg-convert", path[:-4] + ".svg", "-o", path], check=True)
    HAND_PNG[0] = path

def hook_box(text, y=990):
    lines = text.split("\n")
    fs = 50
    wmax = max(len(l) for l in lines) * fs * 0.53
    bw, bh = min(960, wmax + 70), 30 + len(lines) * fs * 1.18
    s = f'<rect x="{540 - bw / 2:.0f}" y="{y - bh / 2:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="18" fill="#0b0b0b" opacity="0.94"/>'
    for i, l in enumerate(lines):
        yy = y - bh / 2 + 15 + fs * 0.98 + i * fs * 1.18
        s += f'<text x="540" y="{yy:.0f}" text-anchor="middle" font-family="Inter" font-weight="bold" font-size="{fs}" fill="#ffffff">{esc(l)}</text>'
    return s

# ---------- timeline ----------
def schedule(page, durs):
    """-> list of (item, t_start, t_end) — items of a scene share its time, longer items get more of it"""
    out, t = [], 0.0
    for sc, d in zip(page, durs):
        items = sc["items"]
        tot = sum(max(40, it["w"]) for it in items) or 1
        usable = d * 0.86
        tt = t + d * 0.04
        for it in items:
            dd = usable * max(40, it["w"]) / tot
            out.append((it, tt, tt + dd)); tt += dd
        t += d
    return out

def frame_svg(sched, t, title, bgpath, show_hand=True):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{HGT}">'
    s += f'<image href="file://{bgpath}" x="0" y="0" width="{W}" height="{HGT}"/>'
    s += f'<text x="{PAGE_X1 - 40}" y="{PAGE_Y1 - 26}" text-anchor="end" font-family="Caveat" font-weight="bold" font-size="34" fill="{GREY}">{SIGN}</text>'
    # highlighters first (behind ink)
    tip = None
    for it, a, b in sched:
        p = 0 if t < a else 1 if t >= b else (t - a) / (b - a)
        if it["k"] == "hl":
            s += draw_item(it, p)
    for it, a, b in sched:
        p = 0 if t < a else 1 if t >= b else (t - a) / (b - a)
        if it["k"] != "hl":
            s += draw_item(it, p)
        if p > 0:
            tip = pen_tip(it, p)
            if p >= 1:  # resting: lift slightly off the end of what was just written
                tip = (tip[0] + 10, tip[1] + 18)
    if show_hand:
        if tip is None:
            tip = (620, 760)
        if HAND_PNG[0]:  # pre-rendered hand image (fast)
            s += f'<image href="file://{HAND_PNG[0]}" x="{tip[0] - HAND_OX:.1f}" y="{tip[1] - HAND_OY:.1f}" width="{HAND_W}" height="{HAND_H}"/>'
        else:
            s += hand(*tip)
    s += hook_box(title)
    return s + "</svg>"

# ---------- voice ----------
TTS = "/home/claude/tts"
GEMINI_MODEL = "gemini-3.8-flash-tts"
GEMINI_VOICE = "Charon"
GEMINI_STYLE = ("Warm, calm, encouraging dad explaining money to his teenage son at the kitchen table. "
                "Conversational, clear, natural pace, a little smile in the voice. Not salesy.")

def gemini_tts(text, voice=GEMINI_VOICE, style=GEMINI_STYLE):
    """returns (float32 mono array, sample_rate) or raises"""
    import urllib.request
    # The key is a Claude Code *network secret*: the environment's proxy adds the real key to requests to
    # generativelanguage.googleapis.com, so the variable may be empty or a placeholder here. Send whatever we have.
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "placeholder"
    body = {"contents": [{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": style}}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    part = d["candidates"][0]["content"]["parts"][0]
    inl = part.get("inlineData") or part.get("inline_data")
    raw = base64.b64decode(inl["data"])
    mime = inl.get("mimeType", inl.get("mime_type", ""))
    if raw[:4] == b"RIFF":
        with wave.open(io.BytesIO(raw)) as w:
            sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
            a = np.frombuffer(w.readframes(w.getnframes()), np.int16 if sw == 2 else np.int32).astype(np.float32)
            a = a.reshape(-1, ch).mean(1) / (32768.0 if sw == 2 else 2 ** 31)
    else:  # headerless 16-bit PCM (rate=NNNN in the mime type, default 24 kHz)
        sr = 24000
        for kv in mime.split(";"):
            if "rate=" in kv:
                sr = int(kv.split("=")[1])
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
    # trim leading/trailing silence
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        a = a[max(0, nz[0] - int(0.05 * sr)): nz[-1] + int(0.08 * sr)]
    return a, sr

def kokoro_tts(text, voice="am_michael", speed=1.05):
    from kokoro_onnx import Kokoro
    os.makedirs(TTS, exist_ok=True)
    for f, u in (("kokoro-v1.0.onnx", "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx"),
                 ("voices-v1.0.bin", "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin")):
        if not os.path.exists(f"{TTS}/{f}") or os.path.getsize(f"{TTS}/{f}") < 1e6:
            subprocess.run(["curl", "-sL", "-m", "600", "-o", f"{TTS}/{f}", u], check=True)
    global _KK
    try:
        _KK
    except NameError:
        _KK = Kokoro(f"{TTS}/kokoro-v1.0.onnx", f"{TTS}/voices-v1.0.bin")
    a, sr = _KK.create(text, voice=voice, speed=speed, lang="en-us")
    return np.asarray(a, np.float32), sr

_CB = [None]
CB_VOICE = os.path.join(HERE, "assets", "voice.wav")  # optional ~15 s sample of the user's voice to clone
def chatterbox_tts(text, exaggeration=0.45, cfg_weight=0.5):
    """Chatterbox (Resemble AI, MIT licence), local and free. Clones assets/voice.wav if present."""
    import torch
    from chatterbox.tts import ChatterboxTTS
    if _CB[0] is None:
        torch.set_num_threads(max(1, os.cpu_count() or 1))
        _CB[0] = ChatterboxTTS.from_pretrained(device="cpu")
    m = _CB[0]
    kw = dict(exaggeration=exaggeration, cfg_weight=cfg_weight)
    if os.path.exists(CB_VOICE):
        kw["audio_prompt_path"] = CB_VOICE
    w = m.generate(text, **kw)
    a = w.squeeze(0).cpu().numpy().astype(np.float32)
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        a = a[max(0, nz[0] - int(0.05 * m.sr)): nz[-1] + int(0.08 * m.sr)]
    return a, m.sr

VOICE_ENGINE = os.environ.get("NB_VOICE", "chatterbox")  # chatterbox | gemini | kokoro
def voice_lines(lines, prefer=None):
    prefer = prefer or VOICE_ENGINE
    if prefer == "chatterbox":
        try:
            def rs(a, sr):
                if sr == 24000: return a
                n = int(len(a) * 24000 / sr)
                return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
            import hashlib
            cache = os.path.join(TTS, "cb_cache"); os.makedirs(cache, exist_ok=True)
            out = []
            for l in lines:  # cache each line so re-renders of the same script skip the slow voice step
                p = os.path.join(cache, hashlib.md5((l + str(os.path.exists(CB_VOICE))).encode()).hexdigest() + ".npy")
                if os.path.exists(p):
                    out.append(np.load(p))
                else:
                    v = rs(*chatterbox_tts(l)); np.save(p, v); out.append(v)
            return out, "chatterbox" + (" (cloned voice)" if os.path.exists(CB_VOICE) else " (default voice)")
        except Exception as e:
            print("Chatterbox failed, trying Gemini then Kokoro:", repr(e)[:300])
            prefer = "gemini"
    return _voice_lines_gk(lines, prefer)

def _voice_lines_gk(lines, prefer="gemini"):
    """-> (list of arrays at 24 kHz, engine name). Uses Gemini for every line or, if any line fails, Kokoro for all."""
    def rs(a, sr):
        if sr == 24000:
            return a
        n = int(len(a) * 24000 / sr)
        return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    if prefer == "gemini":
        try:
            out = [rs(*gemini_tts(l)) for l in lines]
            return out, f"gemini ({GEMINI_MODEL}, voice {GEMINI_VOICE})"
        except Exception as e:
            print("Gemini TTS unavailable, falling back to Kokoro:", repr(e)[:300])
    return [rs(*kokoro_tts(l)) for l in lines], "kokoro (am_michael)"

# ---------- build ----------
def build(page, title, out_mp4, work, gap=0.5, fps=24):
    import soundfile as sf
    install_fonts()
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    auds, engine = voice_lines([sc["line"] for sc in page])
    durs, segs = [], []
    for i, a in enumerate(auds):
        d = round((len(a) / 24000 + (gap if i < len(auds) - 1 else 1.2)) * fps) / fps
        seg = np.zeros(int(round(d * 24000)), np.float32); seg[:len(a)] = a[:len(seg)]
        durs.append(d); segs.append(seg)
    a = np.concatenate(segs); a = a / (np.abs(a).max() + 1e-9) * 0.9
    sf.write(f"{work}/vo.wav", a, 24000)
    bg = f"{work}/bg.png"; make_background(bg)
    prerender_hand(f"{work}/hand.png")
    sched = schedule(page, durs)
    total = sum(durs); n = int(round(total * fps))
    # draw 12 times a second (hand-drawn feel), duplicate frames to 24 fps
    for u in range((n + 1) // 2):
        open(f"{work}/u{u:05d}.svg", "w").write(frame_svg(sched, u * 2 / fps, title, bg))
    subprocess.run(f"cd {work} && ls u*.svg | xargs -P 8 -I{{}} sh -c 'rsvg-convert -w {W} \"$1\" -o \"${{1%.svg}}.png\" && rm \"$1\"' _ {{}}", shell=True, check=True)
    for f in range(n):
        os.link(f"{work}/u{f // 2:05d}.png", f"{work}/f{f:05d}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", f"{work}/f%05d.png", "-i", f"{work}/vo.wav",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", out_mp4], check=True)
    print("seconds", round(total, 2), "voice:", engine, "->", out_mp4)
    return total, engine

def stills(page, title, outdir, times=None):
    """renders the finished page (and a mid-write frame) for review, without voice: assumes 4 s per scene"""
    install_fonts(); os.makedirs(outdir, exist_ok=True)
    bg = f"{outdir}/bg.png"; make_background(bg); prerender_hand(f"{outdir}/hand.png")
    durs = [4.0] * len(page); sched = schedule(page, durs)
    times = times or [1.5, sum(durs) * 0.45, sum(durs) - 0.01]
    for i, t in enumerate(times):
        p = f"{outdir}/st{i}.svg"; open(p, "w").write(frame_svg(sched, t, title, bg))
        subprocess.run(["rsvg-convert", "-w", "540", p, "-o", p[:-4] + ".png"], check=True)

# =====================================================================================================
# POINT MODE (how the reference creator actually films it): the page is already fully written when the
# video starts; the pen lies on the page under the hook box; then the hand picks it up and points at each
# part while the voice explains it; at the end the pen goes back down (so the Short loops).
# =====================================================================================================
def B(text, y, dot=GREEN, color=BLACK, size=32, x=170, hl=None, hlc="yellow"):
    """dot bullet (coloured dot + text)"""
    d = dict(k="b", text=text, x=x, y=y, size=size, color=color, dot=dot, w=34 + tw(text, size))
    if hl:
        i = text.index(hl)
        d["hl"] = (x + 34 + tw(text[:i], size) - 5, tw(hl, size) + 10, HLC.get(hlc, hlc))
    return d
def SEC(num, text, y, color, size=46, x=118):
    """section header in capitals with a circled number, in the section's colour, plus a red push-pin"""
    return dict(k="sec", num=str(num), text=text.upper(), x=x, y=y, size=size, color=color, w=70 + tw(text.upper(), size))
def NOTE(text, x, y, color=RED, size=28, arrow=True):
    return dict(k="note", text=text, x=x, y=y, size=size, color=color, arrow=arrow, w=(40 if arrow else 0) + tw(text, size))
def BIG(text, x, y, color="#f0782c", size=64):
    return dict(k="big", text=text, x=x, y=y, size=size, color=color, w=tw(text, size, "Kalam", True))
def BULB(x, y, s=1.0, color="#f0782c"):
    return dict(k="bulb", x=x, y=y, s=s, color=color, w=60)
def CHART(x, y, s=1.0):
    return dict(k="chart", x=x, y=y, s=s, w=120 * s)
def PIN(x, y):
    return dict(k="pin", x=x, y=y, w=30)

def draw_item2(it):
    k = it["k"]
    if k == "b":
        x, y, s = it["x"], it["y"], it["size"]
        mark = ""
        if it.get("hl"):
            hx, hw, hc = it["hl"]
            mark = f'<rect x="{hx:.1f}" y="{y - s * 0.92:.1f}" width="{hw:.1f}" height="{s * 1.12:.1f}" rx="5" fill="{hc}" opacity="0.8"/>'
        return (mark + f'<circle cx="{x + 10}" cy="{y - s * 0.3:.1f}" r="8.5" fill="{it["dot"]}"/>'
                f'<text x="{x + 34}" y="{y}" font-family="Kalam" font-size="{s}" fill="{it["color"]}">{esc(it["text"])}</text>')
    if k == "sec":
        x, y, s, c = it["x"], it["y"], it["size"], it["color"]
        wtx = tw(it["text"], s) + 1.2 * len(it["text"])  # letter-spacing=2
        return (f'<circle cx="{x + 24}" cy="{y - s * 0.33:.1f}" r="25" fill="none" stroke="{c}" stroke-width="3"/>'
                f'<text x="{x + 24}" y="{y - s * 0.33 + 12:.1f}" text-anchor="middle" font-family="Kalam" font-size="34" fill="{c}">{it["num"]}</text>'
                f'<text x="{x + 64}" y="{y}" font-family="Kalam" font-size="{s}" letter-spacing="2" fill="{c}">{esc(it["text"])}</text>'
                + draw_item2(PIN(x + 64 + wtx + 52, y - s * 0.55)))
    if k == "note":
        x, y, s = it["x"], it["y"], it["size"]
        arr = ""
        if it["arrow"]:
            arr = (f'<path d="M{x} {y - s * 0.3:.1f} L{x + 30} {y - s * 0.3:.1f} M{x + 22} {y - s * 0.3 - 7:.1f} L{x + 31} {y - s * 0.3:.1f} L{x + 22} {y - s * 0.3 + 7:.1f}" '
                   f'fill="none" stroke="{it["color"]}" stroke-width="3" stroke-linecap="round"/>')
        return arr + f'<text x="{x + (40 if it["arrow"] else 0)}" y="{y}" font-family="Kalam" font-size="{s}" fill="{it["color"]}">{esc(it["text"])}</text>'
    if k == "big":
        return (f'<text x="{it["x"]}" y="{it["y"]}" font-family="Kalam" font-weight="bold" font-size="{it["size"]}" fill="{it["color"]}" '
                f'stroke="#a8401a" stroke-width="1.5">{esc(it["text"])}</text>')
    if k == "bulb":
        x, y, s, c = it["x"], it["y"], it["s"], it["color"]
        rays = "".join(f'<path d="M{x + math.cos(a) * 30 * s:.1f} {y + math.sin(a) * 30 * s:.1f} L{x + math.cos(a) * 42 * s:.1f} {y + math.sin(a) * 42 * s:.1f}" stroke="{c}" stroke-width="3.5" stroke-linecap="round"/>'
                       for a in [math.radians(d) for d in (-160, -120, -90, -60, -20)])
        return (rays + f'<circle cx="{x}" cy="{y}" r="{19 * s}" fill="{c}" stroke="#a8401a" stroke-width="2"/>'
                f'<rect x="{x - 8 * s}" y="{y + 17 * s}" width="{16 * s}" height="{11 * s}" fill="#8a8a8a" stroke="#555" stroke-width="1.5"/>')
    if k == "chart":
        x, y, s = it["x"], it["y"], it["s"]
        return (f'<path d="M{x} {y - 90 * s} L{x} {y} L{x + 120 * s} {y}" fill="none" stroke="{BLACK}" stroke-width="3"/>'
                f'<path d="M{x + 6} {y - 10 * s} C{x + 50 * s} {y - 14 * s} {x + 70 * s} {y - 40 * s} {x + 112 * s} {y - 84 * s}" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linecap="round"/>'
                f'<path d="M{x + 98 * s} {y - 82 * s} L{x + 113 * s} {y - 86 * s} L{x + 110 * s} {y - 70 * s}" fill="none" stroke="{GREEN}" stroke-width="4" stroke-linecap="round"/>')
    if k == "pin":
        x, y = it["x"], it["y"]
        return (f'<g transform="translate({x},{y}) rotate(35)"><path d="M0 4 L0 26" stroke="#666" stroke-width="3"/>'
                f'<ellipse cx="0" cy="0" rx="14" ry="6" fill="#d62a2a" stroke="#8f1414" stroke-width="1.5"/>'
                f'<rect x="-7" y="-20" width="14" height="18" rx="3" fill="#e84a4a" stroke="#8f1414" stroke-width="1.5"/>'
                f'<ellipse cx="0" cy="-20" rx="12" ry="5" fill="#f06a6a" stroke="#8f1414" stroke-width="1.5"/></g>')
    return draw_item(it, 1.0)

def point_target(it):
    """where the pen points for an item: just under the start of the words"""
    k = it["k"]
    if k in ("b", "sec", "note", "t", "c", "h", "big"):
        return it["x"] + 40 + min(it["w"] * 0.2, 90), it["y"] + 12, it["w"]
    return it["x"] + 10, it["y"] + 20, 40

def render_page(page, bg, out_png):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HGT}"><image href="file://{bg}" x="0" y="0" width="{W}" height="{HGT}"/>'
    s += f'<text x="{PAGE_X1 - 40}" y="{PAGE_Y1 - 26}" text-anchor="end" font-family="Caveat" font-weight="bold" font-size="34" fill="{GREY}">{SIGN}</text>'
    items = [it for sc in page for it in sc["items"]]
    for it in items:
        if it["k"] == "hl":
            s += draw_item(it, 1.0)
    for it in items:
        if it["k"] != "hl":
            s += draw_item2(it)
    open(out_png[:-4] + ".svg", "w").write(s + "</svg>")
    subprocess.run(["rsvg-convert", out_png[:-4] + ".svg", "-o", out_png], check=True)

def render_overlay(svg_inner, out_png):
    open(out_png[:-4] + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HGT}">{svg_inner}</svg>')
    subprocess.run(["rsvg-convert", out_png[:-4] + ".svg", "-o", out_png], check=True)

def lying_pen(x0=300, y0=640, x1=760, y1=560):
    """the red pen lying on the page (with a soft shadow)"""
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    def g(fill, dx=0, dy=0, op=1.0):
        return (f'<g transform="translate({x0 + dx},{y0 + dy}) rotate({math.degrees(a):.2f})" opacity="{op}">'
                f'<polygon points="0,0 34,-9 34,9" fill="{fill or "#dcd6cc"}" stroke="#333" stroke-width="2"/>'
                f'<rect x="34" y="-11" width="70" height="22" fill="{fill or "#2b2b2b"}"/>'
                f'<rect x="104" y="-12" width="{L - 104}" height="24" rx="3" fill="{fill or "#d62424"}" stroke="{fill or "#7a0f0f"}" stroke-width="2"/>'
                + ('' if fill else f'<rect x="104" y="-9" width="{L - 104}" height="6" fill="#f36b6b"/>'
                   f'<rect x="{L - 120}" y="-20" width="100" height="9" rx="3" fill="#f2f2f2" stroke="#999" stroke-width="1.5"/>')
                + '</g>')
    return (f'<defs><filter id="pb"><feGaussianBlur stdDeviation="5"/></filter></defs>'
            f'<g filter="url(#pb)">{g("#000", 10, 14, 0.35)}</g>' + g(None))

def point_path(page, durs, t_hand_in=0.6, t_hand_out=0.8):
    """-> function t -> pen tip (x, y) or None (hand away). Scene 0 = hook (no hand). Hand visits each item of a
    scene in order, gliding 0.35 s between targets and slowly following the words while hovering."""
    keys = []  # (t_start, t_end, x, y, w)
    t = durs[0]
    for sc, d in zip(page[1:], durs[1:]):
        items = [it for it in sc["items"] if it["k"] not in ("hl", "u", "pin")]
        if not items:
            t += d; continue
        tot = sum(max(60, it["w"]) for it in items)
        tt = t
        for it in items:
            dd = d * max(60, it["w"]) / tot
            x, y, w = point_target(it)
            keys.append((tt, tt + dd, x, y, w)); tt += dd
        t += d
    total = sum(durs)
    off = (1150, 2050)
    def ease(u): return u * u * (3 - 2 * u)
    def f(t):
        if t < durs[0] or not keys:
            return None
        if t > total - t_hand_out:
            u = min(1, (t - (total - t_hand_out)) / t_hand_out)
            x, y = f(total - t_hand_out - 1e-3)
            return (x + (off[0] - x) * ease(u), y + (off[1] - y) * ease(u)) if u < 1 else None
        prev = off
        for i, (a, b, x, y, w) in enumerate(keys):
            if t < b or i == len(keys) - 1:
                glide = t_hand_in if i == 0 else 0.35
                u = min(1, max(0, (t - a) / glide))
                drift = min(w * 0.45, 260) * max(0, min(1, (t - a - glide) / max(0.1, b - a - glide)))
                tx, ty = x + drift, y + 4 * math.sin(t * 2.3)
                return prev[0] + (tx - prev[0]) * ease(u), prev[1] + (ty - prev[1]) * ease(u)
            prev = (x + min(w * 0.45, 260), y)
        return None
    return f

def build_point(page, title, out_mp4, work, gap=0.45, fps=24):
    """page[0] = the hook line (pen lying on the page, hook box shown); page[1:] = the explanation scenes"""
    import soundfile as sf
    install_fonts()
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    auds, engine = voice_lines([sc["line"] for sc in page])
    durs, segs = [], []
    for i, a in enumerate(auds):
        d = round((len(a) / 24000 + (gap if i < len(auds) - 1 else 1.0)) * fps) / fps
        seg = np.zeros(int(round(d * 24000)), np.float32); seg[:len(a)] = a[:len(seg)]
        durs.append(d); segs.append(seg)
    a = np.concatenate(segs); a = a / (np.abs(a).max() + 1e-9) * 0.9
    sf.write(f"{work}/vo.wav", a, 24000)
    bg = f"{work}/bg.png"; make_background(bg)
    prerender_hand(f"{work}/hand.png")
    render_page(page, bg, f"{work}/page.png")
    render_overlay(hook_box(title), f"{work}/hook.png")
    render_overlay(lying_pen(), f"{work}/pen.png")
    PAGEI = Image.open(f"{work}/page.png").convert("RGBA")
    HOOK = Image.open(f"{work}/hook.png").convert("RGBA")
    PEN = Image.open(f"{work}/pen.png").convert("RGBA")
    HANDI = Image.open(HAND_PNG[0]).convert("RGBA")
    tipf = point_path(page, durs)
    total = sum(durs); n = int(round(total * fps))
    for u in range((n + 1) // 2):
        t = u * 2 / fps
        fr = PAGEI.copy()
        tip = tipf(t)
        if tip is None:
            fr.alpha_composite(PEN)
        else:
            _paste_any(fr, HANDI, tip)
        if t < durs[0]:
            fr.alpha_composite(HOOK)
        fr.convert("RGB").save(f"{work}/u{u:05d}.png", compress_level=1)
    for f in range(n):
        os.link(f"{work}/u{f // 2:05d}.png", f"{work}/f{f:05d}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", f"{work}/f%05d.png", "-i", f"{work}/vo.wav",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", out_mp4], check=True)
    print("seconds", round(total, 2), "voice:", engine, "->", out_mp4)
    return total, engine

def _paste_any(fr, im, tip):
    """alpha-composite im so that its pen tip lands on tip, even when part of it falls off the top/left edge"""
    x, y = int(round(tip[0] - HAND_OX)), int(round(tip[1] - HAND_OY))
    cx, cy = max(0, -x), max(0, -y)
    fr.alpha_composite(im.crop((cx, cy, im.size[0], im.size[1])), (x + cx, y + cy))

def stills_point(page, title, outdir, n=4):
    install_fonts(); os.makedirs(outdir, exist_ok=True)
    bg = f"{outdir}/bg.png"; make_background(bg); prerender_hand(f"{outdir}/hand.png")
    render_page(page, bg, f"{outdir}/page.png")
    render_overlay(hook_box(title), f"{outdir}/hook.png"); render_overlay(lying_pen(), f"{outdir}/pen.png")
    PAGEI = Image.open(f"{outdir}/page.png").convert("RGBA")
    a = PAGEI.copy(); a.alpha_composite(Image.open(f"{outdir}/pen.png").convert("RGBA")); a.alpha_composite(Image.open(f"{outdir}/hook.png").convert("RGBA"))
    a.convert("RGB").resize((540, 960)).save(f"{outdir}/st0.png")
    durs = [3.0] + [6.0] * (len(page) - 1); tipf = point_path(page, durs); HANDI = Image.open(HAND_PNG[0]).convert("RGBA")
    for i, t in enumerate([5.0, 14.0, 26.0][:n - 1], 1):
        fr = PAGEI.copy(); _paste_any(fr, HANDI, tipf(t)); fr.convert("RGB").resize((540, 960)).save(f"{outdir}/st{i}.png")

# =====================================================================================================
# POINT MODE v2 (cinematic): Blender-rendered desk + notebook (assets/bg_blender.png, rendered once by
# blender/scene.py), ink lit by the same light (assets/lightmap.png), the user's real hand with a moving soft
# shadow that grows when the hand lifts, tilt as it reaches across, a pen tap on landing, motion blur on fast
# moves, a slight handheld camera drift, 24 fps.
# =====================================================================================================
ASSETS = os.path.join(HERE, "assets")
HAND_BODY = os.path.join(ASSETS, "hand_body.png")
HAND_BODY_TIP = (171.6, 565.8)

def render_page_lit(page, out_png):
    """ink on transparent -> multiplied by the Blender light map -> over the Blender background"""
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HGT}">'
    s += f'<text x="{PAGE_X1 - 40}" y="{PAGE_Y1 - 26}" text-anchor="end" font-family="Caveat" font-weight="bold" font-size="34" fill="{GREY}">{SIGN}</text>'
    items = [it for sc in page for it in sc["items"]]
    for it in items:
        if it["k"] == "hl":
            s += draw_item(it, 1.0)
    for it in items:
        if it["k"] != "hl":
            s += draw_item2(it)
    open(out_png[:-4] + "_ink.svg", "w").write(s + "</svg>")
    subprocess.run(["rsvg-convert", out_png[:-4] + "_ink.svg", "-o", out_png[:-4] + "_ink.png"], check=True)
    ink = np.asarray(Image.open(out_png[:-4] + "_ink.png").convert("RGBA")).astype(np.float32) / 255
    bg = np.asarray(Image.open(os.path.join(ASSETS, "bg_blender.png")).convert("RGB")).astype(np.float32) / 255
    lm = np.asarray(Image.open(os.path.join(ASSETS, "lightmap.png")).convert("RGB")).astype(np.float32) / 255
    ref = np.percentile(lm[PAGE_Y0:PAGE_Y1, PAGE_X0:PAGE_X1], 97, axis=(0, 1))
    light = np.clip(lm / ref, 0, 1.05)
    a = ink[..., 3:4]
    # ink behaves like a dye on paper: paper colour x ink colour
    out = bg * (1 - a) + (bg * ink[..., :3] * 1.02) * a
    out = out * 0 + out  # (bg already carries the light)
    Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8)).save(out_png)

_HC = {}
def hand_variant(angle):
    """rotated hand (about the pen tip) + its blurred shadow mask, cached by whole degrees"""
    k = int(round(angle))
    if k not in _HC:
        from PIL import ImageFilter
        im = Image.open(HAND_BODY).convert("RGBA")
        r = im.rotate(k, resample=Image.BICUBIC, center=HAND_BODY_TIP)
        sh = r.split()[3].filter(ImageFilter.GaussianBlur(16))
        _HC[k] = (r, sh)
    return _HC[k]

def _comp_hand(fr, tip, angle, lift):
    """composite shadow then hand so that the pen tip lands on tip"""
    r, sh = hand_variant(angle)
    ox, oy = HAND_BODY_TIP
    # shadow: further away and fainter when the hand is lifted
    dx, dy = 16 + 34 * lift, 22 + 46 * lift
    op = 0.40 - 0.14 * lift
    shadow = Image.new("RGBA", r.size, (20, 12, 6, 0)); shadow.putalpha(sh.point(lambda v: int(v * op)))
    _paste_any_xy(fr, shadow, tip[0] - ox + dx, tip[1] - oy + dy)
    _paste_any_xy(fr, r, tip[0] - ox, tip[1] - oy)

def _paste_any_xy(fr, im, x, y):
    x, y = int(round(x)), int(round(y))
    cx, cy = max(0, -x), max(0, -y)
    if cx >= im.size[0] or cy >= im.size[1] or x + cx >= fr.size[0] or y + cy >= fr.size[1]:
        return
    fr.alpha_composite(im.crop((cx, cy, min(im.size[0], fr.size[0] - x), min(im.size[1], fr.size[1] - y))), (x + cx, y + cy))

def camera(fr, t):
    """slight handheld drift: slow zoom breathing + tiny pan/roll"""
    s = 1.03 + 0.006 * math.sin(t * 0.37)
    ang = math.radians(0.18 * math.sin(t * 0.21 + 0.5))
    dx, dy = 7 * math.sin(t * 0.23), 6 * math.sin(t * 0.31 + 1.0)
    cx, cy = W / 2, HGT / 2
    ca, sa = math.cos(ang) / s, math.sin(ang) / s
    # inverse map output -> input
    a, b = ca, sa; d, e = -sa, ca
    c = cx - a * (cx + dx) - b * (cy + dy); f = cy - d * (cx + dx) - e * (cy + dy)
    return fr.transform(fr.size, Image.AFFINE, (a, b, c, d, e, f), resample=Image.BILINEAR)

def _frame_v2(args):
    t, fps, work, durs_total, hook_until = args
    G = _FRAME_G
    fr = G["page"].copy()
    tip = G["tipf"](t)
    if tip is None:
        fr.alpha_composite(G["pen"])
    else:
        dt = 1 / fps
        p0, p1 = G["tipf"](max(0, t - dt)) or tip, G["tipf"](t + dt) or tip
        speed = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / (2 * dt)
        lift = min(1.0, speed / 900.0)
        angle = -3 + (tip[0] - 540) / 540 * 5 + 2.5 * lift
        if speed > 500:  # motion blur: average 3 sub-frame positions
            acc = None
            for q in (-0.33, 0.0, 0.33):
                tq = G["tipf"](t + q * dt) or tip
                f2 = G["page"].copy(); _comp_hand(f2, tq, angle, lift)
                arr = np.asarray(f2.convert("RGB"), np.float32)
                acc = arr if acc is None else acc + arr
            fr = Image.fromarray((acc / 3).astype(np.uint8)).convert("RGBA")
        else:
            _comp_hand(fr, tip, angle, lift)
    if t < hook_until:
        fr.alpha_composite(G["hook"])
    out = camera(fr.convert("RGB"), t)
    i = int(round(t * fps))
    out.save(f"{work}/f{i:05d}.png", compress_level=1)
    return i

_FRAME_G = {}
def point_path_tap(page, durs):
    base = point_path(page, durs)
    # landing times: when a glide finishes, give a small quick tap (pen dips ~6 px)
    lands = []
    t = durs[0]
    for sc, d in zip(page[1:], durs[1:]):
        items = [it for it in sc["items"] if it["k"] not in ("hl", "u", "pin")]
        tot = sum(max(60, it["w"]) for it in items) or 1
        tt = t
        for i, it in enumerate(items):
            lands.append(tt + (0.6 if not lands else 0.35)); tt += d * max(60, it["w"]) / tot
        t += d
    def f(t):
        p = base(t)
        if p is None:
            return None
        for L in lands:
            if 0 <= t - L < 0.22:
                return p[0], p[1] + 6 * math.sin(math.pi * (t - L) / 0.22)
        return p
    return f

def build_point2(page, title, out_mp4, work, gap=0.45, fps=24):
    import soundfile as sf
    from multiprocessing import Pool
    install_fonts()
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    auds, engine = voice_lines([sc["line"] for sc in page])
    durs, segs = [], []
    for i, a in enumerate(auds):
        d = round((len(a) / 24000 + (gap if i < len(auds) - 1 else 1.0)) * fps) / fps
        seg = np.zeros(int(round(d * 24000)), np.float32); seg[:len(a)] = a[:len(seg)]
        durs.append(d); segs.append(seg)
    a = np.concatenate(segs); a = a / (np.abs(a).max() + 1e-9) * 0.9
    sf.write(f"{work}/vo.wav", a, 24000)
    render_page_lit(page, f"{work}/page.png")
    render_overlay(hook_box(title), f"{work}/hook.png")
    render_overlay(lying_pen(), f"{work}/pen.png")
    _FRAME_G.update(page=Image.open(f"{work}/page.png").convert("RGBA"), hook=Image.open(f"{work}/hook.png").convert("RGBA"),
                    pen=Image.open(f"{work}/pen.png").convert("RGBA"), tipf=point_path_tap(page, durs))
    for k in range(-9, 10):
        hand_variant(k)  # warm the cache before forking
    total = sum(durs); n = int(round(total * fps))
    with Pool(max(1, os.cpu_count() or 1)) as pool:
        for _ in pool.imap_unordered(_frame_v2, [(i / fps, fps, work, total, durs[0]) for i in range(n)], chunksize=8):
            pass
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", f"{work}/f%05d.png", "-i", f"{work}/vo.wav",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", out_mp4], check=True)
    print("seconds", round(total, 2), "voice:", engine, "->", out_mp4)
    return total, engine

def stills_point2(page, title, outdir, times=(1.0, 6.0, 15.0, 28.0)):
    install_fonts(); os.makedirs(outdir, exist_ok=True)
    render_page_lit(page, f"{outdir}/page.png"); render_overlay(hook_box(title), f"{outdir}/hook.png"); render_overlay(lying_pen(), f"{outdir}/pen.png")
    durs = [3.0] + [6.0] * (len(page) - 1)
    _FRAME_G.update(page=Image.open(f"{outdir}/page.png").convert("RGBA"), hook=Image.open(f"{outdir}/hook.png").convert("RGBA"),
                    pen=Image.open(f"{outdir}/pen.png").convert("RGBA"), tipf=point_path_tap(page, durs))
    for i, t in enumerate(times):
        _frame_v2((t, 24, outdir, sum(durs), durs[0]))
        os.replace(f"{outdir}/f{int(round(t * 24)):05d}.png", f"{outdir}/v{i}.png")

# =====================================================================================================
# ARTICULATED ARM: the hand (real photo, assets/hand_part.png) pivots at the wrist; the forearm (sleeve) is drawn
# every frame from the wrist to a fixed elbow off-screen bottom-right, so the arm swings and bends like a real one
# instead of a picture sliding around. Built by assets/make_arm_parts.py.
# =====================================================================================================
HAND_PART = os.path.join(ASSETS, "hand_part.png")
HP_TIP, HP_WRIST, WRIST_W = (216.6, 565.8), (641.7, 981.0), 231.3
ELBOW = (1230.0, 2330.0)
_HP = {}
def _hp_variant(a):
    k = round(a * 2) / 2
    if k not in _HP:
        from PIL import ImageFilter
        im = Image.open(HAND_PART).convert("RGBA")
        r = im.rotate(k, resample=Image.BICUBIC, center=HP_TIP)
        sh = r.split()[3].filter(ImageFilter.GaussianBlur(16))
        _HP[k] = (r, sh)
    return _HP[k]

def _rot(v, a_deg):
    """rotate a y-down vector by a_deg counter-clockwise (as seen on screen), like PIL.Image.rotate"""
    a = math.radians(a_deg); x, y = v
    return (x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a))

def _vis_angle(dx, dy):
    return math.degrees(math.atan2(-dy, dx))

def arm_pose(tip, t, lift):
    """-> (hand_angle, wrist_xy, elbow_xy)"""
    E = (ELBOW[0] + 14 * math.sin(t * 0.47), ELBOW[1] + 10 * math.sin(t * 0.39 + 0.7))
    v0 = (HP_WRIST[0] - HP_TIP[0], HP_WRIST[1] - HP_TIP[1])
    # rest: forearm angle when the tip is mid-page and the hand is unrotated
    T0 = (560.0, 820.0)
    W0 = (T0[0] + v0[0], T0[1] + v0[1]); psi0 = _vis_angle(E[0] - W0[0], E[1] - W0[1])
    a = 0.0
    for _ in range(4):
        rv = _rot(v0, a); Wr = (tip[0] + rv[0], tip[1] + rv[1])
        psi = _vis_angle(E[0] - Wr[0], E[1] - Wr[1])
        a = 0.62 * (psi - psi0) + 1.1 * math.sin(t * 2.1) * (1 - lift) + 3.0 * lift
    rv = _rot(v0, a)
    return a, (tip[0] + rv[0], tip[1] + rv[1]), E

def sleeve_layer(Wp, E):
    """RGBA crop + offset of a shaded sweater sleeve from the wrist Wp to past the elbow E (cuff at the wrist)"""
    dx, dy = E[0] - Wp[0], E[1] - Wp[1]; L = math.hypot(dx, dy) + 400
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy); nx, ny = -uy, ux
    hw0 = WRIST_W / 2 + 17
    ends = [(Wp[0] + nx * s * (hw0 + 10), Wp[1] + ny * s * (hw0 + 10)) for s in (-1, 1)] + \
           [(Wp[0] + ux * L + nx * s * (hw0 + 0.05 * L + 10), Wp[1] + uy * L + ny * s * (hw0 + 0.05 * L + 10)) for s in (-1, 1)]
    x0 = int(max(0, min(p[0] for p in ends))); x1 = int(min(W, max(p[0] for p in ends)) + 1)
    y0 = int(max(0, min(p[1] for p in ends))); y1 = int(min(HGT, max(p[1] for p in ends)) + 1)
    if x1 <= x0 or y1 <= y0:
        return None, 0, 0
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    rx, ry = xx - Wp[0], yy - Wp[1]
    s = rx * ux + ry * uy            # along the forearm
    q = rx * nx + ry * ny            # across
    hw = hw0 + 0.05 * np.clip(s, 0, None)
    tt = q / hw
    top = 8 * tt ** 2
    inside = (np.abs(tt) < 1) & (s >= top)
    shade = 0.62 + 0.38 * np.sqrt(np.clip(1 - tt ** 2, 0, 1))
    cuff = s < 52
    col = np.where(cuff[..., None], np.array([236, 236, 232], np.float32), np.array([34, 86, 62], np.float32)) * shade[..., None]
    col[((q % 7) < 1.5) & cuff] *= 0.88
    for f0 in (260, 520, 900):
        col *= (1 - np.exp(-((s - f0 - 30 * tt) / 18) ** 2) * 0.10)[..., None]
    edge = np.clip((1 - np.abs(tt)) * hw / 2.5, 0, 1) * np.clip((s - top) / 1.5, 0, 1)
    rgba = np.dstack([np.clip(col, 0, 255), np.where(inside, edge * 255, 0)]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA"), x0, y0

def _comp_arm(fr, tip, lift, t):
    from PIL import ImageFilter
    a, Wp, E = arm_pose(tip, t, lift)
    r, hsh = _hp_variant(a)
    sl, sx, sy = sleeve_layer(Wp, E)
    dx, dy = 16 + 34 * lift, 22 + 46 * lift
    op = 0.40 - 0.14 * lift
    # shadows first
    if sl is not None:
        small = sl.split()[3].resize((max(1, sl.size[0] // 4), max(1, sl.size[1] // 4))).filter(ImageFilter.GaussianBlur(4)).resize(sl.size)
        s_img = Image.new("RGBA", sl.size, (20, 12, 6, 0)); s_img.putalpha(small.point(lambda v: int(v * op)))
        _paste_any_xy(fr, s_img, sx + dx, sy + dy)
    h_img = Image.new("RGBA", r.size, (20, 12, 6, 0)); h_img.putalpha(hsh.point(lambda v: int(v * op)))
    _paste_any_xy(fr, h_img, tip[0] - HP_TIP[0] + dx, tip[1] - HP_TIP[1] + dy)
    # hand, then the sleeve over the wrist
    _paste_any_xy(fr, r, tip[0] - HP_TIP[0], tip[1] - HP_TIP[1])
    if sl is not None:
        fr.alpha_composite(sl, (sx, sy))

USE_ARM = os.path.exists(HAND_PART)
_old_comp_hand = _comp_hand
def _comp_hand(fr, tip, angle, lift, t=None):
    if USE_ARM:
        return _comp_arm(fr, tip, lift, _CUR_T[0] if t is None else t)
    return _old_comp_hand(fr, tip, angle, lift)
_CUR_T = [0.0]
_old_frame_v2 = _frame_v2
def _frame_v2(args):
    _CUR_T[0] = args[0]
    return _old_frame_v2(args)
