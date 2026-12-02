import math, os, re, subprocess, sys
sys.path.insert(0, "/home/claude")
import sheet  # reuse Brerjak parts (writes the sheet svg as a side effect; harmless)
from sheet import EAR_L, EAR_R_BENT, EAR_R_UP, HEAD, face, FUR

W, H, FPS = 1080, 1920, 24
BEAT = 0.55
SHOT = 2 * BEAT          # 1.1 s per shot
N_SHOTS = 10
DUR = SHOT * N_SHOTS     # 11 s
OUT = "/home/claude/short/frames"
os.makedirs(OUT, exist_ok=True)

STROKE = 'stroke="#111" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

# ---------- bodies ----------
SUIT = sheet.BODY
HOODIE = ('<path d="M-160 230 C-150 165 -110 125 -55 112 L55 112 C110 125 150 165 160 230 Z" fill="#8d97a6"/>'
          '<path d="M100 135 C130 160 150 195 160 230 L105 230 C110 200 110 165 100 135 Z" fill="#6f7888" stroke="none"/>'
          '<path d="M-70 108 C-60 160 60 160 70 108" fill="#7a8494"/>'
          '<path d="M-22 150 L-26 215 M22 150 L26 215" stroke-width="4"/>')
ROBE = ('<path d="M-160 230 C-150 165 -110 125 -55 112 L55 112 C110 125 150 165 160 230 Z" fill="#7b3fa0"/>'
        '<path d="M-55 112 L0 230 L55 112" fill="none" stroke="#f2c230" stroke-width="10"/>'
        '<path d="M-48 113 L0 200 L48 113 Z" fill="#ece7de"/>')
CROWN = ('<path d="M-70 -130 L-80 -200 L-40 -165 L0 -215 L40 -165 L80 -200 L70 -130 Z" fill="#f2c230"/>'
         '<circle cx="0" cy="-160" r="10" fill="#e5484d"/><circle cx="-45" cy="-150" r="7" fill="#3fa7e5"/><circle cx="45" cy="-150" r="7" fill="#3fa7e5"/>')

def rabbit(kind, x, y, sc, body=SUIT, ears_up=False, rot=0, extra=""):
    ear_r = EAR_R_UP if ears_up else EAR_R_BENT
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" {STROKE}>'
            + EAR_L + ear_r + body + HEAD + face(kind) + extra + '</g>')

# Terry from the lineup drawing
lineup = open("/home/claude/lineup.svg").read()
m = re.search(r'<!-- ============ 2\. SLOW TERRY.*?-->\s*<g transform="translate\(600,0\)">(.*?)</g>\s*<!-- ============ 3\.', lineup, re.S)
TERRY_INNER = m.group(1)
TERRY_SHADES = ('<path d="M-70 588 L70 588" stroke-width="7"/><rect x="-66" y="575" width="58" height="34" rx="10" fill="#141414"/>'
                '<rect x="8" y="575" width="58" height="34" rx="10" fill="#141414"/>')
def terry(x, y, sc, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc}) translate(0,-720)" {STROKE}>'
            + TERRY_INNER + TERRY_SHADES + '</g>')

# ---------- backgrounds ----------
def sky(top="#43bde8", bottom="#f6dfae"):
    clouds = ''.join(
        f'<g transform="translate({cx},{cy})"><ellipse cx="0" cy="14" rx="170" ry="34" fill="#a8d9ee"/>'
        f'<ellipse cx="-60" cy="-4" rx="80" ry="36" fill="#fff"/><ellipse cx="40" cy="-18" rx="85" ry="42" fill="#fff"/></g>'
        for cx, cy in [(200, 420), (860, 300), (900, 760), (160, 900)])
    return (f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/>' + clouds)

def burrow(tint=None):
    s = (f'<rect width="{W}" height="{H}" fill="#6b4a2f"/>'
         f'<rect y="1500" width="{W}" height="420" fill="#4a3220"/>'
         '<circle cx="180" cy="420" r="70" fill="#5a3d26"/><circle cx="900" cy="640" r="50" fill="#5a3d26"/>'
         f'<g {STROKE}><path d="M100 1700 L20 1600 L420 1600 L500 1700 Z" fill="#d9ad6c"/>'
         '<path d="M980 1700 L1060 1600 L660 1600 L580 1700 Z" fill="#b98a4c"/></g>')
    if tint: s += f'<rect width="{W}" height="{H}" fill="{tint}"/>'
    return s

BOX_FRONT = (f'<g {STROKE}><path d="M100 1700 L980 1700 L980 1940 L100 1940 Z" fill="#c79a5b"/>'
             '<text x="540" y="1850" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="72" fill="#8a6234" stroke="none">FRAGILE</text></g>')
def Y(sc): return 1940 - 230 * sc

def caption(text, y=300, size=78):
    return (f'<text x="540" y="{y}" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" '
            f'font-size="{size}" fill="#fff" stroke="#111" stroke-width="12" paint-order="stroke" stroke-linejoin="round">{text}</text>')

def phone(x, y, sc, screen):
    return (f'<g transform="translate({x},{y}) scale({sc})" {STROKE}><rect x="-110" y="-200" width="220" height="400" rx="30" fill="#2b2f3a"/>'
            f'<rect x="-94" y="-176" width="188" height="352" rx="14" fill="#141a26" stroke-width="3"/>{screen}</g>')

def candles(n_visible, base_y, x0, step, up=True, hmul=12):
    s, y = "", base_y
    for i in range(n_visible):
        h = 60 + i * hmul
        top = y - h if up else y
        col = "#2ecc71" if up else "#e5484d"
        s += (f'<path d="M{x0+i*step+22} {top-25} L{x0+i*step+22} {top+h+25}" stroke="#111" stroke-width="5"/>'
              f'<rect x="{x0+i*step}" y="{top}" width="44" height="{h}" fill="{col}" stroke="#111" stroke-width="5"/>')
        y = top + 15 if up else y + h - 15
    return s

def carrot(x, y, rot, sc=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sc})" {STROKE}>'
            '<path d="M-12 -60 L12 -60 L0 60 Z" fill="#f69a22"/><path d="M-6 -60 C-14 -85 -6 -95 0 -100 M6 -60 C14 -85 6 -95 0 -100" fill="none" stroke="#3f9a3f" stroke-width="7"/></g>')

# ---------- shots ----------
def shot(i, lt, t):
    beat_in = (lt % BEAT) / BEAT
    flip = 1 if int(t / BEAT) % 2 == 0 else -1
    if i == 0:   # broke in the box
        scr = '<path d="M-80 0 L80 0" stroke="#8aa" stroke-width="6"/><text x="0" y="-90" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="34" fill="#cfd6e4" stroke="none">$4.20</text>'
        return burrow() + rabbit("deadpan", 540, 1380, 2.0, HOODIE) + BOX_FRONT + phone(250, 1500, 1.15, scr) + caption("DAY 1 OF TRADING")
    if i == 1:   # BUY 100x close-up
        press = 1 - 0.08 * max(0, 1 - beat_in * 3) if lt > BEAT else 1
        scr = (f'<g transform="scale({press})"><rect x="-80" y="-40" width="160" height="90" rx="18" fill="#2ecc71"/>'
               '<text x="0" y="22" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="46" fill="#fff" stroke="none">BUY</text></g>'
               '<text x="0" y="110" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="40" fill="#f2c230" stroke="none">100x</text>')
        paw = f'<g {STROKE}><ellipse cx="770" cy="{1080 + (0 if lt > BEAT else 160*(1-lt/BEAT))}" rx="110" ry="85" fill="{FUR}"/></g>'
        return f'<rect width="{W}" height="{H}" fill="#1b1b22"/>' + phone(540, 1000, 3.4, scr) + paw + caption("ALL IN", 230)
    if i == 2:   # pump
        n = min(9, 2 + int(lt / SHOT * 9))
        return (f'<rect width="{W}" height="{H}" fill="#141a26"/>' + candles(n, 1800, 90, 100, hmul=18)
                + caption("+10,000%", 330, 120).replace('fill="#fff"', 'fill="#2ecc71"'))
    if i == 3:   # suit up, shades adjust
        return sky() + rabbit("adjust", 540, Y(2.0), 2.0, SUIT) + caption("NEW SUIT. SAME RABBIT.", 300, 66)
    if i == 4:   # carrot rain
        rain = "".join(carrot((k * 137) % 1000 + 40, ((k * 251) % 1900) - 200 + lt * 900, (k * 47) % 60 - 30, 1.3)
                       for k in range(18))
        return sky("#f7c948", "#fff3c4") + rain + rabbit("win", 540, Y(2.0), 2.0, SUIT)
    if i == 5:   # throne
        throne = (f'<g {STROKE}><path d="M260 1700 L260 700 C260 600 820 600 820 700 L820 1700 Z" fill="#f2c230"/>'
                  '<path d="M330 1700 L330 760 C330 690 750 690 750 760 L750 1700 Z" fill="#c9971a"/></g>')
        return (f'<rect width="{W}" height="{H}" fill="#3b1d5a"/>' + throne
                + rabbit("smirk", 540, Y(1.9), 1.9, ROBE, extra=CROWN) + caption("THE DON", 300, 110))
    if i == 6:   # Terry dances
        return sky() + terry(540, 1560, 1.9, rot=8 * flip) + caption("TERRY HEARD THE NEWS", 300, 66)
    if i == 7:   # both dance
        return (sky() + terry(290, 1640, 1.3, rot=10 * flip) + rabbit("win", 770, Y(1.45)-40, 1.45, SUIT, rot=-10 * flip)
                + caption("BRR BRR BRERJAK", 300, 80))
    if i == 8:   # wake up
        scr = ('<text x="0" y="-60" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="52" fill="#e5484d" stroke="none">-99%</text>'
               + '<g transform="translate(-10,10) scale(0.55)">' + candles(4, -40, -110, 60, up=False) + '</g>')
        shake = 14 * math.sin(lt * 70)
        return (f'<g transform="translate({shake},0)">' + burrow("rgba(229,72,77,0.18)")
                + rabbit("panic", 540, 1380, 2.0, HOODIE) + BOX_FRONT + phone(250, 1500, 1.15, scr) + '</g>'
                + caption("6:00 AM.", 260, 96) + caption("IT WAS A DREAM.", 380, 72))
    if i == 9:   # deadpan to camera
        return (burrow() + rabbit("deadpan", 540, 1330, 2.4, HOODIE) + BOX_FRONT
                + caption("PART 1", 280, 110) + caption("@brerjak", 390, 60))

def frame_svg(t):
    i = min(int(t / SHOT), N_SHOTS - 1)
    lt = t - i * SHOT
    # punch-in on each cut and on the mid-shot beat
    p = 1 + 0.07 * math.exp(-lt * 9) + 0.035 * math.exp(-max(0, lt - BEAT) * 12) * (lt >= BEAT)
    body = shot(i, lt, t)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" fill="#000"/>'
            f'<g transform="translate(540,960) scale({p:.4f}) translate(-540,-960)">{body}</g></svg>')

if __name__ == "__main__":
    frames = int(DUR * FPS)
    procs = []
    for f in range(frames):
        t = f / FPS
        path = f"{OUT}/f{f:04d}.svg"
        open(path, "w").write(frame_svg(t))
    print("svgs", frames)
