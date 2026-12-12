"""Brerjak ep11 'Side Hustle' (Act 2: grinding & learning - tiny wins, painful losses).
Callback: DAY 11, $0.17, 'STEP 2: GET CAPITAL' -> grabs a HUNGRY HARE delivery bag -> night deliveries on a kid's pink bike
(ORDER #1.. #23, tips count up) -> door 4B: tip $0.00, '5 stars tho' -> the savings jar fills dollar by dollar to $40.17 ->
5 AM sneaker drop: spends the whole jar on AIR HARES -> marketplace lowballs ('would u take $12', '$5 + a hug') -> SOLD $180
(HOPE) -> punch-in +$140 PROFIT -> 'I'M A BUSINESSMAN' under the goal board -> notification... CHARGEBACK -$180 ('shoes were
haunted') SILENCE -> the box comes back: the buyer's OLD crusty shoes + 1 sock -> tears -> 2 AM delivery in the rain: grandma
tips $20 'buy yourself a sandwich' (tiny win) -> 'I'M NOT DONE.' -> cliffhanger: he runs on ramen & energy drinks...
5 AM: DISCIPLINE ARC -> ep12."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_hustle")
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

BAL0 = 0.17

def board11(t, jar_txt="$0.17", extra=None):
    s = goal_board(t).replace(">DAY 1<", ">DAY 11<")
    s += note(240, 1170, -8, "#ffe14d", "STEP 2:", "GET CAPITAL", "#c0392b", 26)
    s += note(850, 1150, 7, "#ff8fb1", "JAR:", jar_txt)
    if extra:
        s += note(470, 870, -10, "#39ff88", extra[0], extra[1], "#111", 24)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += DT.trash_bag(110, 1760, 1.0) + DT.trash_bag(990, 1780, 0.9) + DT.bill_paper(250, 1840, -10, "OVERDUE") + DT.bill_paper(820, 1860, 12, "LATE FEE")
    s += DT.energy_can(170, 1640, -8, 0.8) + DT.energy_can(930, 1620, 10, 0.8, crushed=True)
    return s

def phone(inner, outer="#1a1d2e"):
    f = C.phone_frame(inner, outer=outer)
    i = f.index('<g stroke')
    return f[:i] + '<g transform="translate(0,70)">' + f[i:] + '</g>'

def bagged(x, feet, sc, face, **kw):
    """jak with the giant delivery bag on his back"""
    return DT.delivery_bag(x - 70 * sc, feet - 300 * sc, 0.8 * sc, -6) + W.jak_stand(face, x, feet, sc, **kw)

def money_steps(t, d, vals, frac=0.8):
    n = min(len(vals), int(t / (d * frac / len(vals))) + 1)
    return n, vals[n - 1]

# ---------------- shots ----------------
def sh_open(t, d):            # callback: DAY 11. $0.17. STEP 2: GET CAPITAL. -> straps on the delivery bag
    s = board11(t) + candle_light(t)
    on = t > d * 0.5
    jak = bagged(540, 1880, 1.0, "deadpan" if not on else "smirk") if on else W.jak_stand("deadpan", 540, 1880, 1.0)
    txt = pop("DAY 11. $0.17.", 540, 1000, 96, "#ffe14d", -4)
    if on:
        txt = pop("SIDE HUSTLE:", 540, 960, 92, "#ffffff", -4) + pop("ON.", 540, 1080, 120, "#39ff88", 3)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.1 * t / d, zc=(540, 1150)), BAL0, col="#ff3b5c", vig=0.45)

RIDE = [("ORDER #1", 0.17), ("ORDER #8", 4.17), ("ORDER #19", 9.67), ("ORDER #23", 14.17)]
def sh_ride(t, d):            # night deliveries on a kid's pink bike, in the rain. orders count up.
    n, (lab, bal) = money_steps(t, d, RIDE)
    x = 260 + 520 * t / d
    body = DT.night_street(t)
    pedal = 30 * math.sin(t * 14)
    legs = [((-26, -40), (10 + pedal, 50)), ((26, -40), (40 - pedal, 50))]
    arms = [((-80, -196), (110, -150)), ((80, -196), (150, -160))]
    rider = (DT.kid_bike(x, 1800, t, 1.0)
             + DT.delivery_bag(x - 90, 1800 - 420, 0.75, -10)
             + W.jak_stand("alert", x - 20, 1800 - 150, 0.8, legs=legs, arms=arms, ears_up=True))
    txt = pop(lab, 560, 1100, 86, "#ffe14d", -5)
    if n >= 3:
        txt += pop("top speed: 4 mph", 560, 1210, 50, "#ffffff", 4)
    return finish(B.frame(body + rider + W.rain(t, 60) + DT.sidewalk_fg(t).replace("translate(700,1720)", "translate(1300,1720)"), txt,
                          zoom=1.02, zc=(540, 1400)), bal, col="#39ff88", up=True, vig=0.3)

def sh_door(t, d):            # door 4B opens: TIP $0.00. '5 stars tho'
    opened = t > d * 0.3
    body = DT.apt_door_wall(t, "4B", door_open=opened)
    guy = DT.npc_stand(290, 1800, 0.95, coat="#b8a0a0", mood="smug", hair="#3a3a3a") if opened else ""
    if opened:   # bathrobe belt + he takes the food
        guy += '<path d="M240 1600 L340 1600" stroke="#111" stroke-width="10"/>'
    arms = [((-80, -196), (-150, -230)), ((80, -196), (60, -120))]
    jak = bagged(760, 1840, 0.95, "smirk" if not opened else "deadpan", arms=arms)
    food = '<g stroke="#111" stroke-width="5"><rect x="560" y="1520" width="110" height="80" fill="#c9a27a"/><path d="M560 1540 L670 1540" stroke-width="3"/></g>'
    if opened and t > d * 0.55:
        food = food.replace('x="560" y="1520"', 'x="380" y="1520"').replace("M560 1540 L670 1540", "M380 1540 L490 1540")
    txt = pop("*knock knock*", 620, 1100, 64, "#ffffff", -6)
    if opened:
        txt = pop("TIP: $0.00", 640, 1060, 92, "#ff3b5c", -5)
    if t > d * 0.6:
        txt += pop('"5 stars tho"', 640, 1180, 62, "#ffe14d", 4)
    return finish(B.frame(body + guy + jak + food + DT.hallway_fg(t), txt, zoom=1.03 + 0.04 * t / d, zc=(540, 1450)), 14.17, col="#ff3b5c", vig=0.3)

JAR = [14.17, 22.17, 31.17, 40.17]
def sh_jar(t, d):             # every dollar into the jar, one by one -> $40.17
    n, bal = money_steps(t, d, JAR, 0.75)
    body = R.kitchen(t)
    jak = W.jak_stand("alert", 470, 1960, 1.0, arms=[((-80, -196), (-120, -260)), ((90, -200), (230, -260))])
    bill = ""
    if n < len(JAR):
        ph = (t % (d * 0.75 / len(JAR))) / (d * 0.75 / len(JAR))
        bill = (f'<g transform="translate(800,{1280 + 200 * ph:.0f}) rotate({20 * math.sin(t * 10):.0f})" stroke="#111" stroke-width="4">'
                '<rect x="-60" y="-26" width="120" height="52" fill="#8fd18a"/><text x="0" y="10" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#1a5a1a" stroke="none">$1</text></g>')
    table = ('<g stroke="#111" stroke-width="7"><rect x="320" y="1700" width="800" height="50" fill="#8c6a4a"/>'
             '<path d="M380 1750 L380 1960 M1060 1750 L1060 1960" stroke-width="18"/></g>')
    jr = DT.jar(820, 1700, (bal - 10) / 40)
    rr = DT.ramen(0, 0).replace("translate(", "translate(1010,1700) scale(1.6) translate(") if False else ""
    txt = pop(f"${bal:.2f}", 800, 1240, 90, "#39ff88", -5)
    if n == len(JAR):
        txt = pop("1 WEEK. 61 DELIVERIES.", 540, 1180, 62, "#ffe14d", -4) + pop(f"${bal:.2f}", 820, 1300, 84, "#39ff88", 4)
    fg = DT.energy_can(420, 1700, -6, 0.9) + DT.energy_can(500, 1700, 8, 0.9, crushed=True)
    return finish(B.frame(body + jak + table + jr + fg + bill + DT.roach(700, 1940, t), txt, zoom=1.02 + 0.05 * t / d, zc=(640, 1450)), bal, col="#39ff88", up=True, vig=0.25)

def sh_line(t, d):            # 5 AM sneaker drop: spends the whole jar on AIR HARES. resell for $400?
    bought = t > d * 0.55
    body = DT.sneaker_store(t)
    arms = [((-80, -196), (-60, -120)), ((80, -196), (120, -240))]
    hold = DT.jar(0, 0, 0.75, sc=0.4) if not bought else DT.shoebox(0, 0, 0.6)
    jak = W.jak_stand("smirk" if bought else "alert", 760, 1860, 0.95, arms=arms) + f'<g transform="translate(880,1630)">{hold}</g>'
    txt = pop("5 AM. LIMITED DROP.", 540, 1250, 66, "#ffe14d", -4)
    if bought:
        txt = pop("retail: $40.", 520, 1220, 64, "#ffffff", -4) + pop("resell: $400?!", 540, 1330, 78, "#39ff88", 3)
    return finish(B.frame(body + jak, txt, zoom=1.0 + 0.06 * t / d, zc=(560, 1400)), BAL0 if bought else 40.17,
                  col="#ff3b5c" if bought else "#39ff88", up=not bought, vig=0.3)

MSGS = ['"is this available?"', '"would u take $12"', '"$5 + a hug?"', '"can u ship to my mom"']
def sh_listing(t, d):         # marketplace lowballs one by one... then SOLD $180
    n = min(len(MSGS), int(t / (d * 0.7 / len(MSGS))) + 1)
    sold = t > d * 0.72
    inner = ('<text x="540" y="470" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">MARKETPLACE</text>'
             '<g stroke="#111" stroke-width="5"><rect x="270" y="500" width="540" height="300" rx="20" fill="#f4f1ea"/></g>'
             + DT.sneaker(540, 720, 1.3, -6, t=t) +
             '<text x="540" y="860" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#ffffff">AIR HARES sz 11 - $400</text>')
    for k in range(n):
        y = 930 + k * 100
        inner += (f'<g stroke="#111" stroke-width="4"><rect x="270" y="{y}" width="540" height="76" rx="30" fill="#2a3150"/></g>'
                  f'<text x="300" y="{y + 50}" font-family="Arial" font-weight="bold" font-size="32" fill="#ffffff">{MSGS[k]}</text>')
    if sold:
        inner += ('<g stroke="#111" stroke-width="8"><rect x="260" y="1340" width="560" height="220" rx="30" fill="#0f3a22"/></g>'
                  '<text x="540" y="1425" text-anchor="middle" font-family="Arial Black" font-size="66" fill="#39ff88">SOLD!</text>'
                  '<text x="540" y="1520" text-anchor="middle" font-family="Arial Black" font-size="76" fill="#ffffff">$180.00</text>')
    txt = pop("SOLD.", 540, 1790, 100, "#39ff88", -4) if sold else pop("the lowballs...", 540, 1790, 70, "#ffffff", -4)
    return finish(B.frame(phone(inner), txt, zoom=1.0 + 0.05 * t / d, zc=(540, 1100)), 180.17 if sold else BAL0,
                  col="#39ff88" if sold else "#ff3b5c", up=sold, vig=0.35)

def sh_smile(t, d):           # punch-in: +$140 PROFIT
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#10301c"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1150 L{540 + 1400 * math.cos(a):.0f} {1150 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1230, 3.2, sface("win"))
    return finish(B.frame(s, pop("+$140 PROFIT.", 540, 640, 96, "#39ff88", -6)), 180.17, col="#39ff88", up=True, vig=0.2)

def sh_biz(t, d):             # under the goal board with a tie: I'M A BUSINESSMAN.
    s = board11(t, "$180!!", extra=("NEXT:", "100 PAIRS")) + candle_light(t)
    tie = '<path d="M-10 -250 L10 -250 L22 -140 L0 -110 L-22 -140 Z" fill="#c0392b" stroke="#111" stroke-width="5"/>'
    arms = [((-80, -196), (-150, -120)), ((80, -196), (150, -120))]
    jak = W.jak_stand("win", 540, 1880, 1.05, arms=arms, top=tie, ears_up=True)
    cash = "".join(f'<g transform="translate({300 + k * 120},{1000 + 300 * ((t * 1.3 + k * 0.37) % 1):.0f}) rotate({30 * math.sin(t * 6 + k):.0f})" stroke="#111" stroke-width="3">'
                   '<rect x="-40" y="-18" width="80" height="36" fill="#8fd18a"/></g>' for k in range(5))
    txt = pop("I'M A BUSINESSMAN.", 540, 1060, 76, "#ffe14d", -4)
    return finish(B.frame(s + cash + jak, txt, zoom=1.0 + 0.06 * t / d, zc=(540, 1200)), 180.17, col="#39ff88", up=True, vig=0.3)

def sh_turn(t, d):            # notification... CHARGEBACK -$180. silence.
    fr = d * 0.4
    inner = '<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#ffffff">1 new notification</text>'
    if t < fr:
        a = t * 8
        inner += (f'<path d="M{540 + 50 * math.cos(a):.0f} {1000 + 50 * math.sin(a):.0f} A50 50 0 1 1 {540 + 50 * math.cos(a + 4):.0f} {1000 + 50 * math.sin(a + 4):.0f}" fill="none" stroke="#9aa3c7" stroke-width="12"/>'
                  '<text x="540" y="1120" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">loading...</text>')
        return finish(B.frame(phone(inner, outer="#141414"), "", tint="rgba(0,0,0,0.2)"), 180.17, col="#9aa3c7", vig=0.55)
    inner += ('<g stroke="#111" stroke-width="8"><rect x="250" y="760" width="580" height="480" rx="30" fill="#2a0c12"/></g>'
              '<text x="540" y="860" text-anchor="middle" font-family="Arial Black" font-size="62" fill="#ff3b5c">CHARGEBACK</text>'
              '<text x="540" y="940" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="32" fill="#ffffff">buyer says:</text>'
              '<text x="540" y="1000" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="36" fill="#ffe14d">"the shoes were haunted"</text>'
              '<text x="540" y="1140" text-anchor="middle" font-family="Arial Black" font-size="88" fill="#ffffff">-$180.00</text>')
    txt = pop("...", 540, 1780, 120, "#ff3b5c", -5) if t > fr + 0.3 else ""
    return finish(B.frame(phone(inner, outer="#2a0c12"), txt, zoom=1.0 + 0.05 * (t - fr) / d, zc=(540, 1000)), BAL0, col="#ff3b5c", vig=0.55)

def sh_box(t, d):             # the box comes back: his OLD crusty shoes + 1 sock
    body = DT.apt_door_wall(t, "2A", notices=True)
    jak = W.jak_stand("deadpan", 760, 1840, 0.95, arms=[((-80, -196), (-120, -100)), ((80, -196), (120, -100))])
    bx = ('<g stroke="#111" stroke-width="7"><path d="M360 1700 L640 1700 L640 1880 L360 1880 Z" fill="#c9a27a"/>'
          '<path d="M360 1700 L300 1640 L560 1640 L640 1700 Z" fill="#b08a62"/><path d="M640 1700 L700 1620" stroke-width="7"/></g>'
          '<text x="500" y="1800" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#3a2a1a">RETURN</text>')
    shoes = DT.sneaker(470, 1640, 0.9, -12, crusty=True, t=t) + DT.sneaker(560, 1660, 0.8, 14, crusty=True, t=t + 1)
    sock = '<path d="M600 1600 L620 1500 L650 1500 L640 1590 C680 1600 690 1630 650 1640 Z" fill="#e8e8d0" stroke="#111" stroke-width="5"/>'
    txt = pop("RETURNED:", 540, 1100, 80, "#ff3b5c", -4) + pop("his OLD shoes.", 540, 1210, 72, "#ffffff", 3)
    if t > d * 0.55:
        txt += pop("+1 sock", 380, 1340, 56, "#ffe14d", -8)
    return finish(B.frame(body + jak + bx + shoes + sock + DT.hallway_fg(t), txt, zoom=1.03 + 0.05 * t / d, zc=(540, 1500)), BAL0, col="#ff3b5c", vig=0.45)

def sh_rain(t, d):            # 2 AM, delivery #62 in the rain. grandma: $20 'buy yourself a sandwich, sweetie'
    tip = t > d * 0.45
    body = DT.porch(t) + '<rect x="-100" y="-100" width="1300" height="2200" fill="#0b1030" opacity="0.35"/>'
    gm = DT.grandma(540, 1700, 1.0, t, arm=tip)
    arms = [((-80, -196), (-120, -100)), ((80, -196), (150, -230))] if tip else None
    jak = bagged(820, 1880, 0.95, "smirk" if tip else "deadpan", arms=arms) + CH.sweat(3, t, hx=820, hy=1500)
    txt = pop("2 AM. ORDER #62.", 540, 1000, 72, "#ffffff", -4)
    if tip:
        txt = pop('"buy yourself a', 540, 980, 58, "#ff8fb1", -3) + pop('sandwich, sweetie"', 540, 1060, 58, "#ff8fb1", -3) + pop("TIP: $20", 360, 1200, 84, "#39ff88", -6)
    return finish(B.frame(body + gm + jak + W.rain(t, 70) + DT.porch_fg(t), txt, zoom=1.02 + 0.04 * t / d, zc=(560, 1400)),
                  20.17 if tip else BAL0, col="#39ff88" if tip else "#ff3b5c", up=tip, vig=0.4)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (jar: $20.17)
    turn = t > d * 0.45
    s = board11(t, "$20.17", extra=("STILL", "HUSTLING") if turn else None) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1840, 1.0, legs=legs, arms=[((-90, -170), (-130, -230)), ((90, -170), (70, -90))])
    jak += f'<g transform="translate(390,1540)">{DT.jar(0, 0, 0.15, sc=0.4)}</g>'
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(every dollar counts)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), 20.17, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: the hustle pays... but he runs on ramen & energy drinks. 5 AM: DISCIPLINE ARC.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1a1412"/>'
    s += DT.jar(540, 880, 0.15, "TRADING FUND", "$20.17", sc=1.1)
    for k in range(7):
        s += DT.energy_can(200 + k * 115, 990, (k * 17) % 30 - 15, 0.9, crushed=k % 3 == 1)
    s += '<text x="540" y="1090" text-anchor="middle" font-family="Arial Black" font-size="58" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">the hustle pays.</text>'
    if t > d * 0.3:
        s += '<text x="540" y="1165" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">but his body runs on ramen</text>'
        s += '<text x="540" y="1222" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">&amp; energy drinks...</text>'
    if t > d * 0.55:
        s += '<text x="540" y="1310" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#21f3ff" stroke="#111" stroke-width="8" paint-order="stroke">tomorrow, 5 AM:</text>'
        s += '<text x="540" y="1415" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">DISCIPLINE ARC.</text>'
    return finish(B.frame(s, ""), 20.17, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (6, sh_ride), (6, sh_door), (6, sh_jar), (7, sh_line), (6, sh_listing), (2, sh_smile),
         (5, sh_biz), (5, sh_turn), (4, sh_box), (3, R.sh_cry), (6, sh_rain), (6, sh_notdone), (7, sh_cliff)]
# low open, drives through the hustle, ducks at the zero tip, full on the jar + drop, muffled lowballs then swell at SOLD,
# full hope, ducks on the notification, SILENCE at CHARGEBACK, silent then muffled box, tears, low rain then lifts at the $20,
# swell at I'M NOT DONE, full cliffhanger.
AUDIO = [[(0, 0.55, True)], [(0, 0.9, False)], [(0, 0.85, False), (0.3, 0.5, True)], [(0, 0.9, False)], [(0, 0.85, False), (0.55, 1.0, False)],
         [(0, 0.45, True), (0.72, 1.0, False)], [(0, 1.0, False)], [(0, 1.0, False)], [(0, 0.35, True), (0.4, 0.0, False)],
         [(0, 0.0, False), (0.5, 0.2, True)], [(0, 0.25, True)], [(0, 0.35, True), (0.45, 0.6, False)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_hustle"; os.makedirs(sd, exist_ok=True)
        for f in os.listdir(sd): os.remove(f"{sd}/{f}")
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.9,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.9)):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
