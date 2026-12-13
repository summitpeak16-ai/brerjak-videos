"""Brerjak ep12 'Discipline Arc' (Act 2: grinding & learning - tiny wins, painful losses).
Callback: 5:00 AM alarm, DAY 12, jar $20.17, 'STEP 3: DISCIPLINE' -> THE RULES appear one by one (gym 5am, cold showers,
no junk food, no energy drinks) -> gym: can't lift the empty bar (REP 1... REP 1...), a grey bro curls the rack -> cold shower:
icicles, 'I SAW MY ANCESTORS', '*shrinkage*' -> barista shift: FREE day-old donuts, he chews celery -> the calendar fills,
saved money counts up to $96.17 (tiny win) -> bathroom mirror: 'IS THAT... AN AB?' (HOPE) -> punch-in DAY 7: UNSTOPPABLE ->
3 AM notification '2-FOR-1 PIZZA' SILENCE -> relapse: kitchen floor, boxes everywhere, -$61, '7 DAYS. 11 MINUTES.' -> tears ->
5 AM park run, grandma speed-walks past him: 'DAY 1. AGAIN.' -> 'I'M NOT DONE.' -> cliffhanger: 30 days later the jar hits
$1,000... 1 new DM: 'wanna 10x that?' -> THE $1,000 ACCOUNT (ep13)."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_discipline")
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

BAL0 = 20.17

def board12(t, jar_txt="$20.17", extra=None, step=True):
    s = goal_board(t).replace(">DAY 1<", ">DAY 12<")
    if step:
        s += note(240, 1170, -8, "#ffe14d", "STEP 3:", "DISCIPLINE", "#c0392b", 26)
    s += note(850, 1150, 7, "#ff8fb1", "JAR:", jar_txt)
    if extra:
        s += note(470, 870, -10, "#39ff88", extra[0], extra[1], "#111", 24)
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += DT.trash_bag(110, 1760, 1.0) + DT.bill_paper(250, 1840, -10, "OVERDUE") + DT.bill_paper(820, 1860, 12, "LATE FEE")
    s += DT.energy_can(170, 1640, -8, 0.8, crushed=True) + DT.energy_can(930, 1620, 10, 0.8, crushed=True)
    s += DT.dumbbell(990, 1800, 0.9, 10)
    return s

def jak_xy(x, feet, sc, bx, by):
    """screen coords of a point (bx,by) in jak body space"""
    return x + bx * sc, feet - 58 * sc + by * sc

# ---------------- shots ----------------
def sh_open(t, d):            # callback: 5:00 AM. DAY 12. jar $20.17. smashes the alarm -> DISCIPLINE ARC: ON.
    s = board12(t) + candle_light(t)
    on = t > d * 0.5
    if not on:
        jak = W.jak_stand("panic", 540, 1880, 1.0, ears_up=True) + CH.sweat(2, t, hx=540, hy=1400)
        clock = E.alarm_clock(800, 1560, t, ringing=True)
        txt = pop("5:00 AM. DAY 12.", 540, 1000, 92, "#ffe14d", -4)
    else:
        arms = [((-80, -196), (-150, -120)), ((80, -196), (150, -300))]
        jak = W.jak_stand("deadpan", 540, 1880, 1.0, arms=arms)
        clock = E.alarm_clock(800, 1560, t - d * 0.5, broken=True).replace(">SMASH!<", "><")
        txt = pop("DISCIPLINE ARC:", 540, 960, 88, "#ffffff", -4) + pop("ON.", 540, 1080, 120, "#39ff88", 3)
    return finish(B.frame(s + jak + clock, txt, zoom=1.0 + 0.1 * t / d, zc=(540, 1150)), BAL0, col="#ff3b5c", vig=0.45)

RULES = ["1. GYM AT 5 AM", "2. COLD SHOWERS", "3. NO JUNK FOOD", "4. NO ENERGY DRINKS"]
def sh_rules(t, d):           # THE RULES taped to the fridge, appearing one by one (each pops bigger)
    n = min(len(RULES), int(t / (d * 0.8 / len(RULES))) + 1)
    s = R.kitchen(t)
    s += ('<g transform="translate(540,1000) rotate(-3)" stroke="#111" stroke-width="7"><rect x="-330" y="-300" width="660" height="560" fill="#f4f1ea"/>'
          '<rect x="-60" y="-320" width="120" height="40" fill="#e8e0b0" opacity="0.8"/></g>'
          '<text x="540" y="790" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#c0392b" transform="rotate(-3 540 1000)">THE RULES</text>')
    for k in range(n):
        s += f'<text x="250" y="{900 + k * 90}" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="{52 if k == n - 1 else 46}" fill="#111" transform="rotate(-3 540 1000)">{RULES[k]}</text>'
    if n == len(RULES):
        s += '<text x="540" y="1240" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#c0392b" transform="rotate(-3 540 1000)">5. stop crying (optional)</text>'
    arms = [((-80, -196), (-150, -280)), ((80, -196), (60, -120))]
    jak = W.jak_stand("smirk", 900, 1900, 0.95, arms=arms)
    fg = (DT.energy_can(150, 1800, -10, 1.1, crushed=True) + DT.energy_can(250, 1830, 14, 1.0) + DT.trash_bag(380, 1860, 1.0) + DT.pizza_box(620, 1860, 0.9, -8) + DT.donut(560, 1760, 0.8, bite=True) + DT.roach(700, 1830, t))
    return finish(B.frame(s + jak + fg, "", zoom=1.0 + 0.06 * t / d, zc=(540, 1050)), BAL0, col="#ff3b5c", vig=0.3)

def sh_gym(t, d):             # 5:30 AM gym: the EMPTY bar wins. REP 1... REP 1... REP 1. a grey bro curls the rack.
    n = min(3, int(t / (d * 0.75 / 3)) + 1)
    s = DT.gym(t)
    x, feet, sc = 640, 1880, 0.95
    up = (t * 3) % 1 < 0.5
    wy = -300 if up else -250
    shake = 10 * math.sin(t * 70)
    arms = [((-80, -196), (-150, wy)), ((80, -196), (150, wy))]
    jak = W.jak_stand("panic", x, feet, sc, arms=arms, ears_up=True) + CH.sweat(4, t, hx=x, hy=1300)
    bx, by = jak_xy(x, feet, sc, 0, wy - 10)
    bar = DT.barbell(bx, by + shake, 0.85, 4 * math.sin(t * 50))
    bro = DT.gym_bro(250, 1860, 0.8, t, mood="smug" if n < 3 else "laugh", curl=True)
    txt = pop("REP 1...", 640, 1060, 80, "#ffffff", -5)
    if n >= 2:
        txt = pop("REP 1...", 640, 1000, 64, "#ffffff", -5) + pop("REP 1...", 640, 1080, 80, "#ffe14d", 4)
    if n >= 3:
        txt += pop("(the bar is empty)", 640, 1180, 50, "#ff8fb1", -3)
    return finish(B.frame(s + bro + jak + bar + DT.gym_fg(t), txt, zoom=1.02 + 0.05 * t / d, zc=(540, 1400)), BAL0, col="#ff3b5c", vig=0.3)

def sh_shower(t, d):          # cold shower: icicles, shaking. I SAW MY ANCESTORS. *shrinkage*
    s = DT.bathroom(t)
    x, feet, sc = 260, 1440, 0.9
    shake = 8 * math.sin(t * 90)
    arms = [((-80, -196), (-30, -150)), ((80, -196), (30, -150))]
    jak = W.jak_stand("panic", x + shake, feet, sc, arms=arms, ears_up=True)
    ice = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8fd3ff" opacity="0.18"/>'
    hx, hy = jak_xy(x + shake, feet, sc, 0, -420)
    fx = DT.cold_water(270, 690, t) + DT.icicles(hx, hy, 1.0)
    txt = pop("COLD SHOWER.", 640, 1000, 80, "#bfe3ff", -4)
    if t > d * 0.35:
        txt = pop("-2°C", 700, 960, 70, "#bfe3ff", -6) + pop("I SAW MY", 700, 1060, 78, "#ffffff", 3) + pop("ANCESTORS", 700, 1150, 78, "#ffffff", 3)
    if t > d * 0.7:
        txt += pop("*shrinkage*", 640, 1290, 56, "#ff8fb1", -6)
    return finish(B.frame(s + jak + fx + ice + DT.bathroom_fg(t), txt, zoom=1.03, zc=(540, 1300), shake=3 * math.sin(t * 60)), BAL0, col="#ff3b5c", vig=0.35)

def sh_donut(t, d):           # barista shift: FREE day-old donuts. coworker: 'just one?'. he chews celery.
    s = DT.cafe(t, tickets=5)
    co = DT.npc_stand(250, 1500, 0.95, coat="#6a7a6a", mood="smug", arm_up=True) + DT.donut(360, 1150, 0.9, bite=True)
    arms = [((-80, -196), (-120, -100)), ((80, -196), (110, -300))]
    jx, jf, jsc = 640, 1500, 1.1
    jak = W.jak_stand("deadpan" if t < d * 0.6 else "panic", jx, jf, jsc, arms=arms)
    cx, cy = jak_xy(jx, jf, jsc, 110, -300)
    cel = DT.celery(cx, cy + 40, 0.9, 10, bitten=min(2, int(t / (d / 3))))
    apron = ""
    txt = pop("NO JUNK FOOD: DAY 3", 540, 980, 62, "#ffe14d", -4)
    if t > d * 0.4:
        txt += pop('"just one?"', 300, 1080, 60, "#ff8fb1", 5)
    if t > d * 0.65:
        txt += pop("celery: 6 cal.", 760, 1080, 52, "#39ff88", -4)
    return finish(B.frame(s + co + jak + cel + apron + DT.pastry_case_fg(t).replace('translate(860,1270)', 'translate(930,1230) scale(0.8)') + DT.jar(940, 1880, 0.2, 'TIPS', '$0.40', sc=0.5) + DT.paper_cup(150, 1900, 1.0, txt='OAT')
    , txt, zoom=1.02 + 0.04 * t / d, zc=(540, 1300)), BAL0, col="#ff3b5c", vig=0.3)

SAVE = [(20.17, ""), (24.17, "no energy drink +$4"), (36.17, "no takeout +$12"), (61.17, "no 'treat yourself' +$25"), (96.17, "no impulse buys +$35")]
def sh_save(t, d):            # the calendar fills X by X, saved money counts up (tiny win)
    n = min(len(SAVE), int(t / (d * 0.8 / len(SAVE))) + 1)
    bal, lab = SAVE[n - 1]
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#4a4038"/>'
    s += DT.crack_free(100, 600) + DT.crack_free(980, 1400, 3)
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += '<path d="M-100 1560 L1200 1560 L1200 2100 L-100 2100 Z" fill="#5c544a" stroke="#111" stroke-width="8"/>'
    s += "".join(f'<path d="M{-100 + k * 140} 1560 L{-260 + k * 160} 2100" stroke="#4e473e" stroke-width="5"/>' for k in range(10))
    s += DT.trash_bag(90, 1880, 1.0) + DT.energy_can(420, 1880, 80, 1.0, crushed=True) + DT.roach(620, 1900, t)
    s += DT.habit_calendar(min(7, (n - 1) * 2 if n > 1 else 0) if n < len(SAVE) else 7, t)
    s += f'<g transform="translate(860,1680)">{DT.jar(0, 0, min(1, (bal - 10) / 100), sc=0.8)}</g>'
    s += DT.celery(160, 1760, 1.0, -8) + DT.celery(220, 1770, 1.0, 6) + DT.dumbbell(330, 1800, 1.0, -6)
    txt = pop(f"${bal:.2f}", 540, 1530, 96, "#39ff88", -4)
    if lab:
        txt += pop(lab, 540, 1640, 50, "#ffffff", 3)
    if n == len(SAVE):
        txt = pop("7 DAYS CLEAN.", 540, 1520, 84, "#ffe14d", -4) + pop(f"saved ${bal - 20.17:.0f}", 540, 1630, 64, "#39ff88", 3)
    return finish(B.frame(s, txt, zoom=1.0 + 0.05 * t / d, zc=(540, 1200)), bal, col="#39ff88", up=n > 1, vig=0.3)

def sh_mirror(t, d):          # bathroom mirror flex: IS THAT... AN AB?  (HOPE)
    s = DT.bathroom(t, mirror_sparkle=t > d * 0.4)
    x, feet, sc = 520, 1900, 1.05
    arms = [((-80, -196), (-170, -330)), ((80, -196), (170, -330))]
    jak = W.jak_stand("smirk" if t < d * 0.4 else "win", x, feet, sc, arms=arms, ears_up=True)
    ab = ""
    if t > d * 0.4:
        ax, ay = jak_xy(x, feet, sc, 0, -120)
        ab = (f'<circle cx="{ax:.0f}" cy="{ay:.0f}" r="60" fill="#fff6a0" opacity="0.35"/><rect x="{ax - 26:.0f}" y="{ay - 22:.0f}" width="52" height="42" rx="10" fill="#7b8cff" stroke="#111" stroke-width="5"/>'
              f'<path d="M{ax + 28:.0f} {ay - 30:.0f} L{ax + 34:.0f} {ay - 18:.0f} L{ax + 46:.0f} {ay - 14:.0f} L{ax + 34:.0f} {ay - 10:.0f} L{ax + 28:.0f} {ay + 2:.0f} L{ax + 22:.0f} {ay - 10:.0f} L{ax + 10:.0f} {ay - 14:.0f} L{ax + 22:.0f} {ay - 18:.0f} Z" fill="#fff6a0" stroke="#111" stroke-width="3"/>')
    txt = pop("DAY 7.", 540, 1000, 90, "#ffffff", -4)
    if t > d * 0.4:
        txt = pop("IS THAT...", 540, 980, 76, "#ffffff", -4) + pop("AN AB?!", 540, 1090, 110, "#39ff88", 4)
    return finish(B.frame(s + jak + ab + DT.bathroom_fg(t), txt, zoom=1.02 + 0.06 * t / d, zc=(540, 1400)), 96.17, col="#39ff88", up=True, vig=0.25)

def sh_smile(t, d):           # punch-in: UNSTOPPABLE
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#10301c"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1150 L{540 + 1400 * math.cos(a):.0f} {1150 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1230, 3.2, sface("win"))
    return finish(B.frame(s, pop("UNSTOPPABLE.", 540, 640, 100, "#39ff88", -6)), 96.17, col="#39ff88", up=True, vig=0.2)

def sh_turn(t, d):            # 3:00 AM. phone lights up: HUNGRY HARE - 2-FOR-1 PIZZA. silence.
    fr = d * 0.4
    inner = '<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#ffffff">3:00 AM</text>'
    if t < fr:
        a = t * 8
        inner += (f'<path d="M{540 + 50 * math.cos(a):.0f} {1000 + 50 * math.sin(a):.0f} A50 50 0 1 1 {540 + 50 * math.cos(a + 4):.0f} {1000 + 50 * math.sin(a + 4):.0f}" fill="none" stroke="#9aa3c7" stroke-width="12"/>'
                  '<text x="540" y="1120" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">bzzzt...</text>')
        return finish(B.frame(phone(inner, outer="#141414"), "", tint="rgba(0,0,0,0.2)"), 96.17, col="#9aa3c7", vig=0.55)
    inner += ('<g stroke="#111" stroke-width="8"><rect x="250" y="700" width="580" height="560" rx="30" fill="#3a1a0c"/></g>'
              '<text x="540" y="790" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#ff9f1a">HUNGRY HARE</text>'
              '<text x="540" y="900" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">2-FOR-1</text>'
              '<text x="540" y="990" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">PIZZA</text>'
              '<text x="540" y="1060" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="32" fill="#ffe14d">tonight only. u deserve it.</text>')
    inner += DT.pizza_box(540, 1180, 0.9, 0, open_=True)
    txt = pop("...", 540, 1780, 120, "#ff9f1a", -5) if t > fr + 0.3 else ""
    return finish(B.frame(phone(inner, outer="#2a160c"), txt, zoom=1.0 + 0.05 * (t - fr) / d, zc=(540, 1000)), 96.17, col="#ff3b5c", vig=0.55)

def sh_binge(t, d):           # relapse: kitchen floor at 3 AM in the fridge light. boxes everywhere. -$61.
    s = R.kitchen(t) + '<rect x="-100" y="-100" width="1300" height="2200" fill="#0b1030" opacity="0.45"/>'
    s += '<path d="M220 560 L-100 2100 L900 2100 Z" fill="#fffbd0" opacity="0.18"/>'
    pile = ""
    for k, (x, y, r) in enumerate(((680, 1560, -8), (710, 1510, 6), (670, 1460, -4), (900, 1640, 12), (930, 1590, -6))):
        pile += DT.pizza_box(x, y, 1.0, r)
    pile += DT.pizza_box(260, 1800, 1.0, -6, open_=True)
    for k in range(6):
        pile += DT.energy_can(120 + k * 160, 1880 - (k % 2) * 30, (k * 37) % 60 - 30, 0.9, crushed=k % 2 == 0)
    pile += DT.donut(820, 1800, 0.9, "#7a4a2a") + DT.donut(480, 1860, 0.8, bite=True)
    legs = [((-60, -60), (-110, 30)), ((60, -60), (110, 30))]
    arms = [((-80, -196), (-130, -110)), ((80, -196), (150, -240))]
    jx, jf, jsc = 520, 1760, 0.95
    jak = W.jak_stand("deadpan", jx, jf, jsc, legs=legs, arms=arms)
    sx, sy = jak_xy(jx, jf, jsc, 150, -240)
    slice_ = f'<path d="M{sx:.0f} {sy:.0f} L{sx + 60:.0f} {sy - 90:.0f} L{sx + 100:.0f} {sy - 50:.0f} Z" fill="#e8b84a" stroke="#111" stroke-width="5"/><circle cx="{sx + 62:.0f}" cy="{sy - 54:.0f}" r="9" fill="#c0392b"/>'
    sauce = ""
    txt = pop("RELAPSE.", 540, 1000, 110, "#ff3b5c", -5)
    if t > d * 0.45:
        txt = pop("7 DAYS.", 540, 960, 88, "#ffffff", -4) + pop("11 MINUTES.", 540, 1070, 92, "#ff3b5c", 3) + pop("-$61", 820, 1200, 80, "#ff3b5c", -6)
    return finish(B.frame(s + pile + jak + slice_ + sauce + DT.roach(980, 1860, t), txt, zoom=1.03 + 0.05 * t / d, zc=(540, 1500)),
                  96.17 if t < d * 0.45 else 35.17, col="#ff3b5c", vig=0.5)

def sh_run(t, d):             # 5 AM park run: DAY 1. AGAIN. grandma speed-walks past him.
    s = DT.park_dawn(t)
    k = t / d
    x = 300 + 260 * k
    sw = 40 * math.sin(t * 16)
    legs = [((-26, -40), (-10 + sw, 40)), ((26, -40), (10 - sw, 40))]
    arms = [((-80, -196), (-130, -160 + sw)), ((80, -196), (130, -160 - sw))]
    jak = W.jak_stand("panic" if k > 0.5 else "deadpan", x, 1720, 0.85, legs=legs, arms=arms) + CH.sweat(3, t, hx=x, hy=1300)
    gx = -100 + 1100 * k
    gm = DT.grandma(gx, 1800, 0.85, t, arm=False)
    gm += f'<path d="M{gx + 60:.0f} 1600 l40 -10 M{gx + 60:.0f} 1640 l50 -4" stroke="#111" stroke-width="5"/>' if k > 0.4 else ""
    txt = pop("5 AM. DAY 1.", 540, 980, 86, "#ffffff", -4) + pop("AGAIN.", 540, 1090, 100, "#ffe14d", 4)
    if k > 0.55:
        txt += pop("(grandma: lapping him)", 540, 1200, 48, "#ff8fb1", -3)
    return finish(B.frame(s + jak + gm + DT.park_fg(t), txt, zoom=1.02 + 0.04 * k, zc=(540, 1500)), 35.17, col="#39ff88", vig=0.3)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE.
    turn = t > d * 0.45
    s = board12(t, "$35.17", extra=("DAY 1", "(AGAIN)") if turn else None) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1840, 1.0, legs=legs, arms=[((-90, -170), (-130, -230)), ((90, -170), (70, -90))])
    jak += DT.celery(390, 1560, 0.9, -10)
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(discipline > motivation)", 540, 1210, 46, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), 35.17, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: 30 days later. the jar: $1,000. 1 new DM: 'wanna 10x that?'
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1a1412"/>'
    s += '<text x="540" y="560" text-anchor="middle" font-family="Arial Black" font-size="62" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">30 days later...</text>'
    s += DT.jar(540, 940, 1.0, "TRADING FUND", "$1,000.00", sc=1.1)
    s += '<path d="M-100 1660 L1200 1660 L1200 2100 L-100 2100 Z" fill="#2a2220" stroke="#111" stroke-width="6"/>'
    s += DT.celery(130, 1790, 1.1, -10) + DT.celery(190, 1800, 1.1, 8) + DT.dumbbell(360, 1760, 1.2, -8) + DT.dumbbell(940, 1780, 1.1, 12, col="#5a3a3a")
    s += DT.habit_calendar(14, t).replace('translate(540,1030) rotate(-2)', 'translate(930,1780) rotate(6) scale(0.25)').replace('rotate(-2 540 1030)', 'translate(697,1522) scale(0.25) rotate(-2 540 1030)') if False else ''
    s += DT.energy_can(640, 1760, 90, 1.0, crushed=True) + '<text x="640" y="1850" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#ff8fb1">(last can, 30 days ago)</text>'
    s += DT.sticky(900, 1800, 8) if hasattr(DT, "sticky") else ''
    if t > d * 0.35:
        s += ('<g stroke="#111" stroke-width="6"><rect x="190" y="1030" width="700" height="170" rx="30" fill="#2a3150"/></g>'
              '<text x="230" y="1090" font-family="Arial Black" font-size="30" fill="#ff8fb1">1 NEW DM - @crypto_kingg_88</text>'
              '<text x="230" y="1160" font-family="Arial" font-weight="bold" font-size="40" fill="#ffffff">"hey bro... wanna 10x that?"</text>')
    if t > d * 0.6:
        s += '<text x="540" y="1270" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#21f3ff" stroke="#111" stroke-width="8" paint-order="stroke">tomorrow:</text>'
        s += '<text x="540" y="1365" text-anchor="middle" font-family="Arial Black" font-size="76" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">THE $1,000 ACCOUNT.</text>'
    return finish(B.frame(s, ""), 1000.00 if t > d * 0.1 else 35.17, col="#39ff88", up=True, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (6, sh_rules), (7, sh_gym), (5, sh_shower), (6, sh_donut), (6, sh_save), (5, sh_mirror), (2, sh_smile),
         (5, sh_turn), (5, sh_binge), (3, R.sh_cry), (6, sh_run), (6, sh_notdone), (7, sh_cliff)]
# low open -> full when he smashes the alarm, drives through the rules/gym, muffled shivering shower, full through the savings,
# swell at the ab, ducks on the 3 AM buzz, SILENCE at the pizza deal, muffled relapse, tears, lifts on the run,
# swell at I'M NOT DONE, full cliffhanger.
AUDIO = [[(0, 0.5, True), (0.5, 0.95, False)], [(0, 0.9, False)], [(0, 0.95, False)], [(0, 0.55, True), (0.35, 0.8, False)],
         [(0, 0.85, False)], [(0, 0.9, False)], [(0, 0.8, False), (0.4, 1.0, False)], [(0, 1.0, False)],
         [(0, 0.35, True), (0.4, 0.0, False)], [(0, 0.0, False), (0.45, 0.25, True)], [(0, 0.25, True)],
         [(0, 0.45, True), (0.5, 0.7, False)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_discipline"; os.makedirs(sd, exist_ok=True)
        for f in os.listdir(sd): os.remove(f"{sd}/{f}")
        only = [int(a) for a in sys.argv[3:]] if len(sys.argv) > 3 else None
        for i, (b, fn) in enumerate(SHOTS):
            if only and i not in only: continue
            dd = b * BEAT
            for u in ((dd * 0.9,) if len(sys.argv) < 3 or sys.argv[2] == "1" else (dd * 0.3, dd * 0.9)):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
