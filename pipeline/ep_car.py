"""Brerjak ep03 'The Car Died' (based on ep02 v2 'Rent Day') - emotional suspense + a season goal.
Goal board ($1,000,000 / mom's house) -> landlord knocks that get louder -> counting coins one by one -> dream ->
deadline eviction ('$1,200 BY FRIDAY') -> splash -> unpaid overtime -> thumb hovering over BUY (music ducks) ->
+12% HOPE (smile) -> freeze... flips red (music cuts to silence) -> tears -> under the goal board: 'I'M NOT DONE.' ->
cliffhanger '4 DAYS LEFT'."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import ep_rent as R
import detail as DT

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_car")
os.makedirs(OUT, exist_ok=True)
GOAL = 1_000_000

def goal_bar(bal):
    p = max(0.0, bal / GOAL)
    w = max(6, 560 * min(1, p * 400))            # visually exaggerated so tiny progress is visible
    return ('<g transform="translate(540,330)">'
            '<rect x="-300" y="-26" width="600" height="52" rx="26" fill="#0b0f22" fill-opacity="0.85" stroke="#111" stroke-width="5"/>'
            f'<rect x="-290" y="-16" width="{w:.0f}" height="32" rx="16" fill="#f2c230"/>'
            f'<text x="0" y="9" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">GOAL $1,000,000 — {p * 100:.4f}%</text></g>')

def vignette(a):
    return (f'<defs><radialGradient id="vg" cx="50%" cy="50%" r="70%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{a:.2f}"/></radialGradient></defs>'
            '<rect x="0" y="0" width="1080" height="1920" fill="url(#vg)"/>')

def finish(svg, bal=None, col="#ff3b5c", up=False, ban=True, vig=0.0):
    extra = vignette(vig) if vig > 0 else ""
    if bal is not None:
        extra += E.hud(bal, col, up) + goal_bar(bal)
    if ban:
        extra += E.banner(R.BANNER).replace('y="232"', 'y="372"').replace('y="286"', 'y="426"')
    return svg[:svg.rindex("</svg>")] + extra + "</svg>"

# ---------- the goal board ----------
def goal_board(t, crossed=0):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#4a4038"/>'
    s += DT.crack_lw(0, 0)  # (no-op placement, keeps style import warm)
    s += ('<g stroke="#111" stroke-width="10"><rect x="110" y="520" width="860" height="760" rx="14" fill="#b88a5a"/>'
          '<rect x="140" y="550" width="800" height="700" fill="#c99d6c" stroke-width="4"/></g>')
    for k in range(40):                                                    # cork dots
        s += f'<circle cx="{160 + (k * 97) % 760}" cy="{570 + (k * 53) % 660}" r="3" fill="#a07a4c"/>'
    def photo(x, y, rot, inner, cap):
        return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="5"><rect x="-130" y="-120" width="260" height="250" fill="#f4f1ea"/>'
                f'<rect x="-112" y="-104" width="224" height="170" fill="#8fd3ff"/>{inner}'
                f'<text x="0" y="104" text-anchor="middle" font-family="Comic Sans MS, Marker Felt, cursive" font-size="24" fill="#111" stroke="none">{cap}</text>'
                '<circle cx="0" cy="-112" r="10" fill="#e0304a"/></g>')
    house = ('<path d="M-70 60 L-70 -10 L0 -70 L70 -10 L70 60 Z" fill="#f4f1ea"/><path d="M-80 -6 L0 -80 L80 -6" fill="none" stroke-width="7"/>'
             '<rect x="-16" y="16" width="32" height="44" fill="#6b4a33"/><rect x="-54" y="0" width="26" height="22" fill="#ffe14d"/><rect x="28" y="0" width="26" height="22" fill="#ffe14d"/>')
    car = '<path d="M-100 40 L-90 10 L-30 0 L10 -30 L70 -28 L100 10 L104 40 Z" fill="#b6ff3a"/><circle cx="-56" cy="40" r="18" fill="#2b2b35"/><circle cx="64" cy="40" r="18" fill="#2b2b35"/>'
    tower = '<rect x="-30" y="-80" width="60" height="140" fill="#2b3a66"/>' + "".join(f'<rect x="{-22 + (k % 3) * 16}" y="{-70 + (k // 3) * 22}" width="8" height="12" fill="#ffd76a"/>' for k in range(15))
    s += photo(300, 760, -6, house, "MOM'S HOUSE") + photo(780, 760, 5, car, "SUPERCAR") + photo(540, 1060, -2, tower, "PENTHOUSE")
    s += ('<path d="M300 650 L540 950 L780 650" fill="none" stroke="#e0304a" stroke-width="4"/>'
          '<text x="540" y="640" text-anchor="middle" font-family="Comic Sans MS, Marker Felt, cursive" font-weight="bold" font-size="76" fill="#c0392b" '
          'stroke="#111" stroke-width="2" transform="rotate(-4 540 640)">$1,000,000</text>')
    # tally marks "DAY 1"
    s += '<text x="900" y="1220" text-anchor="end" font-family="Comic Sans MS, cursive" font-size="40" fill="#111">DAY 1</text>'
    return s

def candle_light(t):
    f = 0.85 + 0.15 * math.sin(t * 13)
    return (f'<ellipse cx="540" cy="1500" rx="520" ry="380" fill="#ffd76a" opacity="{0.16 * f:.2f}"/>'
            '<g stroke="#111" stroke-width="5"><rect x="510" y="1420" width="60" height="110" fill="#f4f1ea"/>'
            f'<path d="M540 1420 C520 {1390 - 10 * f:.0f} 540 {1360 - 14 * f:.0f} 552 1400 Z" fill="#ffb020"/></g>')

# ---------- phone suspense ----------
def phone_frame(inner, bg="#0b1020", outer="#1a1d2e"):
    return (f'<rect x="0" y="0" width="1080" height="1920" fill="{outer}"/>'
            '<g stroke="#111" stroke-width="10"><rect x="190" y="300" width="700" height="1360" rx="80" fill="#111"/>'
            f'<rect x="228" y="380" width="624" height="1200" rx="30" fill="{bg}"/></g>' + inner)

def candles(vals, col_fn):
    s = ""
    for i, h in enumerate(vals):
        x = 270 + i * 64
        s += f'<rect x="{x}" y="{1300 - h:.0f}" width="40" height="{max(h, 20):.0f}" fill="{col_fn(i)}" stroke="#111" stroke-width="4"/>'
    return s

def sh_hover(t, d):          # thumb trembling over BUY - all in?
    jit = 4 * math.sin(t * 60)
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             '<text x="540" y="580" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">$0.0000042</text>'
             + candles([60, 80, 70, 90, 85, 100, 95, 110, 105], lambda i: "#39ff88" if i % 2 else "#ff3b5c")
             + '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#39ff88"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="78" fill="#111">BUY</text>'
             '<text x="540" y="1350" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffffff">AMOUNT: $3.17 (ALL IN)</text>')
    paw = (f'<g transform="translate({600 + jit:.0f},{1600 - 60 * min(1, t / d):.0f})" stroke="#111" stroke-width="8">'
           '<path d="M-80 400 L-60 40 C-60 -10 60 -10 60 40 L80 400 Z" fill="#7b8cff"/><ellipse cx="0" cy="20" rx="70" ry="60" fill="#f4efe6"/>'
           '<ellipse cx="-10" cy="-40" rx="22" ry="40" fill="#f4efe6"/></g>')
    sweat = CH.sweat(5, t, hx=820, hy=700)
    return B.frame(phone_frame(inner) + paw + sweat, pop("all in...?", 540, 260, 70, "#ffffff", -4), shake=2 * math.sin(t * 50))

def sh_hope(t, d):           # it PUMPS +12%... he smiles
    k = min(1, t / (d * 0.6))
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             f'<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#39ff88">+{12 * k:.1f}%</text>'
             + candles([60, 80, 70, 90, 85, 100, 95, 110, 110 + 260 * k], lambda i: "#39ff88"))
    s = phone_frame(inner, outer="#0d2a17")
    s += pop("WE'RE SO BACK", 540, 1050, 92, "#39ff88", -8) if k >= 1 else ""
    return B.frame(s, "")

def sh_smile(t, d):          # punch-in: first smile of the episode (green on his shades)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0d2a17"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1000 L{540 + 1400 * math.cos(a):.0f} {1000 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.08"/>'
    s += f'<g transform="translate(540,1050) scale(3.3)" stroke="#111" stroke-width="9">' + PR.SH.EAR_L + PR.SH.EAR_R_UP + PR.SH.HEAD + sface("win") + '</g>'
    return B.frame(s, "")

def sh_flip(t, d):           # freeze... then it flips. red. silence.
    frozen = t < d * 0.45
    if frozen:
        inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
                 '<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#39ff88">+12.0%</text>'
                 + candles([60, 80, 70, 90, 85, 100, 95, 110, 370], lambda i: "#39ff88")
                 + '<circle cx="540" cy="1450" r="46" fill="none" stroke="#9aa3c7" stroke-width="10" stroke-dasharray="80 220"/>'
                 '<text x="540" y="1540" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#9aa3c7">reconnecting...</text>')
        s = phone_frame(inner, outer="#141414")
        return B.frame(s, "", tint="rgba(0,0,0,0.25)")
    s = phone_frame(R.phone_rekt(1).split('</g>', 1)[1] if False else "", outer="#2a0c12")
    return B.frame(R.phone_rekt(min(1, (t - d * 0.45) / 0.3)), "", shake=10 * math.sin(t * 80))

def sh_notdone(t, d):        # under the goal board at night, crying -> determined
    s = goal_board(t) + candle_light(t)
    turn = t > d * 0.55
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    face = "deadpan" if turn else "panic"
    jak = W.jak_stand(face, 540, 1760, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = pop("I'M NOT DONE.", 540, 1330, 96, "#ffffff", -3) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1100)), 0.31, vig=0.55)

def sh_goal_open(t, d):      # cold open: the goal board, DAY 1, slow push-in
    s = goal_board(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    return finish(B.frame(s + jak, pop("THE GOAL", 540, 1390, 110, "#f2c230", -4), zoom=1.0 + 0.12 * t / d, zc=(540, 900)), 3.17, vig=0.45)

def sh_landlord2(t, d):      # knocks get louder each beat
    n = min(3, int(t / (d / 3)) + 1)
    body = E.tiny_room(t=t) + R.studio_door(t, bang=False) + R.blanket_lump(t)
    x, y = P(180, 0, 300)
    sizes = [50, 78, 120]
    txt = "".join(pop("BANG" + ("!" * (k + 1)), x + 100 + 60 * k, y + 260 + 90 * k, sizes[k], "#ffffff" if k < 2 else "#ff3b5c", -10 + 8 * k) for k in range(n))
    if n == 3:
        txt += pop("RENT!!!", 700, 1250, 90, "#ff3b5c", 6)
    return finish(B.frame(body + DT.studio_fg(t), txt, shake=(2 + 4 * n) * math.sin(t * 60), zoom=1.05 + 0.04 * n, zc=(420, 900)), 3.17, vig=0.2 + 0.1 * n)

def sh_counting(t, d):       # counting coins one... by... one
    k = min(1, t / (d * 0.8))
    amt = [0.25, 0.50, 1.10, 1.85, 2.60, 3.17][min(5, int(k * 6))]
    body = R.kitchen(t) + R.coins(t, 1 + int(k * 6))
    jak = W.jak_stand("deadpan", 760, 1560, 1.15, arms=[((-90, -200), (-40, -160)), ((96, -210), (150, -180))])
    gag = (R.moth(t) if k >= 1 else "") + pop(f"${amt:.2f}", 1000, 800, 64, "#ffe14d", -8)
    return finish(B.frame(body + jak + gag, ""), amt)

def sh_deadline(t, d):       # the eviction notice: $1,200 BY FRIDAY
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#6b4a33"/>'
    for y in range(0, 2000, 140):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#5a3e2b" stroke-width="6"/>'
    s += ('<g transform="translate(540,1000) rotate(-3)" stroke="#111" stroke-width="8"><rect x="-340" y="-440" width="680" height="880" fill="#f4f1ea"/>'
          '<text x="0" y="-320" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="72" fill="#c0392b" stroke="none">EVICTION</text>'
          '<text x="0" y="-240" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="56" fill="#c0392b" stroke="none">NOTICE</text>'
          '<text x="0" y="-80" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">Pay $1,200</text>'
          '<text x="0" y="0" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">by FRIDAY</text>'
          '<text x="0" y="80" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">or GET OUT.</text>'
          '<text x="0" y="300" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="34" fill="#111" stroke="none">- the landlord :)</text>'
          '<rect x="-60" y="-470" width="120" height="50" fill="#d8c49c" opacity="0.8"/></g>')
    return finish(B.frame(s, pop("POP!", 540, 470, 120, "#ffffff", -12) if t < 0.45 else "", zoom=1.0 + 0.15 * t / d, zc=(540, 960)), 3.17, vig=0.4)

def sh_cliff(t, d):          # cliffhanger
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    a = (t * 3) % (2 * math.pi)
    s += ('<g transform="translate(540,900)" stroke="#111" stroke-width="12"><circle r="300" fill="#f4f1ea"/>'
          f'<path d="M0 0 L{200 * math.sin(a):.0f} {-200 * math.cos(a):.0f}" stroke-width="14"/><path d="M0 0 L0 -140" stroke-width="18"/>'
          '<circle r="20" fill="#111"/></g>')
    s += '<text x="540" y="1420" text-anchor="middle" font-family="Arial Black" font-size="120" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">4 DAYS LEFT</text>'
    s += '<text x="540" y="1520" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff">until the rent is due...</text>'
    return finish(B.frame(s, ""), 0.31, ban=False, vig=0.5)

def _rfinish(svg, bal=None, col="#ff3b5c", up=False, ban=True, dream=None):
    return finish(svg, bal, col, up, ban)
R.finish = _rfinish

# ======================= ep03 'The Car Died' =======================
# 3 DAYS LEFT (callback) -> sell the clunker for exactly the rent -> buyer offers $1,200 (HOPE, smile) -> drives it across
# town, it sputters louder and louder -> dashboard: temp in the red -> *CLUNK* silence, it dies on the freeway -> dreams of a
# supercar on the shoulder -> walks 6 miles to work in the rain (bird poops on him) -> late again, pay docked -> mechanic:
# $1,450, car worth $200 -> tears -> 'I'M NOT DONE.' -> cliffhanger: 2 DAYS LEFT ...and she wants dinner.
JF = "#f4efe6"

def board2(t):
    s = goal_board(t).replace(">DAY 1<", ">DAY 2<")
    s += ('<g transform="translate(240,1170) rotate(-8)" stroke="#111" stroke-width="4"><rect x="-90" y="-60" width="180" height="120" fill="#ff8fb1"/>'
          '<text x="0" y="-12" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#111" stroke="none">RENT:</text>'
          '<text x="0" y="30" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#c0392b" stroke="none">$1,200</text>'
          '<circle cx="0" cy="-52" r="8" fill="#e0304a"/></g>')
    s += ('<g transform="translate(850,1150) rotate(7)" stroke="#111" stroke-width="4"><rect x="-100" y="-66" width="200" height="132" fill="#ffe14d"/>'
          '<text x="0" y="-16" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="28" fill="#111" stroke="none">SELL THE</text>'
          '<text x="0" y="24" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="28" fill="#111" stroke="none">CAR?!</text>'
          '<circle cx="0" cy="-58" r="8" fill="#e0304a"/></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += ('<g stroke="#111" stroke-width="5"><path d="M60 1340 L60 1390" stroke-width="6"/><circle cx="60" cy="1400" r="14" fill="#bfc6d0"/>'
          '<path d="M60 1414 L60 1460 L74 1460 M60 1444 L72 1444" fill="none" stroke-width="6"/></g>')          # car key on a hook
    return s

def sh_open(t, d):            # callback: 3 DAYS LEFT under the goal board
    s = board2(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    return finish(B.frame(s + jak, pop("3 DAYS LEFT.", 540, 1400, 104, "#ff3b5c", -4), zoom=1.0 + 0.12 * t / d, zc=(540, 1000)), 0.31, vig=0.45)

def parking_lot(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8a8172"/>'
    for y in range(480, 1150, 170):                                     # apartment block: windows + balconies
        for x in range(30, 1080, 260):
            s += f'<rect x="{x}" y="{y}" width="120" height="110" fill="#9fb4c8" stroke="#111" stroke-width="5"/><path d="M{x + 60} {y} L{x + 60} {y + 110}" stroke="#111" stroke-width="4"/>'
            s += f'<rect x="{x - 20}" y="{y + 110}" width="160" height="16" fill="#6e665a" stroke="#111" stroke-width="4"/>'
    s += DT.crack_free(220, 500) + DT.crack_free(760, 700) + DT.crack_free(980, 520)
    for k, (x, c) in enumerate([(70, "#c0392b"), (110, "#f2c230"), (150, "#7b8cff"), (850, "#eeeeee"), (890, "#ff8fb1")]):   # laundry
        s += f'<path d="M{x} 630 l26 0 l6 40 l-38 0 Z" fill="{c}" stroke="#111" stroke-width="3"/>'
    s += '<path d="M40 626 L200 626 M830 626 L960 626" stroke="#111" stroke-width="3"/>'
    s += DT.npc_stand(610, 960, 0.55, coat="#a0a6ae", mood="laugh", hair="#888888")       # neighbour on the balcony laughing
    s += '<rect x="520" y="900" width="190" height="60" fill="#6e665a" stroke="#111" stroke-width="5"/>'
    s += ('<g stroke="#111" stroke-width="5"><rect x="840" y="980" width="200" height="90" fill="#f4f1ea"/>'
          '<text x="940" y="1018" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#c0392b" stroke="none">NO PARKING</text>'
          '<text x="940" y="1050" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">(you know who)</text></g>')
    s += '<path d="M-100 1150 L1200 1150 L1200 2100 L-100 2100 Z" fill="#4a4d55" stroke="#111" stroke-width="6"/>'
    for x in range(-60, 1200, 300):
        s += f'<path d="M{x} 1160 L{x - 120} 2100" stroke="#e8e8e8" stroke-width="10"/>'
    s += '<ellipse cx="700" cy="1620" rx="170" ry="30" fill="#2b2a28" opacity="0.6"/>'
    return s

def sh_forsale(t, d):         # MINT CONDITION... the bumper falls off
    fell = t > d * 0.55
    s = parking_lot(t)
    car = DT.clunker(430, 1500, 1.05, t, sign=True, bumper=not fell, bounce=False)
    if fell:
        car += ('<g transform="translate(800,1560) rotate(14)" stroke="#111" stroke-width="5"><rect x="-26" y="-20" width="52" height="40" rx="6" fill="#bfc6d0"/>'
                '<path d="M-20 -16 L20 16 M20 -16 L-20 16" stroke="#8a8f98" stroke-width="8"/></g>')
    rag = 20 * math.sin(t * 18)
    jak = W.jak_stand("deadpan" if fell else "smirk", 930, 1640, 0.92,
                      arms=[((-90, -200), (-150 + rag, -260)), ((80, -196), (80, -100))],
                      top=f'<rect x="{-176 + rag:.0f}" y="-290" width="56" height="40" rx="8" fill="#ffe14d"/>')
    fg = DT.trash_bag(110, 1900, 1.0) + DT.bill_paper(330, 1880, -12, "PARKING TICKET") + DT.trash_can(1000, 1930, t)
    txt = pop("MINT CONDITION", 470, 1080, 72, "#39ff88", -6) if not fell else pop("*CLANK*", 760, 1380, 90, "#ffffff", 8)
    return finish(B.frame(s + car + jak + fg, txt, zoom=1.0 + 0.04 * t / d, zc=(540, 1300)), 0.31, vig=0.15)

def bubble(y, txt, me, k):
    if k <= 0:
        return ""
    w = 30 + 21 * len(txt)
    x = 820 - w if me else 260
    col, tc = ("#2f6bff", "#ffffff") if me else ("#e8e8ee", "#111")
    return (f'<rect x="{x}" y="{y}" width="{w}" height="80" rx="30" fill="{col}" stroke="#111" stroke-width="4"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + 52}" text-anchor="middle" font-family="Arial Black" font-size="32" fill="{tc}">{txt}</text>')

def sh_offer(t, d):           # the buyer: $1,200 cash. exactly the rent.
    n = int(t / (d / 5)) + 1
    msgs = [("car still for sale?", False), ("YES!!!", True), ("$1,200 cash.", False), ("bring it by 9am", False), ("OMW", True)]
    inner = ('<rect x="228" y="380" width="624" height="110" fill="#1d2340"/>'
             '<circle cx="300" cy="435" r="30" fill="#9aa3b0" stroke="#111" stroke-width="4"/>'
             '<text x="350" y="448" font-family="Arial Black" font-size="34" fill="#ffffff">BUYER (Craig)</text>')
    for i, (m, me) in enumerate(msgs):
        inner += bubble(540 + i * 120, m, me, n - i)
    s = phone_frame(inner, outer="#0d2a17")
    txt = pop("EXACTLY THE RENT!!", 540, 1250, 68, "#39ff88", -6) if n >= 5 else ""
    return B.frame(s, txt)

def sh_smile2(t, d):          # punch-in: hope
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0d2a17"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1000 L{540 + 1400 * math.cos(a):.0f} {1000 + 1400 * math.sin(a):.0f}" stroke="#f2c230" stroke-width="30" opacity="0.1"/>'
    s += DT.jak_head(540, 1080, 3.2, sface("win"))
    for k in range(6):
        y = 1500 + 120 * math.sin(k * 1.3) - (t * 400 + k * 90) % 500
        s += f'<text x="{150 + k * 160}" y="{y + 300:.0f}" font-family="Arial Black" font-size="64" fill="#39ff88" stroke="#111" stroke-width="5" paint-order="stroke">$</text>'
    return B.frame(s, "")

def sh_drive(t, d):           # driving it across town... putt... putt... BANG
    n = min(3, int(t / (d / 4)))
    face = ["win", "smirk", "alert", "panic"][n]
    head = DT.jak_head(50, -150, 0.5, sface(face))
    s = DT.freeway(t, 1.0)
    s += DT.grey_car(-300 + 1900 * (t / d), 1210, 0.7)
    s += DT.clunker(520, 1480, 1.0, t, head=head, smoke=1 + 2 * n)
    s += DT.freeway_fg(t)
    words = ["putt", "putt putt", "PUTT-PUTT", "*BANG*"]
    sizes = [48, 64, 84, 120]
    txt = "".join(pop(words[k], 290 + 30 * k, 1270 - 130 * k, sizes[k], "#ffffff" if k < 3 else "#ff3b5c", -12 + 6 * k) for k in range(n + 1))
    if t < d * 0.3:
        txt += pop("OMW TO GET PAID", 620, 640, 64, "#39ff88", -4)
    return finish(B.frame(s, txt, shake=(1 + 3 * n) * math.sin(t * 70), zoom=1.0 + 0.08 * t / d, zc=(520, 1350)),
                  1200.31, "#39ff88", up=True, vig=0.1 + 0.12 * n)

def sh_dash(t, d):            # dashboard: temp needle into the red, check engine blinking
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1f1d24"/>'
    s += DT.freeway(t * 0.6, 1.0).replace('<rect x="-100" y="-100" width="1300" height="2200" fill="#8b929c"/>', '<rect x="-100" y="-100" width="1300" height="2200" fill="#8b929c"/>', 1)
    for k in range(5):                                                    # steam over the hood
        ph = (t * 1.2 + k / 5) % 1
        s += f'<circle cx="{200 + k * 170 + 30 * math.sin(t * 3 + k):.0f}" cy="{960 - 300 * ph:.0f}" r="{50 + 80 * ph:.0f}" fill="#e8e8ee" opacity="{0.8 * (1 - ph):.2f}"/>'
    s += ('<path d="M-100 940 C200 880 880 880 1180 940 L1180 2100 L-100 2100 Z" fill="#4a4048" stroke="#111" stroke-width="8"/>'
          '<path d="M-100 0 L-100 2100 L60 2100 L200 940 L120 420 Z" fill="#2b2730" stroke="#111" stroke-width="8"/>'
          '<path d="M1180 0 L1180 2100 L1020 2100 L880 940 L960 420 Z" fill="#2b2730" stroke="#111" stroke-width="8"/>')
    a = -70 + 140 * min(1, t / (d * 0.8))
    s += ('<g transform="translate(360,1160)" stroke="#111" stroke-width="8"><circle r="150" fill="#f4f1ea"/>'
          '<path d="M60 -140 A150 150 0 0 1 150 -40 L110 -30 A110 110 0 0 0 44 -102 Z" fill="#ff3b5c" stroke-width="4"/>'
          '<text x="-100" y="-50" font-family="Arial Black" font-size="34" fill="#111" stroke="none">C</text>'
          '<text x="96" y="-60" font-family="Arial Black" font-size="34" fill="#111" stroke="none">H</text>'
          '<text x="0" y="90" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#111" stroke="none">TEMP</text>'
          f'<path d="M0 0 L{120 * math.sin(math.radians(a)):.0f} {-120 * math.cos(math.radians(a)):.0f}" stroke="#c0392b" stroke-width="10"/><circle r="16" fill="#111"/></g>')
    on = int(t * 6) % 2 == 0
    s += (f'<g transform="translate(740,1120)" stroke="#111" stroke-width="6"><rect x="-120" y="-80" width="240" height="160" rx="20" fill="#2b2730"/>'
          f'<path d="M-70 30 L-70 -20 L-40 -20 L-30 -40 L30 -40 L40 -20 L70 -20 L70 30 Z" fill="{"#ff9a1a" if on else "#5a4020"}"/>'
          f'<circle cx="0" cy="0" r="120" fill="#ff9a1a" opacity="{0.25 if on else 0:.2f}" stroke="none"/></g>'
          '<text x="740" y="1270" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ff9a1a">CHECK ENGINE</text>')
    s += DT.sticky(860, 1340, 8) + '<text x="890" y="1370" text-anchor="middle" font-family="Comic Sans MS" font-size="12" fill="#111" transform="rotate(8 890 1370)">RENT!</text>'
    sw = 14 * math.sin(t * 5)
    s += (f'<g transform="translate(540,500) rotate({sw:.0f})" stroke="#111" stroke-width="5"><path d="M0 0 L0 150"/>'
          '<path d="M-30 150 L30 150 L0 300 Z" fill="#ff7a1a"/><path d="M-10 150 L-20 120 M10 150 L20 120" stroke="#2fae6a" stroke-width="8"/></g>')
    s += '<circle cx="540" cy="2050" r="560" fill="none" stroke="#111" stroke-width="80"/><circle cx="540" cy="2050" r="560" fill="none" stroke="#3a3540" stroke-width="64"/>'
    jit = 4 * math.sin(t * 50)
    for x in (230, 850):
        s += f'<ellipse cx="{x + jit:.0f}" cy="1560" rx="70" ry="60" fill="{JF}" stroke="#111" stroke-width="8"/>'
    return B.frame(s, pop("no no no no...", 540, 1460, 76, "#ffffff", -5), shake=3 * math.sin(t * 60), tint="rgba(0,0,0,0.15)")

def sh_dies(t, d):            # *CLUNK*. silence. it's dead.
    head = DT.jak_head(50, -150, 0.5, sface("panic"))
    s = DT.freeway(0, 0.0)
    car = DT.clunker(470, 1480, 1.0, t, head=head, hubcap=False, bounce=False)
    smoke = DT.engine_smoke(760, 1380, t, 7, 1.0)
    hx = 700 + 700 * (t / d)
    hub = (f'<g transform="translate({hx:.0f},1600) rotate({t * 500:.0f})" stroke="#111" stroke-width="5"><circle r="26" fill="#bfc6d0"/>'
           '<path d="M-20 0 L20 0 M0 -20 L0 20" stroke-width="4"/></g>')
    early = t < 0.5
    txt = pop("*CLUNK*", 540, 900, 150, "#ffffff", -8) if early else pop("...", 540, 960, 120, "#ffffff", 0)
    return finish(B.frame(s + car + smoke + hub + DT.freeway_fg(0, 0.0), txt, shake=(14 * math.sin(t * 90) if early else 0),
                          tint="rgba(20,20,30,0.35)"), 0.31, vig=0.5)

def sh_dream2(t, d):          # on the shoulder, dreaming of a supercar
    s = DT.freeway(0, 0.0)
    car = DT.clunker(360, 1500, 0.9, t, hubcap=False, bounce=False) + DT.engine_smoke(620, 1420, t, 5, 0.6)
    jak = W.jak_stand("smirk", 900, 1790, 0.95, arms=[((-90, -200), (-40, -160)), ((96, -280), (60, -330))])
    cl = R.cloud_svg((880, 1140)).replace('<circle cx="560" cy="1000"', '<circle cx="560" cy="1000"')
    cloud = f'<g transform="translate(0,140)">{cl}</g>'
    a = 0.5 + 0.5 * math.sin(t * 8)
    dream = (f'<g transform="translate(560,880) scale(0.55)">' + R.supercar(0, 0) + '</g>'
             + DT.jak_head(590, 790, 0.4, sface("win"))
             + "".join(f'<path d="M{x} {y} l10 -26 l10 26 l26 10 l-26 10 l-10 26 l-10 -26 l-26 -10 Z" fill="#ffe14d" stroke="#111" stroke-width="3" opacity="{a:.2f}"/>'
                       for x, y in [(330, 720), (780, 700), (420, 1000), (720, 1010)]))
    txt = pop("someday...", 560, 1110, 56, "#ff4fa0", -4)
    return finish(B.frame(s + car + DT.freeway_fg(0, 0.0) + jak + cloud + dream, txt, tint="rgba(20,20,40,0.2)"), 0.31)

def sh_walk(t, d):            # 6 miles to work in the rain... a bird poops on him
    s = DT.storefronts(t)
    s += DT.hydrant_dog(130, 1330, t)
    for k, x0 in enumerate((980, 1400)):
        s += DT.npc_stand(x0 - 500 * (t / d), 1330, 0.8, umbrella=True, coat=["#7c838d", "#6b6560"][k], mood="meh")
    ph = int(t * 6) % 2
    legs = [((-30, -40), (-64, 40)), ((30, -40), (52, 34))] if ph else [((-30, -40), (-52, 34)), ((30, -40), (64, 40))]
    hit = t > d * 0.62
    paper = ('<g stroke="#111" stroke-width="5"><path d="M-110 -400 C-60 -440 60 -440 110 -400 L100 -380 C40 -404 -40 -404 -100 -380 Z" fill="#d9d4c4"/>'
             '<path d="M-60 -404 L50 -406" stroke-width="3"/></g>')
    if hit:
        paper += '<path d="M-10 -430 C-30 -420 -24 -400 -4 -404 C10 -390 30 -404 20 -420 C24 -440 0 -446 -10 -430 Z" fill="#ffffff" stroke="#111" stroke-width="4"/>'
    x = 420 + 160 * (t / d)
    jak = W.jak_stand("panic" if hit else "deadpan", x, 1560, 1.0, legs=legs,
                      arms=[((-110, -282), (-90, -380)), ((110, -282), (90, -380))], top=paper)
    bx = -100 + 1400 * (t / d)
    s2 = DT.bird(bx, 560 + 30 * math.sin(t * 4), t, 1.2)
    if d * 0.45 < t < d * 0.62:
        k = (t - d * 0.45) / (d * 0.17)
        s2 += f'<ellipse cx="{x:.0f}" cy="{600 + 460 * k:.0f}" rx="12" ry="16" fill="#ffffff" stroke="#111" stroke-width="3"/>'
    txt = pop("SPLAT!", x + 150, 940, 90, "#ffffff", 8) if hit else pop("6 MILES. IN THE RAIN.", 540, 1120, 62, "#ffffff", -4)
    return finish(B.frame(s + jak + s2 + W.rain(t) + DT.sidewalk_fg(t), txt, tint="rgba(30,40,70,0.25)"), 0.31, vig=0.2)

def sh_late(t, d):            # late. again. pay docked.
    body = E.office_room(t)
    drip = "".join(f'<path d="M{470 + k * 30} {1180 + (k % 3) * 70 + (t * 400 + k * 50) % 300:.0f} c-8 14 -8 24 0 25 c8 -1 8 -11 0 -25 Z" fill="#8ccbe6" stroke="#111" stroke-width="2"/>' for k in range(6))
    puddle = '<ellipse cx="540" cy="1580" rx="200" ry="34" fill="#8ccbe6" opacity="0.8" stroke="#111" stroke-width="4"/>'
    jak = W.jak_stand("deadpan", 540, 1580, 1.0, arms=[((-80, -196), (-84, -100)), ((80, -196), (84, -100))])
    bossg = CH.wrap(E.boss("yell"), 880, 1300, 0.78)
    k = min(1, t / 0.4)
    paper = (f'<g transform="translate(800,{1060 + (1 - k) * 200:.0f}) rotate(-8)" stroke="#111" stroke-width="5"><rect x="-120" y="-80" width="240" height="160" fill="#f4f1ea"/>'
             '<text x="0" y="-26" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#111" stroke="none">PAY DOCKED</text>'
             '<text x="0" y="40" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#c0392b" stroke="none">-$80</text></g>')
    clock = ('<g transform="translate(250,780)" stroke="#111" stroke-width="6"><rect x="-130" y="-60" width="260" height="120" rx="14" fill="#120707"/>'
             f'<text x="0" y="28" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="80" fill="#ff3b3b" stroke="none" opacity="{1 if int(t * 4) % 2 == 0 else 0.4}">9:47</text></g>')
    return finish(B.frame(body + clock + puddle + jak + drip + bossg + paper + DT.office_fg(t), pop("LATE. AGAIN.", 540, 620, 84, "#ff3b5c", -5),
                          zoom=1.02 + 0.04 * t / d, zc=(540, 1200)), 0.31)

def sh_garage(t, d):          # the mechanic: $1,450. the car is worth $200.
    s = DT.garage(t)
    car = DT.clunker(330, 1440, 0.9, t, hubcap=False, bumper=False, bounce=False) + DT.engine_smoke(560, 1360, t, 4, 0.45)
    k = min(1, t / (d * 0.6))
    mech = DT.mechanic(880, 1640, 1.0, t, "laugh" if k >= 1 else "smug")
    rec = DT.receipt(770, 1340, k)
    jak = W.jak_stand("panic" if k >= 1 else "alert", 500, 1780, 0.9,
                      arms=[((-110, -282), (-64, -356)), ((110, -282), (64, -356))], ears_up=True, paws_front=True)
    txt = pop("THAT'LL BE $1,450.", 540, 960, 76, "#ffffff", -5)
    if k >= 1:
        txt += pop("(CAR IS WORTH $200)", 400, 1200, 44, "#ffe14d", 6)
    return finish(B.frame(s + car + jak + mech + rec + DT.garage_fg(t), txt, shake=(6 * math.sin(t * 70) if k >= 1 else 0)), 0.31, vig=0.25)

def sh_notdone2(t, d):        # under the goal board: I'M NOT DONE.
    s = board2(t) + candle_light(t)
    s += ('<g transform="translate(300,1310) rotate(3)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#2f6bff"/>'
          '<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#fff" stroke="none">BUS PASS</text></g>')
    turn = t > d * 0.5
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), 0.31, vig=0.55)

def sh_cliff2(t, d):          # cliffhanger: 2 DAYS LEFT ... and she wants dinner
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    k = min(1, t / 0.35)
    sc = 0.6 + 0.4 * k
    s += (f'<g transform="translate(540,760) scale({sc:.2f})" stroke="#111" stroke-width="8"><rect x="-400" y="-150" width="800" height="300" rx="40" fill="#f4f1ea"/>'
          '<path d="M-300 -40 C-340 -90 -270 -120 -250 -70 C-230 -120 -160 -90 -200 -40 L-250 10 Z" fill="#ff4fa0" stroke-width="5"/>'
          '<text x="-170" y="-50" font-family="Arial Black" font-size="46" fill="#ff4fa0" stroke="none">IT\'S A MATCH!</text>'
          '<text x="-330" y="70" font-family="Arial" font-weight="bold" font-size="42" fill="#111" stroke="none">"dinner tomorrow? somewhere</text>'
          '<text x="-330" y="120" font-family="Arial" font-weight="bold" font-size="42" fill="#111" stroke="none">fancy ;)"</text></g>')
    s += '<text x="540" y="1180" text-anchor="middle" font-family="Arial Black" font-size="124" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">2 DAYS LEFT</text>'
    s += '<text x="540" y="1290" text-anchor="middle" font-family="Arial Black" font-size="50" fill="#ffffff">...and she wants dinner.</text>'
    s += '<text x="540" y="1380" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">balance: $0.31</text>'
    return finish(B.frame(s, ""), 0.31, ban=False, vig=0.5)

def _rfinish(svg, bal=None, col="#ff3b5c", up=False, ban=True, dream=None):
    return finish(svg, bal, col, up, ban)
R.finish = _rfinish

SHOTS = [(7, sh_open), (7, sh_forsale), (4, sh_offer), (2, sh_smile2), (8, sh_drive), (3, sh_dash), (4, sh_dies),
         (6, sh_dream2), (7, sh_walk), (5, sh_late), (7, sh_garage), (3, R.sh_cry), (8, sh_notdone2), (7, sh_cliff2)]
# audio envelope per shot: (gain, lowpass?) - hope swells on the offer, ducks on the dashboard, SILENCE at *CLUNK*,
# low-pass dream and tears, swells back at "I'M NOT DONE."
AUDIO = [(0.55, True), (0.9, False), (1.0, False), (1.0, False), (0.8, False), (0.35, True), (0.0, False),
         (0.3, True), (0.8, False), (0.9, False), (0.9, False), (0.25, True), (0.85, False), (1.0, False)]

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
    dreams = {}
    for (i, u, d) in sorted(set(plan)):
        r = SHOTS[i][1](u, d)
        key = f"{i:02d}_{u:07.4f}"
        if isinstance(r, tuple):
            _, svg, T = r
            # dream shots use ep_rent's finish (old HUD); add goal bar so it matches
            open(f"{OUT}/d{key}.svg", "w").write(B._render_frame(T))
            dreams[key] = 1
        else:
            svg = r
        open(f"{OUT}/s{key}.svg", "w").write(svg)
    json.dump({"plan": plan, "dreams": dreams, "cloud": R.CLOUD, "total": total, "bounds": bounds}, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(set(plan)), "seconds", round(total, 2))

def assemble():
    R.OUT = OUT
    R.assemble()

def audio(src, start, out):
    import numpy as np, wave
    d = json.load(open(f"{OUT}/plan.json"))
    w = wave.open(src); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    seg = a[int(start * sr): int((start + d["total"]) * sr)].copy()
    lp = seg.copy()
    k = 40
    ker = np.ones(k) / k
    for c in (0, 1):
        lp[:, c] = np.convolve(seg[:, c], ker, mode="same")
    gain = np.zeros(len(seg)); use_lp = np.zeros(len(seg))
    for (a0, b0, i) in d["bounds"]:
        g, l = AUDIO[i]
        gain[int(a0 * sr): int(b0 * sr)] = g
        use_lp[int(a0 * sr): int(b0 * sr)] = 1.0 if l else 0.0
    sm = int(0.08 * sr)                                   # smooth the envelope a little
    gain = np.convolve(gain, np.ones(sm) / sm, mode="same")
    use_lp = np.convolve(use_lp, np.ones(sm) / sm, mode="same")
    mix = seg * (1 - use_lp[:, None]) + lp * use_lp[:, None]
    mix *= gain[:, None]
    fo = int(0.8 * sr); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.95, -1, 1)
    o = wave.open(out, "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    else:
        render_all()
