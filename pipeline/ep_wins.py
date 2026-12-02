"""Brerjak short #2 in the studied channel's format (standalone meme story, several isometric locations, hard cuts):
'Brerjak always wins' - heartbreak -> court -> rock bottom -> chart spike -> glowing eyes -> rich."""
import os, sys, math, json, shutil
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
import build_part3 as B
import chars as CH
import protos as PR
import anatomy as AN
import ep2 as E2
from PIL import Image

P, sface = B.P, B.sface
INK = "#111"
BEAT, FPS = 60 / 140, 24
OUT = "/home/claude/short/p3/frames_wins"
os.makedirs(OUT, exist_ok=True)

def poly(pts, fill, extra=""):
    return f'<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f' Z" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round" {extra}/>'

def box(u0, u1, v0, v1, h0, h1, top, left, right):
    return (poly([P(u1, v0, h0), P(u1, v1, h0), P(u1, v1, h1), P(u1, v0, h1)], left)
            + poly([P(u0, v1, h0), P(u1, v1, h0), P(u1, v1, h1), P(u0, v1, h1)], right)
            + poly([P(u0, v0, h1), P(u1, v0, h1), P(u1, v1, h1), P(u0, v1, h1)], top))

def room_shell(floor, lwall, rwall, boards=None):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1d1a24"/>'
    s += poly([P(0, 0, 900), P(900, 0, 900), P(900, 0, 0), P(0, 0, 0)], lwall)
    s += poly([P(0, 0, 900), P(0, 0, 0), P(0, 900, 0), P(0, 900, 900)], rwall)
    s += poly([P(0, 0, 0), P(1000, 0, 0), P(1000, 1000, 0), P(0, 1000, 0)], floor)
    if boards:
        for k in range(1, 12):
            a, b = P(k * 85, 0, 0), P(k * 85, 1000, 0)
            s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{boards}" stroke-width="3"/>'
    return s

def jak_stand(face, x, feet_y, sc=1.0, arms=None, legs=None, top="", ears_up=False, rot=0, paws_front=False):
    legs = legs or [((-26, -40), (-24, 40)), ((26, -40), (24, 40))]
    arms = arms or [((-80, -196), (-80, -100)), ((80, -196), (80, -100))]
    return CH.jak_wrap(CH.jak_body(sface(face), legs, arms, top=top, ears_up=ears_up, paws_front=paws_front), x, feet_y - 58 * sc, sc, rot)

def briefcase(x, y, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})" stroke="{INK}" stroke-width="5">'
            '<path d="M-14 -36 L-14 -46 L14 -46 L14 -36" fill="none" stroke-width="7"/>'
            '<rect x="-46" y="-36" width="92" height="66" rx="8" fill="#6b3f1e"/><rect x="-6" y="-14" width="12" height="10" fill="#f2c230" stroke-width="3"/></g>')

# ---------------- new character: the Chad ----------------
SKIN_C, SKIN_CS = "#f1c7a3", "#d9a77f"
def chad(mood="smug", arm=None, t=0.0):
    s = ""
    s += PR.P(AN.leg((-30, -250), (-32, -120), (-28, 0), thigh=30, knee_w=20, calf=21, ankle_w=16), "#2f4a7a")
    s += PR.P(AN.leg((30, -250), (32, -120), (28, 0), thigh=30, knee_w=20, calf=21, ankle_w=16), "#2f4a7a")
    s += '<ellipse cx="-34" cy="8" rx="30" ry="13" fill="#eeeeee"/><ellipse cx="34" cy="8" rx="30" ry="13" fill="#eeeeee"/>'
    s += PR.P(PR.sym([(-470, 30), (-456, 108), (-420, 112), (-370, 96), (-320, 70), (-270, 60), (-246, 58)]), SKIN_C)      # torso
    s += PR.P(PR.sym([(-440, 70), (-420, 92), (-370, 86), (-320, 66), (-270, 60), (-246, 58)]), "#f7f7f7")                # tank top
    s += '<path d="M-54 -440 L-80 -462 M54 -440 L80 -462" stroke-width="10"/>'
    s += '<path d="M-40 -392 C-20 -380 -6 -382 0 -392 C6 -382 20 -380 40 -392" fill="none" stroke="#c9c9c9" stroke-width="4"/>'
    la = ((-118, -380), (-130, -280))
    ra = arm or ((122, -380), (132, -280))
    for sh, (el, wr) in (((-100, -450), la), ((100, -450), ra)):
        s += PR.P(AN.arm(sh, el, wr, w=(30, 26, 20, 15)), SKIN_C) + f'<circle cx="{wr[0]}" cy="{wr[1]}" r="17" fill="{SKIN_C}"/>'
    s += PR.P(PR.sym([(-500, 18), (-470, 22)]), SKIN_C)                                                               # neck
    # big square jaw head
    s += (f'<path d="M-50 -600 C-52 -640 52 -640 50 -600 L54 -540 C54 -506 30 -490 0 -488 C-30 -490 -54 -506 -54 -540 Z" fill="{SKIN_C}"/>'
          '<path d="M-56 -596 C-60 -660 20 -676 66 -636 C52 -640 40 -632 36 -618 C10 -640 -30 -630 -56 -596 Z" fill="#f5d34a"/>'
          '<path d="M-36 -566 L-14 -566 M14 -566 L36 -566" stroke-width="6"/>'
          '<circle cx="-25" cy="-556" r="4" fill="#111" stroke="none"/><circle cx="25" cy="-556" r="4" fill="#111" stroke="none"/>'
          '<path d="M0 -556 L-6 -530 L4 -530" fill="none" stroke-width="4"/>'
          '<path d="M-8 -506 C-2 -502 4 -502 8 -506" fill="none" stroke-width="3"/>')
    if mood == "laugh":
        s += '<path d="M-22 -516 C-10 -500 14 -500 26 -518 Z" fill="#7a1530" stroke-width="4"/>'
    else:
        s += '<path d="M-20 -514 C-4 -506 14 -508 26 -520" fill="none" stroke-width="5"/>'
    return s

def chad_wrap(svg, x, y, sc=0.72, flip=False):
    return CH.wrap(svg, x, y, sc, flip=flip)

def blonde(mood, arms, x, y, sc=0.72, flip=False, rot=0):
    pose = dict(arms=arms, mood=mood)
    return CH.wrap(PR.girl(pose=pose, **CH.BL), x, y - 74 * sc / 0.7, sc, rot=rot, flip=flip)

# ---------------- locations ----------------
def living_room(t):
    s = room_shell("#5f574f", "#857a6e", "#736960", boards="#4e4740")
    s += poly([P(120, 0, 0), P(250, 0, 0), P(250, 0, 260), P(120, 0, 260)], "#2a2420")                  # open door
    s += poly([P(118, 0, 0), P(120, 0, 0), P(120, 0, 262), P(118, 0, 262)], "#3d342c")
    s += box(330, 620, 30, 150, 0, 70, "#7b5e86", "#5e4768", "#6b5277") + box(330, 620, 10, 40, 0, 150, "#7b5e86", "#5e4768", "#6b5277")   # couch
    s += poly([P(0, 420, 330), P(0, 640, 330), P(0, 640, 500), P(0, 420, 500)], "#c9bba3")               # framed photo
    s += poly([P(0, 440, 345), P(0, 620, 345), P(0, 620, 485), P(0, 440, 485)], "#e9a3b6")
    x, y = P(0, 530, 415)
    s += f'<path d="M{x - 30} {y + 15} C{x - 30} {y - 20} {x} {y - 20} {x} {y} C{x} {y - 20} {x + 30} {y - 20} {x + 30} {y + 15} L{x} {y + 45} Z" fill="#ff4f7a" stroke="#111" stroke-width="4"/>'
    s += box(520, 720, 520, 760, 0, 8, "#8a7466", "#6d5b50", "#7a665a")                                 # rug
    return s

def court(t):
    s = room_shell("#6e5440", "#5d4a3c", "#544336", boards="#5a4434")
    for u in range(60, 900, 140):
        a, b = P(u, 0, 0), P(u, 0, 900)
        s += f'<path d="M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="#4a3a2e" stroke-width="6"/>'
    s += poly([P(0, 330, 420), P(0, 470, 420), P(0, 470, 560), P(0, 330, 560)], "#c9a24a")             # seal
    x, y = P(0, 400, 490)
    s += f'<text x="{x:.0f}" y="{y + 14:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="40" fill="#5a3d12">$</text>'
    return s

def court_front(t):
    s = box(60, 200, 200, 620, 0, 160, "#8a6648", "#6a4d36", "#7a5a40")                                # judge bench
    x, y = P(130, 410, 160)
    s += poly([P(200, 330, 60), P(200, 490, 60), P(200, 490, 120), P(200, 330, 120)], "#c9a24a")         # plaque
    s += (f'<text transform="matrix(0.857,0.514,0,1,{P(200, 345, 88)[0]:.0f},{P(200, 345, 88)[1]:.0f})" font-family="Georgia, serif" '
          'font-weight="bold" font-size="30" fill="#3d2a10">DIVORCE</text>')
    return s

def judge(t, slam):
    x, y = P(110, 410, 160)
    up = 1 - slam
    s = (f'<g transform="translate({x:.0f},{y - 10:.0f})" stroke="{INK}" stroke-width="5">'
         '<path d="M-70 40 C-70 -40 70 -40 70 40 Z" fill="#1c1c22"/>'
         '<circle cx="0" cy="-70" r="44" fill="#f1c7a3"/>'
         '<path d="M-44 -78 C-56 -40 -40 -36 -34 -50 M44 -78 C56 -40 40 -36 34 -50" fill="#e8e8e8"/>'
         '<circle cx="-16" cy="-72" r="11" fill="none" stroke-width="4"/><circle cx="16" cy="-72" r="11" fill="none" stroke-width="4"/>'
         '<path d="M-5 -72 L5 -72" stroke-width="4"/><path d="M-14 -44 L14 -44" stroke-width="5"/>'
         f'<g transform="translate(70,{-10 - 70 * up:.0f}) rotate({-40 * up:.0f})"><path d="M0 0 L60 -30" stroke-width="10" stroke="#6b3f1e"/>'
         '<rect x="44" y="-58" width="44" height="30" rx="6" fill="#6b3f1e" transform="rotate(-27 66 -43)"/></g></g>')
    if slam > 0.5:
        s += (f'<text x="{x + 170:.0f}" y="{y - 120:.0f}" font-family="Arial Black, Arial" font-weight="900" font-size="78" fill="#ffe14d" '
              f'stroke="#111" stroke-width="6" paint-order="stroke" transform="rotate(-10 {x + 170:.0f} {y - 120:.0f})">BANG!</text>')
    return s

def podium():
    return box(560, 640, 260, 360, 0, 120, "#8a6648", "#6a4d36", "#7a5a40")

def street(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#141a2e"/>'
    s += '<rect x="-100" y="300" width="1300" height="980" fill="#4a4d57" stroke="#111" stroke-width="6"/>'     # shutter
    for y in range(330, 1280, 34):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#383a42" stroke-width="5"/>'
    s += ('<text x="520" y="760" text-anchor="middle" font-family="Impact, Arial Black" font-size="260" fill="none" stroke="#e0304a" '
          'stroke-width="14" transform="rotate(-8 520 760)" opacity="0.9">REKT</text>')
    s += '<path d="M-100 1280 L1200 1280 L1200 2100 L-100 2100 Z" fill="#2c2f38" stroke="#111" stroke-width="6"/>'   # sidewalk
    for x in range(-100, 1200, 220):
        s += f'<path d="M{x} 1280 L{x - 160} 2100" stroke="#24262d" stroke-width="6"/>'
    s += '<ellipse cx="300" cy="1640" rx="160" ry="28" fill="#3e4a66" stroke="none"/>'
    s += ('<path d="M900 300 L900 1290" stroke="#111" stroke-width="22"/><path d="M900 300 L900 1290" stroke="#3a3f4a" stroke-width="12"/>'
          '<path d="M900 300 C900 240 820 230 780 260" fill="none" stroke="#3a3f4a" stroke-width="12"/>'
          '<path d="M740 270 L820 270 L800 300 L760 300 Z" fill="#ffd76a" stroke="#111" stroke-width="5"/>'
          '<path d="M760 300 L560 1290 L1000 1290 L800 300 Z" fill="#ffd76a" opacity="0.10"/>')
    return s

def rain(t, n=70):
    import random
    r = random.Random(9)
    s = ""
    for _ in range(n):
        x0, y0, v = r.uniform(-100, 1180), r.uniform(0, 2000), r.uniform(1400, 1900)
        y = (y0 + v * t) % 2100 - 100
        x = x0 - 0.25 * (y - y0 % 2100)
        s += f'<path d="M{x:.0f} {y:.0f} l-12 46" stroke="#9fb4d8" stroke-width="3" opacity="0.6"/>'
    return s

def can(x, y):
    return (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="4"><rect x="-16" y="-30" width="32" height="56" rx="6" fill="#39ff88"/>'
            '<path d="M-16 -6 L16 -6" stroke="#0b3d1a" stroke-width="6"/></g>')

def eyes_closeup(t):
    jit = 6 * math.sin(t * 70)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#06140b"/>'
    for k in range(26):                                   # speed lines
        a = k * math.pi / 13 + t
        s += f'<path d="M{540 + 300 * math.cos(a):.0f} {960 + 300 * math.sin(a):.0f} L{540 + 1400 * math.cos(a):.0f} {960 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="8" opacity="0.25"/>'
    head = (f'<g transform="translate({540 + jit:.0f},1000) scale(3.4)" stroke="#111" stroke-width="9">'
            + PR.SH.EAR_L + PR.SH.EAR_R_UP + PR.SH.HEAD + sface("smirk") + '</g>')
    s += head
    # green candles reflected in both lenses of his shades
    for cx in (-62, 62):
        X, Y = 540 + jit + cx * 3.4, 1000 - 28 * 3.4
        s += f'<clipPath id="lens{cx}"><rect x="{X - 100:.0f}" y="{Y - 66:.0f}" width="200" height="132" rx="40"/></clipPath><g clip-path="url(#lens{cx})">'
        for i in range(6):
            h = 20 + 16 * i + (60 if i == 5 else 0)
            s += f'<rect x="{X - 80 + i * 28:.0f}" y="{Y + 50 - h:.0f}" width="16" height="{h:.0f}" fill="#39ff88"/>'
        s += '</g>'
    s += '<rect x="-100" y="-100" width="1300" height="2200" fill="#39ff88" opacity="0.08"/>'
    return s

def boardwalk(t):
    off = (t * 260)
    s = ('<defs><linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cc8ff"/><stop offset="1" stop-color="#d9f4ff"/></linearGradient></defs>'
         '<rect x="-100" y="-100" width="1300" height="1100" fill="url(#sky2)"/>'
         '<circle cx="820" cy="380" r="90" fill="#fff3a6" stroke="#111" stroke-width="5"/>'
         '<rect x="-100" y="900" width="1300" height="420" fill="#1f9bd6" stroke="#111" stroke-width="5"/>')
    for k in range(14):
        x = (k * 130 - off * 0.4) % 1400 - 160
        s += f'<path d="M{x:.0f} {960 + (k % 4) * 80} l60 0" stroke="#ffffff" stroke-width="6" opacity="0.8"/>'
    s += '<path d="M-100 1100 L1200 1100" stroke="#0e5e8a" stroke-width="6"/>'
    for k in range(5):                                    # palms
        x = (k * 420 - off * 0.8) % 2100 - 300
        s += (f'<g transform="translate({x:.0f},1320)" stroke="#111" stroke-width="6">'
              '<path d="M0 0 C10 -200 -10 -400 30 -560" fill="none" stroke="#8a5a2b" stroke-width="26"/>'
              '<path d="M30 -560 C-60 -600 -150 -560 -190 -500 C-110 -560 -40 -560 30 -540 Z" fill="#2fae6a"/>'
              '<path d="M30 -560 C120 -620 200 -580 240 -520 C160 -570 90 -570 30 -540 Z" fill="#2fae6a"/>'
              '<path d="M30 -560 C10 -660 -60 -680 -120 -660 C-50 -640 0 -610 30 -560 Z" fill="#38c27a"/></g>')
    s += '<path d="M-100 1320 L1200 1320 L1200 2100 L-100 2100 Z" fill="#c79a62" stroke="#111" stroke-width="6"/>'
    for k in range(14):
        x = (k * 110 - off) % 1540 - 160
        s += f'<path d="M{x:.0f} 1320 L{x - 60:.0f} 2100" stroke="#9c7445" stroke-width="5"/>'
    return s

def gold_chain():
    return ('<path d="M-46 -258 C-40 -200 40 -200 46 -258" fill="none" stroke="#f2c230" stroke-width="10"/>'
            '<circle cx="0" cy="-212" r="16" fill="#f2c230" stroke-width="4"/>'
            '<text x="0" y="-205" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#7a5a10" stroke="none">$</text>')

# ---------------- shots ----------------
def sh_home(t, d):
    caught = t > 0.55
    body = living_room(t)
    face = "alert" if caught else "smirk"
    ZH = 1
    drop = min(1, max(0, (t - 0.6) / 0.25))
    bx, by = P(185, 30, 0)
    jak = jak_stand(face, bx, by + 10, 0.78, arms=[((-80, -196), (-80, -100)), ((80, -196), (86 - 10 * drop, -100 + 20 * drop))])
    case = briefcase(bx + 70 + 10 * drop, by - 64 + 70 * drop * drop, 30 * drop)
    # the ex + the Chad, his arm round her
    cx, cy = P(500, 600, 0)
    couple = chad_wrap(chad("laugh" if caught else "smug", arm=((96, -420), (150, -318))), cx - 40, cy, 0.72)
    couple += blonde("laugh" if caught else "happy", [((-64, -206), (-60, -148)), ((70, -300), (-150 if caught else 60, -330 if caught else -150))],
                     cx + 120, cy + 20, 0.72)
    return B.frame(body + jak + case + couple, "", zoom=1.12, zc=(420, 880))

def sh_shock(t, d):           # punch-in on Brerjak
    body = living_room(t)
    bx, by = P(185, 30, 0)
    jak = jak_stand("panic", bx, by + 10, 0.78, arms=[((-110, -282), (-64, -356)), ((110, -282), (64, -356))], ears_up=True, paws_front=True,
                    top=CH.sweat(4, t))
    return ("crop", B.frame(body + jak, "", shake=6 * math.sin(t * 60)), (bx - 14, by - 280))

def sh_court(t, d):
    slam = 1.0 if (t % (d / 2)) > (d / 2) * 0.35 else 0.0
    body = court(t)
    bx, by = P(600, 300, 0)
    body += jak_stand("panic", bx, by, 0.8, arms=[((-110, -282), (-64, -356)), ((110, -282), (64, -356))], ears_up=True, paws_front=True)
    body += podium()
    cx, cy = P(470, 610, 0)
    body += chad_wrap(chad("laugh"), cx - 60, cy, 0.66) + blonde("laugh", [((-64, -206), (-60, -148)), ((70, -300), (-130, -330))], cx + 80, cy + 10, 0.66)
    body += court_front(t) + judge(t, slam)
    tint = "rgba(255,240,200,0.25)" if slam and (t % (d / 2)) < (d / 2) * 0.5 else None
    return B.frame(body, "", tint=tint, shake=10 * slam * math.sin(t * 80) * ((t % (d / 2)) < (d / 2) * 0.55), zoom=1.12, zc=(700, 980))

def sh_street(t, d):
    body = street(t)
    legs = [((-70, -60), (-80, 40)), ((70, -60), (80, 40))]
    arms = [((-100, -170), (-90, -80)), ((100, -170), (96, -90))]
    buzz = t > d * 0.6
    phone = ""
    if buzz:
        k = 5 * math.sin(t * 70)
        phone = (f'<g transform="translate({-140 + k:.0f},20) rotate(-20)"><rect x="-26" y="-46" width="52" height="92" rx="9" fill="#111"/>'
                 '<rect x="-19" y="-38" width="38" height="70" fill="#39ff88"/></g>'
                 '<path d="M-200 -20 l-24 -12 M-80 -20 l24 -12" stroke-width="6"/>')
    jak = jak_stand("panic", 420, 1330, 1.0, legs=legs, arms=arms, top=can(96, -110) + phone, rot=-4)
    return B.frame(body + jak + rain(t), "", tint="rgba(20,30,70,0.25)")

def sh_phone(t, d):
    return B.frame(E2.phone_closeup(t * 1.2), "")

def sh_eyes(t, d):
    return B.frame(eyes_closeup(t), "")

def sh_rich(t, d):
    step = math.sin(t * 2 * math.pi / 0.6)
    k = 26 * step
    legs = [((-26 + k * 0.5, -40), (-24 + k, 40)), ((26 - k * 0.5, -40), (24 - k, 40))]
    arms = [((-84, -196), (-84 - 14 * step, -104)), ((84, -196), (84 + 14 * step, -104))]
    body = boardwalk(t)
    body += CH.walker(250, 1720, True, t, 0.0, flip=False, mood="happy")
    jak = jak_stand("win", 540, 1760 - 6 * abs(step), 1.25, legs=legs, arms=arms, top=gold_chain())
    body += jak + CH.walker(830, 1740, False, t, 1.3, flip=False, mood="happy", phone=True)
    return B.frame(body, "")

SHOTS = [(4, sh_home), (2, sh_shock), (5, sh_court), (5, sh_street), (2, sh_phone), (2, sh_eyes), (8, sh_rich)]

def render_all():
    total = sum(b for b, _ in SHOTS) * BEAT
    n = int(round(total * FPS))
    bounds, acc = [], 0.0
    for i, (beats, _) in enumerate(SHOTS):
        bounds.append((acc, acc + beats * BEAT, i)); acc += beats * BEAT
    plan = []
    for k in range(n):
        t = k / FPS
        for a, b, i in bounds:
            if a <= t < b or (i == len(SHOTS) - 1 and t >= a):
                plan.append((i, round(math.floor((t - a) * 12) / 12, 4), round(b - a, 4))); break
    crops = {}
    for (i, u, d) in sorted(set(plan)):
        r = SHOTS[i][1](u, d)
        if isinstance(r, tuple):
            _, svg, c = r; crops[f"{i}_{u:07.4f}"] = c
        else:
            svg = r
        open(f"{OUT}/s{i}_{u:07.4f}.svg", "w").write(svg)
    json.dump({"plan": plan, "crops": crops, "total": total}, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(set(plan)), "seconds", round(total, 2))

if __name__ == "__main__":
    render_all()
