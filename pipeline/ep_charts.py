"""Brerjak ep10 'Studying Charts' (Act 2: grinding & learning - tiny wins, painful losses).
Callback: 3 AM, DAY 10, $0.67 left, 'TAKE PROFIT NEXT TIME' -> the library is CLOSED (9-5) -> he posts himself through the
BOOK RETURN slot -> dark library: books pile up one by one (CANDLESTICKS FOR DUMMIES...) -> the conspiracy wall: charts,
stickies, red strings multiply ('nice DOUBLE BOTTOM') -> IT'S ALL CONNECTED -> 4:47 AM vending hallway, energy can #5, #6,
#7, 'I can hear colors' -> the laptop: a CUP AND HANDLE forms (HOPE) -> punch-in 'I FOUND IT' -> thumb over BUY $0.67 ->
MINIMUM ORDER $1.00 ... SILENCE -> '33 cents short' -> it pumps +400% without him -> tears -> 9 AM: the librarian wakes him:
LATE FEE -$0.50 (HOW TO TRADE, due 1998) -> $0.17 -> 'I'M NOT DONE.' (new note: GET CAPITAL) -> cliffhanger: he can read the
charts... now he needs MONEY: SIDE HUSTLE -> ep11."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_charts")
os.environ["EP_OUT"] = OUT
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import ep_rent as R
import detail as DT
import ep_car as C
import ep_laid as L

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
os.makedirs(OUT, exist_ok=True)
finish, goal_board, candle_light, note = C.finish, C.goal_board, C.candle_light, L.note

R.BANNER = "day in the life of a grinding trader:"
_banner = E.banner
E.banner = lambda text="": _banner(text).replace('font-size="42"', 'font-size="37"')

BAL0 = 0.67
FINAL = 0.17

def board10(t, capital=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 10<")
    s += note(240, 1170, -8, "#39ff88", "TAKE PROFIT", "NEXT TIME!!", "#111", 24)
    s += note(850, 1150, 7, "#ff8fb1", "BALANCE:", "$0.67")
    if capital:
        s += note(470, 870, -10, "#ffe14d", "STEP 2:", "GET CAPITAL", "#c0392b", 26)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    # room clutter at the bottom: pizza, cans, laundry
    s += DT.trash_bag(110, 1760, 1.0) + DT.trash_bag(990, 1780, 0.9) + DT.bill_paper(250, 1840, -10, "OVERDUE") + DT.bill_paper(820, 1860, 12, "LATE FEE")
    s += DT.library_card(870, 1620, 8).replace("translate(870,1620) rotate(8)", "translate(870,1620) rotate(8) scale(0.55)")
    return s

def phone(inner, outer="#1a1d2e"):
    f = C.phone_frame(inner, outer=outer)
    i = f.index('<g stroke')
    return f[:i] + '<g transform="translate(0,70)">' + f[i:] + '</g>'

def paw(t, d, x=600):
    jit = 4 * math.sin(t * 60)
    return (f'<g transform="translate({x + jit:.0f},{1600 - 60 * min(1, t / d):.0f})" stroke="#111" stroke-width="8">'
            '<path d="M-80 400 L-60 40 C-60 -10 60 -10 60 40 L80 400 Z" fill="#7b8cff"/><ellipse cx="0" cy="20" rx="70" ry="60" fill="#f4efe6"/>'
            '<ellipse cx="-10" cy="-40" rx="22" ry="40" fill="#f4efe6"/></g>')

SEATED_LEGS = [((-60, -50), (-80, 10)), ((60, -50), (80, 10))]

def dark(svg_body, a=0.55):
    return svg_body + f'<rect x="-100" y="-100" width="1300" height="2200" fill="#05061a" opacity="{a}"/>'

def lamp_glow(x, y, r=420):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.8:.0f}" fill="#ffd76a" opacity="0.22"/>'
            f'<g stroke="#111" stroke-width="6"><path d="M{x - 60} {y - 210} L{x + 60} {y - 210} L{x + 30} {y - 270} L{x - 30} {y - 270} Z" fill="#2f8a5a"/>'
            f'<path d="M{x} {y - 210} L{x} {y - 100}" stroke-width="10"/></g>')

# ---------------- shots ----------------
def sh_open(t, d):            # callback: 3 AM. DAY 10. $0.67. time to learn every chart.
    s = board10(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    txt = pop("3 AM.", 540, 1000, 110, "#ffe14d", -4)
    if t > d * 0.45:
        txt += pop("time to learn EVERY chart.", 540, 1110, 58, "#ffffff", 3)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1100)), BAL0, col="#ff3b5c", vig=0.45)

def sh_slot(t, d):            # the library is CLOSED. he posts himself through the BOOK RETURN slot.
    body = DT.library_outside(t)
    half = t > d * 0.45
    if not half:
        jak = W.jak_stand("deadpan", 420, 1640, 0.85, arms=[((-80, -196), (-90, -100)), ((90, -200), (150, -300))])
        txt = pop("it's CLOSED.", 540, 560 + 640, 84, "#ff3b5c", -4)
    else:
        k = (t - d * 0.45)
        kick = 30 * math.sin(k * 26)
        legs = [((-30 + kick, -50), (-40 + kick * 1.5, 30)), ((30 - kick, -50), (40 - kick * 1.5, 30))]
        jak = W.jak_stand("panic", 805, 1000, 0.8, legs=legs, arms=[((-80, -196), (-60, -120)), ((80, -196), (60, -120))], rot=180)
        # the return box front redrawn over his head and shoulders
        jak += ('<g stroke="#111" stroke-width="7"><rect x="720" y="1207" width="170" height="213" rx="0" fill="#2f5a8a"/>'
                '<rect x="745" y="1190" width="120" height="34" rx="6" fill="#0b0f22"/></g>'
                '<text x="805" y="1290" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#f4f1ea">BOOK</text>'
                '<text x="805" y="1320" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#f4f1ea">RETURN</text>')
        txt = pop("returning myself.", 420, 1130, 66, "#ffe14d", -5)
    return finish(B.frame(body + jak + DT.outside_fg(t), txt, zoom=1.02 + 0.04 * t / d, zc=(560, 1300)), BAL0, col="#ff3b5c", vig=0.35)

TITLES = ["CHARTS 101", "CANDLESTICKS FOR DUMMIES", "FIBONACCI &amp; YOU", "RSI: A LOVE STORY", "SUPPORT GROUP (LEVELS)",
          "TRADING IN 24 HRS", "WHY AM I POOR", "BULL vs BEAR (pop-up)"]
def sh_books(t, d):           # dark library, desk lamp. the stack grows one by one.
    body = dark(DT.library(t), 0.5) + lamp_glow(330, 1520)
    n = min(len(TITLES), int(t / (d * 0.8 / len(TITLES))) + 1)
    stack = ""
    for k in range(n):
        c = ("#8a6f6f", "#6f7f8a", "#7f8a6f", "#9a8a6a", "#6e6a80", "#a05a4a", "#4a6a8a", "#8a7a3a")[k]
        y = 1640 - k * 52
        stack += (f'<g stroke="#111" stroke-width="5"><rect x="{640 + (k % 3) * 12}" y="{y}" width="380" height="48" fill="{c}"/></g>'
                  f'<text x="{830 + (k % 3) * 12}" y="{y + 33}" text-anchor="middle" font-family="Arial Black" font-size="20" fill="#f4f1ea">{TITLES[k]}</text>')
    jak = CH.jak_back(t, 0.15, x=330, y=1700, sc=0.85)
    desk = ('<g stroke="#111" stroke-width="7"><rect x="-40" y="1690" width="1160" height="60" fill="#8c6a4a"/>'
            '<path d="M20 1750 L20 1960 M1060 1750 L1060 1960" stroke-width="18"/></g>')
    cnt = (1, 4, 9, 13, 19, 26, 31, 37)[n - 1]
    txt = pop(f"BOOK #{cnt}", 360, 1050, 76, "#ffe14d", -5)
    if n == len(TITLES):
        txt = pop("4 hours. 37 books.", 540, 1050, 70, "#ffe14d", -4)
    return finish(B.frame(body + desk + stack + jak, txt, zoom=1.03 + 0.04 * t / d, zc=(560, 1400)), BAL0, col="#ff3b5c", vig=0.35)

def sh_wall(t, d):            # the conspiracy wall: pins + red strings multiply. IT'S ALL CONNECTED.
    n = min(len(DT.WALL_PINS), int(t / (d * 0.75 / len(DT.WALL_PINS))) + 1)
    s = DT.conspiracy_wall(n, t)
    arms = [((-80, -196), (-150, -320)), ((90, -200), (140, -120))]
    jak = W.jak_stand("alert", 230, 1900, 1.0, arms=arms) + CH.sweat(min(5, n // 2), t, hx=230, hy=1500)
    yarn = ('<g transform="translate(370,1790)" stroke="#111" stroke-width="5"><circle r="34" fill="#e0304a"/>'
            '<path d="M-24 -10 C0 -30 20 -10 26 6 M-26 10 C0 -6 18 16 20 26" fill="none" stroke="#9a1a2a" stroke-width="4"/></g>'
            '<path d="M80 1580 C200 1500 300 1700 370 1760" fill="none" stroke="#e0304a" stroke-width="4"/>')
    txt = ""
    if 4 <= n < len(DT.WALL_PINS):
        txt = pop("nice DOUBLE BOTTOM.", 620, 1260, 60, "#ff8fb1", -4)
    if n == len(DT.WALL_PINS):
        txt = pop("IT'S ALL CONNECTED.", 600, 1250, 74, "#ffe14d", -5)
    return finish(B.frame(s + DT.wall_fg(t) + yarn + jak, txt, zoom=1.0 + 0.08 * t / d, zc=(540, 1100), shake=(2 * math.sin(t * 50) if n == len(DT.WALL_PINS) else 0)),
                  BAL0, col="#ff3b5c", vig=0.25 + 0.2 * t / d)

def sh_vending(t, d):         # 4:47 AM. energy can #5... #6... #7. I can hear colors.
    n = min(3, int(t / (d * 0.7 / 3)) + 1)
    body = DT.vending_hall(t, cans=4 + n)
    jit = 6 * math.sin(t * 70)
    arms = [((-80, -196), (-130, -260)), ((90, -200), (150, -300))]
    can = DT.energy_can(150, -310, 20, 0.7)
    jak = W.jak_stand("alert", 400 + jit, 1800, 1.0, arms=arms, top=f'<g transform="translate(0,0)">{can}</g>', ears_up=True)
    twitch = ('<g stroke="#ff3b5c" stroke-width="5" fill="none"><path d="M330 1360 l-20 -10 M330 1380 l-24 0 M330 1400 l-20 10"/></g>' if int(t * 8) % 2 else "")
    txt = pop(f"CAN #{4 + n}", 760, 1540, 80, "#b6ff3a", -6)
    if n == 3:
        txt += pop("I can hear colors.", 560, 1680, 60, "#ff8fb1", 4)
    return finish(B.frame(body + jak + twitch + DT.vending_fg(t, 4 + n), txt, shake=3 * math.sin(t * 40), zoom=1.02, zc=(540, 1400)), BAL0, col="#ff3b5c", vig=0.3)

def sh_spot(t, d):            # the laptop: wait... a CUP AND HANDLE.
    k = min(1, t / (d * 0.6))
    called = t > d * 0.6
    s = DT.laptop_close(t, DT.cup_chart(k, called))
    s += DT.energy_can(160, 1480, -10, 1.0) + DT.energy_can(260, 1500, 14, 0.9, crushed=True)
    txt = pop("wait...", 540, 1720, 80, "#ffffff", -4)
    if called:
        txt = pop("CUP AND HANDLE.", 540, 1720, 84, "#ffe14d", -4)
    return finish(B.frame(s, txt, zoom=1.0 + 0.14 * t / d, zc=(540, 950)), BAL0, col="#ffe14d", vig=0.35 + 0.15 * t / d)

def sh_smile(t, d):           # punch-in: I FOUND IT.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a2410"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1100 L{540 + 1400 * math.cos(a):.0f} {1100 + 1400 * math.sin(a):.0f}" stroke="#ffe14d" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1180, 3.2, sface("win"))
    return finish(B.frame(s, pop("I FOUND IT.", 540, 640, 96, "#ffe14d", -6)), BAL0, col="#ffe14d", up=True, vig=0.2)

def sh_hover(t, d):           # thumb trembling over BUY. $0.67. this is the one.
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             '<text x="540" y="580" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">CUP &amp; HANDLE</text>'
             + C.candles([200, 150, 120, 110, 130, 170, 210, 190, 200], lambda i: "#39ff88" if i > 3 else "#ff3b5c")
             + '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#39ff88"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="78" fill="#111">BUY</text>'
             '<text x="540" y="1350" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffffff">AMOUNT: $0.67 (ALL IN)</text>')
    sw = CH.sweat(5, t, hx=860, hy=760)
    return finish(B.frame(phone(inner) + paw(t, d) + sw, pop("this is the one...", 540, 1730, 70, "#ffffff", -4),
                          shake=2 * math.sin(t * 50), zoom=1.0 + 0.06 * t / d, zc=(540, 1300)), BAL0, col="#ffe14d", vig=0.35 + 0.25 * t / d)

def sh_denied(t, d):          # processing... MINIMUM ORDER $1.00. silence. 33 cents short.
    fr = d * 0.45
    inner = '<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
    if t < fr:
        a = t * 8
        inner += (f'<path d="M{540 + 50 * math.cos(a):.0f} {1000 + 50 * math.sin(a):.0f} A50 50 0 1 1 {540 + 50 * math.cos(a + 4):.0f} {1000 + 50 * math.sin(a + 4):.0f}" fill="none" stroke="#9aa3c7" stroke-width="12"/>'
                  '<text x="540" y="1120" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">processing...</text>')
        return finish(B.frame(phone(inner, outer="#141414"), "", tint="rgba(0,0,0,0.2)"), BAL0, col="#9aa3c7", vig=0.55)
    inner += ('<g stroke="#111" stroke-width="8"><rect x="260" y="820" width="560" height="380" rx="30" fill="#2a0c12"/></g>'
              '<text x="540" y="920" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ff3b5c">ORDER FAILED</text>'
              '<text x="540" y="1010" text-anchor="middle" font-family="Arial Black" font-size="36" fill="#ffffff">MINIMUM ORDER:</text>'
              '<text x="540" y="1100" text-anchor="middle" font-family="Arial Black" font-size="76" fill="#ffffff">$1.00</text>'
              '<text x="540" y="1160" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="28" fill="#9aa3c7">your balance: $0.67</text>')
    txt = pop("33 CENTS SHORT.", 540, 1780, 88, "#ff3b5c", -5) if t > fr + 0.3 else ""
    return finish(B.frame(phone(inner, outer="#2a0c12"), txt, zoom=1.0 + 0.05 * (t - fr) / d, zc=(540, 1000)), BAL0, col="#ff3b5c", vig=0.55)

PUMP = ["+12%", "+48%", "+130%", "+400%"]
def sh_pump(t, d):            # it pumps... +400%... without him.
    n = min(len(PUMP), int(t / (d * 0.7 / len(PUMP))) + 1)
    vals = [200, 150, 120, 110, 130, 170, 210, 190, 200]
    vals += [260, 380, 560, 800][:n]
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0b1a12"/>'
    s += '<g stroke="#111" stroke-width="10"><rect x="110" y="560" width="860" height="900" rx="30" fill="#0b1020"/></g>'
    for i, h in enumerate(vals):
        x = 150 + i * 60
        hh = h * 0.95
        s += f'<rect x="{x}" y="{1380 - hh:.0f}" width="44" height="{max(30, min(hh, 120)):.0f}" fill="{"#39ff88" if i > 3 else "#ff3b5c"}" stroke="#111" stroke-width="4"/>'
    s += f'<text x="540" y="680" text-anchor="middle" font-family="Arial Black" font-size="{90 + 10 * n}" fill="#39ff88">{PUMP[n - 1]}</text>'
    # his reflection in the dark screen: a small sad jak face in the corner
    s += f'<g opacity="0.55">{DT.jak_head(860, 1300, 0.9, sface("deadpan"))}</g>'
    txt = pop("without him.", 540, 1640, 84, "#ffffff", -4) if n == len(PUMP) else ""
    return finish(B.frame(s, txt, tint="rgba(0,0,0,0.2)", zoom=1.0 + 0.05 * n, zc=(540, 1000)), BAL0, col="#9aa3c7", vig=0.45)

def sh_fee(t, d):             # 9:00 AM. asleep on the books. the librarian: LATE FEE -$0.50
    body = DT.library(t)
    desk = ('<g stroke="#111" stroke-width="7"><rect x="-40" y="1600" width="760" height="60" fill="#8c6a4a"/>'
            '<path d="M20 1660 L20 1960 M660 1660 L660 1960" stroke-width="18"/></g>')
    books = "".join(f'<rect x="{120 + (k % 2) * 16}" y="{1560 - k * 40}" width="320" height="38" fill="{("#8a6f6f", "#6f7f8a", "#7f8a6f", "#9a8a6a")[k]}" stroke="#111" stroke-width="5"/>' for k in range(4))
    head = (f'<g transform="translate(300,1400) rotate(-70)">' + DT.jak_head(0, 0, 0.9, sface("deadpan")) + '</g>')
    zz = "".join(pop("z", 420 + 40 * k, 1300 - 60 * k - 20 * math.sin(t * 4 + k), 50 + 10 * k, "#bfe3ff", -10) for k in range(3))
    lib = DT.librarian(820, 1800, 1.05, t, angry=True)
    late = t > d * 0.4
    rec = ""
    if late:
        rec = ('<g transform="translate(640,1250) rotate(-6)" stroke="#111" stroke-width="5"><rect x="-170" y="-110" width="340" height="220" fill="#f4f1ea"/>'
               '<text x="0" y="-60" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="30" fill="#111" stroke="none">LATE FEE</text>'
               '<text x="0" y="-16" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="22" fill="#111" stroke="none">"HOW TO TRADE"</text>'
               '<text x="0" y="16" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="22" fill="#111" stroke="none">due: 1998</text>'
               '<text x="0" y="80" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#c0392b" stroke="none">-$0.50</text></g>')
    txt = pop("9:00 AM.", 300, 920, 90, "#ffe14d", -5)
    return finish(B.frame(body + desk + books + head + lib + rec + zz, txt, zoom=1.03, zc=(540, 1400)),
                  FINAL if late else BAL0, col="#ff3b5c", vig=0.2)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: STEP 2: GET CAPITAL)
    turn = t > d * 0.45
    s = board10(t, capital=turn).replace("$0.67", "$0.17") + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(I can read charts now)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), FINAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: he can read the charts. now he needs MONEY. SIDE HUSTLE.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#121a12"/>'
    s += ('<g transform="translate(540,760)" stroke="#111" stroke-width="10"><path d="M-170 -150 L170 -150 L190 220 C190 260 -190 260 -190 220 Z" fill="#cfe8f2" opacity="0.9"/>'
          '<rect x="-180" y="-200" width="360" height="60" rx="10" fill="#c9a24a"/>'
          '<rect x="-130" y="-30" width="260" height="90" fill="#f4f1ea" stroke-width="5"/>'
          '<text x="0" y="0" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#111" stroke="none">TRADING FUND</text>'
          '<text x="0" y="44" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#c0392b" stroke="none">$0.17</text>'
          '<circle cx="-40" cy="200" r="22" fill="#c9a24a" stroke-width="5"/><circle cx="20" cy="210" r="16" fill="#b0b0b0" stroke-width="5"/></g>')
    s += '<text x="540" y="1180" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">he can read the charts.</text>'
    if t > d * 0.3:
        s += '<text x="540" y="1270" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">now he needs MONEY.</text>'
    if t > d * 0.55:
        s += '<text x="540" y="1400" text-anchor="middle" font-family="Arial Black" font-size="104" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">SIDE HUSTLE.</text>'
    return finish(B.frame(s, ""), FINAL, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (7, sh_slot), (6, sh_books), (8, sh_wall), (5, sh_vending), (6, sh_spot), (2, sh_smile),
         (5, sh_hover), (4, sh_denied), (5, sh_pump), (3, R.sh_cry), (6, sh_fee), (6, sh_notdone), (6, sh_cliff)]
# (start_fraction, gain, lowpass): low open, drives through the break-in/books/wall, full on the wall + cans, ducks and muffles
# while the cup forms, swell at I FOUND IT, ducks on BUY, SILENCE at MINIMUM ORDER, silent then muffled pump, tears,
# low 9 AM, swell at I'M NOT DONE, full cliffhanger.
AUDIO = [[(0, 0.55, True)], [(0, 0.85, False)], [(0, 0.8, False)], [(0, 0.85, False), (0.6, 1.0, False)], [(0, 1.0, False)],
         [(0, 0.45, True), (0.6, 0.7, False)], [(0, 1.0, False)], [(0, 0.35, True)], [(0, 0.3, True), (0.45, 0.0, False)],
         [(0, 0.0, False), (0.35, 0.25, True)], [(0, 0.25, True)], [(0, 0.5, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_charts"; os.makedirs(sd, exist_ok=True)
        for f in os.listdir(sd): os.remove(f"{sd}/{f}")
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.9,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.9)):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
