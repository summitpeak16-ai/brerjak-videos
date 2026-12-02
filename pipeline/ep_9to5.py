"""Brerjak Ep.1 (new channel): '9-5 to millionaire' - 31s parody: alarm -> cubicle -> toilet trading -> subway -> 3am grind
-> day-counter montage -> GOLD -> glowing eyes -> quits -> penthouse girls -> make it rain -> boardwalk -> smashes the alarm."""
import os, sys, math, json, shutil, random
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
import build_part3 as B
import chars as CH
import protos as PR
import anatomy as AN
import ep2 as E2
import ep_wins as W
from PIL import Image

P, sface, INK = B.P, B.sface, "#111"
BEAT, FPS = 60 / 140, 24
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_9to5")
os.makedirs(OUT, exist_ok=True)
poly, box = W.poly, W.box

# ---------------- HUD + banner ----------------
def hud(bal, col="#39ff88", up=True):
    fs = 58 if bal >= 1e6 else 68
    arrow = ("M0 -20 L18 6 L6 6 L6 22 L-6 22 L-6 6 L-18 6 Z" if up else "M0 22 L18 -4 L6 -4 L6 -20 L-6 -20 L-6 -4 L-18 -4 Z")
    return ('<g transform="translate(540,60)">'
            '<rect x="-300" y="0" width="600" height="150" rx="34" fill="#0b0f22" fill-opacity="0.88" stroke="#111" stroke-width="5"/>'
            f'<rect x="-300" y="0" width="600" height="150" rx="34" fill="none" stroke="{col}" stroke-width="4" opacity="0.8"/>'
            '<text x="0" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" font-size="28" fill="#9aa3c7" letter-spacing="4">BALANCE</text>'
            f'<text x="10" y="122" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{fs}" fill="{col}">${bal:,.2f}</text>'
            f'<path d="{arrow}" transform="translate(-250,98)" fill="{col}"/></g>')

def banner(text="day in the life of a 9-5 trader:"):
    return ('<rect x="110" y="232" width="860" height="78" rx="12" fill="#ffffff" stroke="#111" stroke-width="5"/>'
            f'<text x="540" y="286" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="42" fill="#111">{text}</text>')

def finish(svg, bal=None, col="#39ff88", up=True, ban=True):
    extra = (hud(bal, col, up) if bal is not None else "") + (banner() if ban else "")
    return svg[:svg.rindex("</svg>")] + extra + "</svg>"

def pop(text, x, y, size=80, col="#ffe14d", rot=-10):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" font-size="{size}" fill="{col}" '
            f'stroke="#111" stroke-width="7" paint-order="stroke" transform="rotate({rot} {x} {y})">{text}</text>')

# ---------------- shared props ----------------
def alarm_clock(x, y, t, ringing=True, broken=False, txt="5:00"):
    j = 6 * math.sin(t * 80) if ringing else 0
    if broken:
        s = ""
        r = random.Random(2)
        for k in range(8):
            a = r.uniform(0, 6.28); d = 40 + 60 * min(1, t * 3)
            s += f'<rect x="{x + d * math.cos(a):.0f}" y="{y + d * math.sin(a) * 0.6:.0f}" width="22" height="14" fill="#c0392b" stroke="#111" stroke-width="4" transform="rotate({k * 40} {x} {y})"/>'
        return s + pop("SMASH!", x, y - 80, 70)
    s = (f'<g transform="translate({x + j:.0f},{y:.0f})" stroke="#111" stroke-width="5">'
         '<circle cx="-34" cy="-58" r="16" fill="#e0b030"/><circle cx="34" cy="-58" r="16" fill="#e0b030"/>'
         '<rect x="-56" y="-46" width="112" height="70" rx="16" fill="#c0392b"/>'
         '<rect x="-42" y="-34" width="84" height="44" rx="6" fill="#120707"/>'
         f'<text x="0" y="-2" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="34" fill="#ff3b3b" stroke="none">{txt}</text></g>')
    if ringing:
        s += (f'<path d="M{x - 80} {y - 70} l-26 -14 M{x + 80} {y - 70} l26 -14 M{x - 86} {y - 30} l-30 0 M{x + 86} {y - 30} l30 0" stroke="#111" stroke-width="7"/>')
    return s

def cash_stack(x, y, rot=0, sc=1.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc})" stroke="#111" stroke-width="4">'
            '<rect x="-40" y="-14" width="80" height="28" rx="3" fill="#8fd18a"/><rect x="-8" y="-14" width="16" height="28" fill="#f2c230"/></g>')

def phone(x, y, rot=0, sc=1.0, col="#39ff88"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc})" stroke="#111" stroke-width="5">'
            f'<rect x="-22" y="-40" width="44" height="80" rx="8" fill="#111"/><rect x="-16" y="-32" width="32" height="60" fill="{col}"/></g>')

def tie_on_chad():
    return ('<path d="M-10 -478 L10 -478 L16 -380 L0 -350 L-16 -380 Z" fill="#c0392b" stroke="#111" stroke-width="4"/>'
            '<path d="M-60 -470 L-14 -476 L-20 -430 Z M60 -470 L14 -476 L20 -430 Z" fill="#ffffff" stroke="#111" stroke-width="4"/>')

def boss(mood="yell", arm=None, t=0.0):
    s = W.chad("laugh" if mood == "laugh" else "smug", arm=arm)
    s = s.replace("#f7f7f7", "#dfe7f2")                     # tank top -> office shirt
    s += tie_on_chad()
    if mood == "yell":
        s += '<path d="M-22 -520 C-12 -498 14 -498 24 -520 Z" fill="#7a1530" stroke="#111" stroke-width="4"/>'
        s += '<path d="M-40 -578 L-12 -566 M40 -578 L12 -566" stroke="#111" stroke-width="7"/>'          # angry brows
        s += '<path d="M70 -640 l30 -30 M90 -600 l40 -10 M-70 -640 l-30 -30" stroke="#e0304a" stroke-width="8"/>'
    if mood == "shock":
        s += '<ellipse cx="0" cy="-510" rx="14" ry="20" fill="#7a1530" stroke="#111" stroke-width="4"/>'
    return s

def office_room():
    s = W.room_shell("#5f6670", "#8f99a3", "#7d8791")
    for v in range(80, 900, 130):                                          # ceiling-light panels on the wall
        a = P(0, v, 600); s += f'<rect x="{a[0]:.0f}" y="{a[1] - 30:.0f}" width="60" height="18" fill="#e8f0ff" opacity="0.6"/>'
    s += poly([P(0, 520, 300), P(0, 720, 300), P(0, 720, 420), P(0, 520, 420)], "#e8e8e8")
    X, Y = P(0, 540, 330)
    s += (f'<text transform="matrix(0.857,0.514,0,1,{X:.0f},{Y:.0f})" font-family="Arial Black" font-size="30" fill="#c0392b">SYNERGY</text>')
    s += box(150, 520, 150, 170, 0, 230, "#b8a98e", "#9c8e75", "#ab9c82")      # cubicle wall
    s += box(150, 170, 170, 600, 0, 230, "#b8a98e", "#9c8e75", "#ab9c82")
    return s

def desk_front(x, y, monitor="sheet"):
    s = (f'<g stroke="#111" stroke-width="5"><rect x="{x - 220}" y="{y - 40}" width="440" height="34" fill="#c9b591"/>'
         f'<rect x="{x - 210}" y="{y - 6}" width="420" height="150" fill="#a8956f"/></g>')
    s += (f'<g stroke="#111" stroke-width="5"><rect x="{x + 40}" y="{y - 200}" width="170" height="130" rx="8" fill="#2b2b35"/>'
          f'<rect x="{x + 114}" y="{y - 70}" width="22" height="30" fill="#2b2b35"/></g>')
    s += (f'<g stroke="#111" stroke-width="4"><rect x="{x - 200}" y="{y - 110}" width="120" height="70" fill="#f4f4f4"/>'
          f'<rect x="{x - 196}" y="{y - 140}" width="112" height="30" fill="#ececec"/></g>')          # paper stacks
    return s

def tiny_room(night=False):
    s = W.room_shell("#4f4842", "#6d6259", "#5f554d", boards="#433d37")
    s += poly([P(0, 200, 320), P(0, 420, 320), P(0, 420, 520), P(0, 200, 520)], "#0f1430" if night else "#3a4a6a")
    s += box(300, 520, 40, 380, 0, 34, "#d9d2c4", "#b9b1a2", "#c9c1b2")      # mattress on the floor
    s += box(300, 380, 50, 130, 34, 50, "#eeeeee", "#cfcfcf", "#dedede")      # pillow
    for k, (u, v) in enumerate([(620, 120), (660, 200), (600, 260), (700, 330), (640, 420)]):   # pizza boxes / cans
        x, y = P(u, v)
        s += W.can(x, y) if k % 2 else box(u, u + 80, v, v + 80, 0, 10, "#d8c49c", "#b8a47c", "#c8b48c")
    return s

def subway_bg(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#6c7580"/>'
    s += '<rect x="-100" y="420" width="1300" height="520" fill="#2b3444" stroke="#111" stroke-width="6"/>'
    for k in range(4):                                    # windows with tunnel lights rushing by
        x = 40 + k * 270
        s += f'<rect x="{x}" y="470" width="220" height="300" rx="20" fill="#0d1018" stroke="#111" stroke-width="8"/>'
        for j in range(3):
            lx = (x + 220 - ((t * 2400 + j * 90 + k * 37) % 220))
            s += f'<path d="M{lx:.0f} {560 + j * 60} l-60 0" stroke="#ffd76a" stroke-width="6" opacity="0.7"/>'
    s += '<rect x="-100" y="940" width="1300" height="200" fill="#4a5361" stroke="#111" stroke-width="6"/>'   # seats
    s += '<rect x="-100" y="1500" width="1300" height="700" fill="#3a3f48" stroke="#111" stroke-width="6"/>'
    for k in range(6):                                    # grey NPC commuters
        x = -40 + k * 220
        s += (f'<g transform="translate({x},1180)" stroke="#111" stroke-width="6"><path d="M-70 340 L-60 60 C-40 0 40 0 60 60 L70 340 Z" fill="#7c838d"/>'
              '<circle cx="0" cy="-30" r="62" fill="#d9d9d9"/><path d="M-20 -40 L-8 -40 M8 -40 L20 -40" stroke-width="5"/>'
              '<path d="M-14 -4 L14 -4" stroke-width="5"/></g>')
    s += '<path d="M-100 330 L1200 330" stroke="#c9ced6" stroke-width="14"/>'
    return s

def phone_gold(t):
    k = min(1, t / 0.5)
    s = '<rect x="0" y="0" width="1080" height="1920" fill="#2b2210"/>'
    for i in range(24):
        a = i * math.pi / 12 + t * 2
        s += f'<path d="M540 960 L{540 + 1600 * math.cos(a):.0f} {960 + 1600 * math.sin(a):.0f}" stroke="#ffd34d" stroke-width="40" opacity="0.10"/>'
    s += ('<g stroke="#111" stroke-width="10"><rect x="190" y="300" width="700" height="1360" rx="80" fill="#111"/>'
          '<rect x="228" y="380" width="624" height="1200" rx="30" fill="#0b1020"/></g>')
    s += ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-weight="900" font-size="72" fill="#ffffff">$CARROT</text>'
          f'<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-weight="900" font-size="80" fill="#ffd34d">+{int(42069 * k):,}%</text>')
    for i in range(9):
        h = 30 + 14 * i + (640 * k if i == 8 else 0)
        x = 270 + i * 64
        col = "#ffd34d" if i == 8 else ("#39ff88" if i % 3 else "#ff3b5c")
        s += f'<rect x="{x}" y="{1450 - h:.0f}" width="40" height="{h:.0f}" fill="{col}" stroke="#111" stroke-width="4"/>'
    if k >= 1:
        s += pop("WE MADE IT", 540, 1000, 96, "#ffd34d", -8)
    return s

def eyes_gold(t):
    s = W.eyes_closeup(t)
    return s.replace("#39ff88", "#ffd34d").replace("#06140b", "#1d1404")

def calendar(t, d):
    days = [1, 37, 112, 248, 364]
    i = min(len(days) - 1, int(t / (d / len(days))))
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#4a4d57"/>'
    s += '<g stroke="#111" stroke-width="10"><rect x="190" y="520" width="700" height="820" rx="30" fill="#f4f1ea"/><rect x="190" y="520" width="700" height="200" rx="30" fill="#c0392b"/></g>'
    s += '<text x="540" y="650" text-anchor="middle" font-family="Arial Black" font-size="90" fill="#ffffff">DAY</text>'
    s += f'<text x="540" y="1100" text-anchor="middle" font-family="Arial Black" font-size="300" fill="#111">{days[i]}</text>'
    s += f'<text x="540" y="1250" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#c0392b">{["still broke", "still broke", "still broke", "STILL broke", "...wait"][i]}</text>'
    rot = -25 + 50 * ((t % (d / len(days))) / (d / len(days)))
    s += f'<g transform="translate(540,520) rotate({rot:.0f})"><rect x="-350" y="0" width="700" height="120" fill="#f4f1ea" stroke="#111" stroke-width="6" opacity="0.8"/></g>'
    return s

# ---------------- shots ----------------
def sh_alarm(t, d):          # 5:00 AM - smashes the alarm
    body = tiny_room()
    x, y = P(330, 200, 34)
    hit = t > d * 0.55
    arm = ((80, -240), (120, -360)) if not hit else ((110, -200), (150, -120))
    jak = W.jak_stand("deadpan", x + 40, y + 40, 0.9, arms=[((-80, -196), (-80, -100)), arm])
    cx, cy = P(330, 420, 0)
    clock = alarm_clock(cx + 40, cy - 10, t, ringing=not hit, broken=hit)
    return finish(B.frame(body + jak + clock, "", zoom=1.05, zc=(520, 960)), 47.12, "#9aa3c7", False)

def sh_cubicle(t, d):        # trading under the desk... boss catches him
    caught = t > d * 0.5
    body = office_room()
    face = "alert" if caught else "smirk"
    jak = CH.jak_seated(sface(face), [((-96, -200), (-40, -120)), ((96, -200), (40, -120))], x=560, y=1180, sc=1.0,
                         top=(CH.sweat(4, t) if caught else ""))
    glow = '' if caught else '<ellipse cx="560" cy="1040" rx="120" ry="60" fill="#39ff88" opacity="0.35"/>'
    desk = desk_front(560, 1150)
    papers = ""
    if caught:
        for k in range(5):
            papers += f'<rect x="{200 + k * 150 + 30 * math.sin(t * 9 + k):.0f}" y="{700 + (t * 500 + k * 130) % 600:.0f}" width="60" height="80" fill="#f4f4f4" stroke="#111" stroke-width="4" transform="rotate({k * 30 + t * 200:.0f} {230 + k * 150} {740})"/>'
    bx = 940 if caught else 1400
    bossg = CH.wrap(boss("yell", arm=((-120, -420), (-210, -470))), bx, 1220, 0.78) if caught else ""
    yell = pop("WHERE'S MY REPORT?!", 620, 640, 54, "#ffffff", -4) if caught else ""
    return finish(B.frame(body + jak + glow + desk + bossg + papers, yell, shake=5 * math.sin(t * 60) if caught else 0), 47.12, "#9aa3c7", False)

def sh_toilet(t, d):         # lunch break: trading on the toilet
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#9fb3a8"/>'
    for y in range(0, 2000, 90):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#8aa093" stroke-width="4"/>'
    s += '<rect x="60" y="360" width="960" height="1300" fill="#7d8f86" stroke="#111" stroke-width="8"/>'
    s += '<rect x="330" y="420" width="420" height="120" fill="#f4f4f4" stroke="#111" stroke-width="5"/>'
    s += '<text x="540" y="470" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b">EMPLOYEES MUST</text><text x="540" y="515" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b">WASH HANDS</text>'
    s += ('<g stroke="#111" stroke-width="7"><path d="M400 1560 L680 1560 L640 1760 L440 1760 Z" fill="#f4f4f4"/>'
          '<ellipse cx="540" cy="1520" rx="200" ry="60" fill="#ffffff"/><rect x="420" y="1240" width="240" height="250" rx="20" fill="#f4f4f4"/></g>')
    s += '<g stroke="#111" stroke-width="5"><rect x="820" y="1180" width="90" height="110" rx="10" fill="#c9ced6"/><circle cx="865" cy="1240" r="34" fill="#ffffff"/></g>'
    legs = [((-70, -60), (-50, 40)), ((70, -60), (50, 40))]
    jeans = '<path d="M-110 26 C-60 10 60 10 110 26 L104 60 L-104 60 Z" fill="#3c4a8a" stroke="#111" stroke-width="5"/>'      # pants round the ankles
    k = math.sin(t * 9)
    jak = W.jak_stand("smirk" if t < d * 0.6 else "alert", 540, 1760, 1.15, legs=legs,
                      arms=[((-90, -200), (-20, -250)), ((90, -200), (24, -250 + 4 * k))], top=phone(0, -270, 0, 1.0) + jeans, paws_front=True)
    fly = "".join(f'<circle cx="{540 + 260 * math.cos(t * 7 + i * 2):.0f}" cy="{1000 + 120 * math.sin(t * 9 + i):.0f}" r="7" fill="#111"/>' for i in range(3))
    knock = pop("*KNOCK KNOCK*", 540, 760, 64, "#ffffff", -6) if t > d * 0.6 else ""
    return finish(B.frame(s + jak + fly, knock, shake=6 * math.sin(t * 70) if t > d * 0.6 else 0), 47.12 + 500 * min(1, t / d), "#39ff88", True)

def sh_subway(t, d):         # commute home: the trade dumps
    s = subway_bg(t)
    sway = 6 * math.sin(t * 5)
    jak = W.jak_stand("panic", 560, 1760, 1.15, arms=[((-80, -300), (-60, -420)), ((90, -200), (40, -250))],
                      top=phone(40, -270, 0, 1.0, "#ff3b5c"), rot=sway * 0.3, paws_front=True)
    strap = '<path d="M500 330 L500 500" stroke="#c9ced6" stroke-width="8"/><circle cx="500" cy="520" r="22" fill="none" stroke="#111" stroke-width="8"/>'
    bal = 547.12 * (1 - min(1, t / d)) + 0.0
    return finish(B.frame(s + strap + jak, "", tint="rgba(30,30,60,0.15)"), bal, "#ff3b5c", False)

def sh_3am(t, d):            # 3 AM grind at home
    body = tiny_room(night=True)
    x, y = P(120, 420, 0)
    mons = ""
    for k in range(3):
        mx, my = 430 + k * 120, 640 - k * 10
        mons += f'<rect x="{mx - 55:.0f}" y="{my - 80:.0f}" width="110" height="80" fill="#39ff88" stroke="#111" stroke-width="5" opacity="0.9"/>'
    body += '<rect x="330" y="680" width="440" height="40" fill="#5a4a3c" stroke="#111" stroke-width="5"/>' + mons
    jak = CH.jak_back(t * 3, 0.35, x=600, y=1180, sc=0.95)
    cx, cy = P(330, 420, 0)
    return finish(B.frame(body + jak + alarm_clock(cx + 40, cy - 10, t, ringing=False, txt="3:00"), "", tint="rgba(10,10,40,0.35)", zoom=1.05, zc=(560, 900)), 0.0, "#ff3b5c", False)

def sh_calendar(t, d):
    return finish(B.frame(calendar(t, d), ""), None, ban=True)

def sh_gold(t, d):
    return B.frame(phone_gold(t), "")

def sh_eyes(t, d):
    return B.frame(eyes_gold(t), "")

def sh_quit(t, d):           # makes it rain on the boss
    body = office_room() + desk_front(560, 1150)
    cyc = (t / 0.3) % 1
    arm = ((110, -300), (190, -380)) if cyc < 0.5 else ((120, -240), (230, -230))
    jak = W.jak_stand("win", 560, 1090, 1.0, arms=[((-90, -300), (-120, -400)), arm], top=W.gold_chain())
    bills = "".join(cash_stack(600 + (t * 900 + k * 140) % 420, 820 + 120 * math.sin(k + t * 4), k * 40 + t * 300, 0.9) for k in range(5))
    bossg = CH.wrap(boss("shock"), 960, 1300, 0.78)
    return finish(B.frame(body + jak + bossg + bills, pop("I QUIT", 300, 720, 110, "#39ff88", -12), shake=4 * math.sin(t * 50)), 4200000, "#39ff88", True)

def sh_penthouse(t, d):      # rich: penthouse, girls on the bed
    svg = B._render_frame(3.0 + t)
    return finish(svg, 4200000 + 3000 * math.sin(t * 3), "#39ff88", True)

def sh_rain(t, d):           # cheer, bong rip, make it rain
    svg = B._render_frame(7.1 + t * 1.2)
    return finish(svg, 4200000 + 69000 * min(1, t / d), "#39ff88", True)

def sh_walk(t, d):
    return finish(W.sh_rich(t, d), 4269000, "#39ff88", True)

def sh_end(t, d):            # 5:00 AM alarm again... smashes it with a stack of cash, back to sleep
    svg = B._render_frame(25.4 + t)
    hit = t > d * 0.5
    over = alarm_clock(560, 1020, t, ringing=not hit, broken=hit)
    if not hit:
        over += cash_stack(560 + 300 * (1 - t / (d * 0.5)), 900, 360 * t, 1.4)
    return finish(svg[:svg.rindex("</svg>")] + over + "</svg>", 4269000, "#39ff88", True)

SHOTS = [(4, sh_alarm), (8, sh_cubicle), (5, sh_toilet), (5, sh_subway), (6, sh_3am), (6, sh_calendar), (3, sh_gold), (3, sh_eyes),
         (6, sh_quit), (7, sh_penthouse), (8, sh_rain), (7, sh_walk), (5, sh_end)]
CROP = {}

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
    for (i, u, d) in sorted(set(plan)):
        open(f"{OUT}/s{i:02d}_{u:07.4f}.svg", "w").write(SHOTS[i][1](u, d))
    json.dump({"plan": plan, "total": total}, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(set(plan)), "seconds", round(total, 2))

if __name__ == "__main__":
    render_all()
