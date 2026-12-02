"""Brerjak Part 2: 'the comeback' - same room, Yeti-style edit (cuts on 140 BPM, poses on 2s)."""
import os, sys, math, json, shutil
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short")
import build_part3 as B
import chars as CH
from PIL import Image

BEAT, FPS = 60 / 140, 24
OUT = "/home/claude/short/p3/frames_ep2"
os.makedirs(OUT, exist_ok=True)
JX = 742
sface = B.sface

# ---------- helpers ----------
def hud2(bal, col, up):
    arrow = ("M0 -20 L18 6 L6 6 L6 22 L-6 22 L-6 6 L-18 6 Z" if up else "M0 22 L18 -4 L6 -4 L6 -20 L-6 -20 L-6 -4 L-18 -4 Z")
    return ('<g transform="translate(540,60)">'
            '<rect x="-300" y="0" width="600" height="150" rx="34" fill="#0b0f22" fill-opacity="0.88" stroke="#111" stroke-width="5"/>'
            f'<rect x="-300" y="0" width="600" height="150" rx="34" fill="none" stroke="{col}" stroke-width="4" opacity="0.8"/>'
            '<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" font-size="28" fill="#9aa3c7" letter-spacing="4">BALANCE</text>'
            f'<text x="10" y="122" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{58 if bal >= 1e6 else 68}" fill="{col}">${bal:,.2f}</text>'
            f'<path d="{arrow}" transform="translate(-250,98)" fill="{col}"/></g>')

BANNER = ('<rect x="150" y="232" width="780" height="78" rx="12" fill="#ffffff" stroke="#111" stroke-width="5"/>'
          '<text x="540" y="286" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" '
          'font-size="44" fill="#111">the morning after:</text>')

def finish(svg, bal, col, up, banner=True):
    return svg[:svg.rindex("</svg>")] + hud2(bal, col, up) + (BANNER if banner else "") + "</svg>"

def base(money_p=1.0):
    return B.ROOM["m0_g0_j0"] + B.money_left(money_p)

def phone_on_bed(t):
    x, y = B.P(500, 150, 114)
    buzz = 4 * math.sin(t * 60)
    glow = 0.6 + 0.4 * abs(math.sin(t * 10))
    return (f'<g transform="translate({x + buzz:.1f},{y:.1f}) rotate(-28)" stroke="#111" stroke-width="5">'
            f'<rect x="-30" y="-52" width="60" height="104" rx="10" fill="#111"/>'
            f'<rect x="-22" y="-42" width="44" height="80" rx="4" fill="#39ff88" opacity="{glow:.2f}"/>'
            '<path d="M-14 20 L-4 4 L4 10 L14 -22" fill="none" stroke="#0b3d1a" stroke-width="5"/></g>'
            f'<path d="M{x - 58} {y - 40} l-18 -10 M{x + 58} {y - 40} l18 -10 M{x - 62} {y} l-22 0 M{x + 62} {y} l22 0" stroke="#111" stroke-width="6"/>')

def phone_closeup(t):
    """full-frame phone: memecoin candle shooting up"""
    k = min(1, t / 0.6)
    s = '<rect x="0" y="0" width="1080" height="1920" fill="#3a2f45"/>'
    s += ('<g stroke="#111" stroke-width="10" stroke-linejoin="round">'
          '<rect x="190" y="300" width="700" height="1360" rx="80" fill="#111"/>'
          '<rect x="228" y="380" width="624" height="1200" rx="30" fill="#0b1020"/></g>')
    s += ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="72" fill="#ffffff">$CARROT</text>'
          f'<text x="540" y="590" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="84" fill="#39ff88">+{int(4200 * k):,}%</text>')
    for i in range(9):
        h = 30 + 18 * i + (520 * k if i == 8 else 0) + (180 * k if i == 7 else 0)
        x = 270 + i * 64
        col = "#39ff88" if i >= 6 or i % 3 else "#ff3b5c"
        s += f'<rect x="{x}" y="{1450 - h:.0f}" width="40" height="{h:.0f}" fill="{col}" stroke="#111" stroke-width="4"/>'
        s += f'<path d="M{x + 20} {1450 - h - 30:.0f} L{x + 20} {1470}" stroke="{col}" stroke-width="5"/>'
    if k >= 1:
        s += ('<g transform="translate(540,960) rotate(-10)"><rect x="-260" y="-70" width="520" height="140" rx="24" fill="#39ff88" stroke="#111" stroke-width="8"/>'
              '<text x="0" y="28" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="80" fill="#111">TO THE MOON</text></g>')
    return s

def girls_walk_in(t, d):
    e = min(1, t / (d * 0.85)); e = e * e * (3 - 2 * e)
    ga = CH.walker(-180 + (420 + 180) * e, 1520 + (1080 - 1520) * e, True, t, 0.0, wave=True, flip=False, mood="happy")
    gb = CH.walker(-300 + (640 + 300) * e, 1700 + (1200 - 1700) * e, False, t, 1.4, phone=False, flip=False, mood="happy")
    return ga + gb

def girls_still(T, mood):
    return CH.standing(420, 1080, True, T, "phone" if mood == "happy" else "meh", 4) + CH.standing(640, 1200, False, T, "phone" if mood == "happy" else "meh", -4)

def girls_walk_out(t, d):
    e = min(1, max(0, (t - 0.2) / (d * 0.8))); e = e * e * (3 - 2 * e)
    ga = CH.walker(420 + (-300 - 420) * e, 1080 + (1500 - 1080) * e, True, t, 0.0, phone=True)
    gb = CH.walker(640 + (-260 - 640) * e, 1200 + (1700 - 1200) * e, False, t, 1.4)
    return ga + gb

def jak_chair(face, arms, top="", bounce=0.0, rot=0.0, paws_front=False):
    return CH.chair_svg(JX, 866) + CH.jak_wrap(CH.jak_body(sface(face), CH.SEAT_LEGS, arms, top=top, paws_front=paws_front), JX, 866 + bounce, 1.05, rot)

ARMS_DOWN = [((-96, -200), (-84, -112)), ((96, -200), (84, -112))]

# ---------- shots: (beats, fn(t, d) -> svg, punch-in crop centre or None) ----------
def s_wake(t, d):          # broke, crying under the diamond duvet; phone buzzing next to him
    body = base(1.0 if False else 1.0)
    body = B.ROOM["m0_g0_j0"] + B.duvet(t) + B.forex(1, "crash") + B.jak_in_bed(t + 6, 0) + phone_on_bed(t)
    return finish(B.frame(body, "", zoom=1.12, zc=(330, 820)), 0.0, "#ff3b5c", False)

def s_phone(t, d):
    return finish(B.frame(phone_closeup(t), ""), 0.0, "#ff3b5c", False, banner=False)

def s_trade(t, d):         # teleported to the desk, typing like a maniac
    bal = 69420 * min(1, t / d) ** 2
    body = base(1.0) + B.forex(t, "moon") + CH.jak_back(t * 3, 0.15)
    return finish(B.frame(body, "", zoom=1.08, zc=(690, 560), shake=3 * math.sin(t * 50)), bal, "#39ff88", True)

def s_surge(t, d):         # stacks pop back in, cheering in the chair
    p = 1 - min(1, t / (d * 0.7))
    bal = 69420 + (1200000 - 69420) * (1 - (1 - min(1, t / d)) ** 3)
    jak, _ = B.jak_party(t * 0.9)
    body = base(p) + B.forex(t + 1, "moon") + jak
    flash = f'rgba(255,255,255,{max(0, 0.8 - t * 2.5):.2f})'
    top = B.sparkles(t) + B.falling_bills(t, 50)
    return finish(B.frame(body, top, tint=flash, shake=8 * math.sin(t * 60) * max(0, 1 - t * 2), zoom=1.06), bal, "#39ff88", True)

def s_return(t, d):        # the girls walk back in, smiling
    body = base(0) + B.forex(2, "moon") + jak_chair("smirk", ARMS_DOWN) + girls_walk_in(t, d)
    return finish(B.frame(body, "", zoom=1.04), 1200000, "#39ff88", True)

def s_smug(t, d):          # punch-in: pushes his shades up... not this time
    arms = [((-96, -200), (-84, -112)), ((120, -300), (44, -352))]
    body = base(0) + B.forex(2, "moon") + jak_chair("adjust", arms, paws_front=True) + girls_still(t, "happy")
    return B.frame(body, "", zoom=1.0)

def s_kick(t, d):          # points at the door - they leave
    arms = [((-150, -270), (-236, -290)), ((96, -200), (84, -112))]
    point = '<path d="M-250 -296 l-34 -6" stroke="#111" stroke-width="8"/>'
    body = base(0) + B.forex(2, "moon") + jak_chair("deadpan", arms, top=point) + girls_walk_out(t, d)
    return finish(B.frame(body, "", zoom=1.04), 1200000, "#39ff88", True)

def s_flex(t, d):          # alone, rich, night falls - making it rain
    jak, _ = B.jak_party(min(t, 1.9))
    body = base(0) + B.forex(t + 3, "moon") + jak
    night = f'rgba(20,20,70,{min(0.35, t * 0.3):.2f})'
    top = B.falling_bills(t, 40) + B.sparkles(t)
    return finish(B.frame(body, top, tint=night, zoom=1.04), 1200000 + 4200 * math.sin(t * 3), "#39ff88", True)

SHOTS = [(4, s_wake, None), (3, s_phone, None), (3, s_trade, None), (4, s_surge, None),
         (4, s_return, None), (3, s_smug, (740, 560)), (4, s_kick, None), (4, s_flex, None)]

if __name__ == "__main__":
    total = sum(b for b, _, _ in SHOTS) * BEAT
    n = int(round(total * FPS))
    plan, acc = [], 0.0
    bounds = []
    for i, (beats, fn, crop) in enumerate(SHOTS):
        bounds.append((acc, acc + beats * BEAT, i)); acc += beats * BEAT
    for k in range(n):
        t = k / FPS
        for a, b, i in bounds:
            if a <= t < b or (i == len(SHOTS) - 1 and t >= a):
                u = math.floor((t - a) * 12) / 12
                plan.append((i, round(u, 4), round(b - a, 4))); break
    uniq = sorted(set(plan))
    for (i, u, d) in uniq:
        open(f"{OUT}/s{i}_{u:07.4f}.svg", "w").write(SHOTS[i][1](u, d))
    json.dump(plan, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(uniq), "seconds", round(total, 2))
