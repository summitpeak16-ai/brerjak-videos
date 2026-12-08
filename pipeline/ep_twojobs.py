"""Brerjak ep07 'Two Jobs' (Act 1: struggles & dreams).
Callback: RENT DUE TONIGHT + 2 jobs called back -> 10 PM night guard: coffee #1..#4, the clock crawls -> CCTV at 3:47 AM:
a raccoon, a vending-machine thief, a shadow... and CAM 4: the guard, asleep -> dreams of SLEEPING IN (silk bed,
WAKE UP: NEVER) -> BEEP 4:45 AM -> 5 AM barista: the orders escalate ('extra hot... but iced') -> micro-sleep, the
latte overflows onto a Karen ('I want your MANAGER') -> PAYDAY +$1,200 (HOPE, goal bar jumps) -> smile punch-in ->
the deductions land one by one (uniform, parking, the mug, taxes, 'vibes fee') -> $1.31. SILENCE -> asleep on the
train, drooling on a stranger, 9 stops past home -> tears -> 'I'M NOT DONE.' -> cliffhanger: a guru ad:
'turn $997 into $1,000,000' ...he has $1.31 -> ep08 The Course Scam."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_twojobs")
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
BAL = 0.31
PAY = 1200.31
DEDUCT = [("UNIFORM", 180.00), ("PARKING", 150.00), ("BROKEN MUG", 40.00), ("\"TEAM PIZZA\"", 65.00), ("TAXES", 310.00), ("\"VIBES FEE\"", 454.00)]
FINAL = round(PAY - sum(v for _, v in DEDUCT), 2)          # $1.31

def board6(t, sleep_note=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 6<")
    s += note(240, 1170, -8, "#ff8fb1", "RENT:", "TONIGHT!!")
    s += note(850, 1150, 7, "#ffe14d", "GUARD 10PM", "BARISTA 5AM", fs=24)
    if sleep_note:
        s += note(470, 870, -10, "#39ff88", "SLEEP:", "WHEN RICH", "#111", 24)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    return s

# ---------------- shots ----------------
def sh_open(t, d):            # callback: RENT DUE TONIGHT + 2 jobs
    s = board6(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    txt = pop("RENT DUE TONIGHT.", 540, 1430, 86, "#ff3b5c", -4)
    if t > d * 0.5:
        txt += pop("2 JOBS. 0 SLEEP.", 540, 1550, 74, "#ffe14d", 4)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1000)), BAL, vig=0.45)

def guard_jak(face, x, y, sc, rot=0, cup=True):
    cupsvg = DT.paper_cup(116, -150, 0.9) if cup else ""
    return W.jak_stand(face, x, y, sc, rot=rot, arms=[((-80, -196), (-60, -110)), ((90, -200), (116, -170))],
                       top=DT.GUARD_CAP + cupsvg)

def sh_guard(t, d):           # 10 PM night guard: coffee #1..#4, the clock crawls
    n = min(4, int(t / (d / 4)) + 1)
    hour = [10, 12, 2, 3][n - 1]
    body = DT.security_lobby(t, hour=hour) + DT.janitor(200, 1520, 0.75, t)
    nod = (0, 4, 10, 18)[n - 1] * (0.5 + 0.5 * math.sin(t * 6))
    jak = guard_jak("smirk" if n == 1 else ("deadpan" if n < 4 else "panic"), 560, 1960, 1.15, rot=nod)
    txt = pop("10 PM: NIGHT GUARD.", 540, 830, 64, "#ffffff", -4)
    txt += pop(f"coffee #{n}", 860, 1180 + 0 * n, 56 + 6 * n, "#ffe14d", 6)
    txt += pop(("10 PM", "12 AM", "2 AM", "3 AM")[n - 1], 230, 1240, 60, "#bfe3ff", -6)
    return finish(B.frame(body + jak + DT.guard_desk_fg(t, cups=n * 2), txt, tint="rgba(10,10,40,0.18)",
                          zoom=1.02 + 0.06 * t / d, zc=(560, 1400)), BAL, vig=0.2 + 0.06 * n)

def sh_cctv(t, d):            # 3:47 AM on the cameras... CAM 4: that's him, asleep
    s = DT.cctv_close(t, sleeping=True)
    txt = pop("3:47 AM.", 300, 560, 0, "#ffffff", 0)
    txt = ""
    if t > d * 0.5:
        txt += pop("CAM 4: ...that's me.", 540, 1830, 64, "#ff3b5c", -3)
    zk = 0.0 if t < d * 0.5 else min(1, (t - d * 0.5) / (d * 0.3))
    return finish(B.frame(s, txt, zoom=1.0 + 0.35 * zk, zc=(780, 1430)), BAL, vig=0.5)

C_DY = 140
def sh_dream(t, d):           # asleep at the desk: dreams of SLEEPING IN ... BEEP BEEP 4:45 AM
    alarm = t > d * 0.8
    body = DT.security_lobby(t, hour=4)
    jak = guard_jak("deadpan" if not alarm else "panic", 330, 1960, 1.15, rot=(-22 if not alarm else 0), cup=False)
    fg = DT.guard_desk_fg(t, cups=9)
    if not alarm:
        z = "".join(pop("z", 470 + 40 * k, 1300 - 60 * k - 20 * math.sin(t * 4 + k), 44 + 10 * k, "#bfe3ff", -10) for k in range(3))
        cloud = f'<g transform="translate(0,{C_DY})">{R.cloud_svg((330, 1180))}</g>' + DT.sleep_dream_cloud(t, C_DY)
        return finish(B.frame(body + jak + fg + cloud, z + pop("...sleeping in.", 760, 1470, 62, "#39ff88", -4),
                              tint="rgba(10,10,40,0.15)"), BAL, vig=0.25)
    clock = E.alarm_clock(800, 1440, t, ringing=True, txt="4:45")
    txt = pop("BEEP BEEP", 700, 900, 100, "#ff3b5c", -8) + pop("4:45 AM. JOB #2.", 540, 1060, 70, "#ffe14d", 4)
    return finish(B.frame(body + jak + fg + clock, txt, shake=8 * math.sin(t * 70), zoom=1.05, zc=(540, 1300)), BAL, vig=0.3)

def barista_jak(face, x, y, sc, rot=0, pour=False):
    arms = [((-80, -196), (-40, -120)), ((90, -200), (140, -240))] if pour else [((-80, -196), (-60, -110)), ((90, -200), (120, -150))]
    top = DT.APRON + ('<g transform="translate(150,-260) rotate(70)" stroke="#111" stroke-width="5"><path d="M-20 -30 L24 -30 L30 30 L-26 30 Z" fill="#c9ced6"/></g>' if pour else "")
    return W.jak_stand(face, x, y, sc, rot=rot, arms=arms, top=top)

def customers(t, n=4, karen=False, soaked=False):
    s = ""
    pos = [(1000, 1500, 0.7), (880, 1520, 0.72), (1030, 1960, 1.05), (860, 1940, 1.0)]
    for k, (x, y, sc) in enumerate(pos[:n]):
        if karen and k == 3:
            s += DT.role_npc("karen", x, y, sc, "smug" if not soaked else "laugh", t, arm_up=soaked)
            if soaked:
                s += (f'<g opacity="0.85"><path d="M{x - 50} {y - 420} C{x - 30} {y - 330} {x + 40} {y - 330} {x + 60} {y - 420} L{x + 50} {y - 150} L{x - 40} {y - 160} Z" fill="#6b4a33"/></g>')
        else:
            s += DT.role_npc("job", x, y, sc, "meh", t)
    return s

def sh_barista(t, d):         # 5 AM barista: the orders escalate
    n = min(4, int(t / (d / 4)) + 1)
    body = DT.cafe(t, tickets=2 + 2 * n)
    jak = barista_jak(("smirk", "alert", "deadpan", "panic")[n - 1], 360, 1910, 1.15)
    orders = [("\"oat latte\"", "#ffffff"), ("\"half-caf, triple, upside down\"", "#bfe3ff"),
              ("\"extra hot... but iced\"", "#ffe14d"), ("\"and spell my name right\"", "#ff8fb1")]
    txt = pop("5 AM: BARISTA.", 360, 860, 64, "#ffffff", -4)
    for k in range(n):
        o, c = orders[k]
        txt += pop(o, 640 if k % 2 else 560, 1020 + k * 100, 40 + 3 * k, c, (-4, 4, -3, 5)[k])
    sw = CH.sweat(2 * n, t, hx=360, hy=1500) if n > 2 else ""
    return finish(B.frame(body + jak + sw + customers(t, 4) + DT.cafe_counter_fg(t), txt, zoom=1.02 + 0.03 * n, zc=(540, 1450)), BAL, vig=0.1 + 0.05 * n)

def sh_spill(t, d):           # micro-sleep: the latte overflows onto Karen
    spill = t > d * 0.4
    body = DT.cafe(t, tickets=9)
    jak = barista_jak("deadpan" if not spill else "panic", 380, 1910, 1.15, pour=True)
    cup = DT.paper_cup(560, 1560, 1.2, lid=False, txt="KARN")
    stream = '<path d="M560 1270 C556 1350 566 1420 560 1490" stroke="#6b4a33" stroke-width="16" fill="none"/>'
    if spill:
        stream += ('<path d="M530 1486 C500 1520 490 1560 480 1600 M590 1486 C640 1500 700 1470 760 1440" stroke="#6b4a33" stroke-width="14" fill="none"/>'
                   '<ellipse cx="520" cy="1600" rx="120" ry="18" fill="#6b4a33" stroke="#111" stroke-width="5"/>'
                   + "".join(f'<circle cx="{720 + 40 * k}" cy="{1380 - 30 * k + 20 * math.sin(t * 9 + k):.0f}" r="{12 - 2 * k}" fill="#6b4a33"/>' for k in range(4)))
    z = "" if spill else "".join(pop("z", 280 + 40 * k, 1120 - 50 * k, 40 + 8 * k, "#bfe3ff", -10) for k in range(3))
    txt = z + pop("micro-sleep...", 360, 860, 60, "#bfe3ff", -4)
    if spill:
        txt += pop("I WANT YOUR", 760, 980, 58, "#ff8fb1", 5) + pop("MANAGER.", 780, 1060, 70, "#ff3b5c", 5)
    return finish(B.frame(body + jak + customers(t, 4, karen=True, soaked=spill) + stream + DT.cafe_counter_fg(t) + cup, txt,
                          shake=(6 * math.sin(t * 60) if spill else 0), zoom=1.04, zc=(600, 1450)), BAL, vig=0.2)

def bank_app(rows, bal, col, flash=False):
    s = ('<text x="540" y="560" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">BANK OF SADNESS</text>'
         f'<text x="540" y="680" text-anchor="middle" font-family="Arial Black" font-size="104" fill="{col}">${bal:,.2f}</text>'
         '<path d="M260 730 L820 730" stroke="#2b3156" stroke-width="4"/>')
    for k, (lab, amt, c) in enumerate(rows):
        y = 800 + k * 92
        s += (f'<rect x="250" y="{y - 52}" width="580" height="80" rx="16" fill="#151a33" stroke="#111" stroke-width="4"/>'
              f'<text x="280" y="{y}" font-family="Arial Black" font-size="34" fill="#ffffff">{lab}</text>'
              f'<text x="800" y="{y}" text-anchor="end" font-family="Arial Black" font-size="34" fill="{c}">{amt}</text>')
    return s

def sh_payday(t, d):          # PAYDAY: +$1,200 (HOPE)
    k = min(1, t / (d * 0.5))
    bal = BAL + (PAY - BAL) * k
    inner = bank_app([("DIRECT DEPOSIT", "+$1,200.00", "#39ff88")] if k > 0.2 else [], bal, "#39ff88")
    s = C.phone_frame(inner, outer="#0d2a17")
    for j in range(10):
        a = j * math.pi / 5 + t
        s += f'<path d="M540 1100 L{540 + 1400 * math.cos(a):.0f} {1100 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.06"/>'
    txt = pop("PAYDAY!!!", 540, 1250, 120, "#39ff88", -8) if k >= 1 else ""
    if t > d * 0.75:
        txt += pop("RENT = PAID??", 540, 1400, 80, "#ffe14d", 5)
    return finish(B.frame(s, txt, zoom=1.0 + 0.05 * t / d, zc=(540, 1000)), bal, col="#39ff88", up=True, vig=0.2)

def sh_smile(t, d):           # punch-in: hope (green rays)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0d2a17"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1050 L{540 + 1400 * math.cos(a):.0f} {1050 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.1"/>'
    s += DT.jak_head(540, 1130, 3.2, sface("win"))
    return B.frame(s, pop("WE'RE SO BACK", 540, 640, 92, "#39ff88", -6))

def sh_deduct(t, d):          # the deductions land one by one ... $1.31. silence.
    build = d * 0.72
    n = min(len(DEDUCT), int(t / (build / len(DEDUCT))) + 1) if t < build else len(DEDUCT)
    bal = round(PAY - sum(v for _, v in DEDUCT[:n]), 2)
    rows = [("DIRECT DEPOSIT", "+$1,200.00", "#39ff88")] + [(lab, f"-${v:,.2f}", "#ff3b5c") for lab, v in DEDUCT[:n]]
    done = t >= build
    col = "#ff3b5c" if n > 2 else "#ffe14d"
    s = C.phone_frame(bank_app(rows, bal, col), outer="#2a0c12" if done else "#1a1d2e")
    txt = ""
    if done:
        txt = pop("...$1.31", 540, 1560, 120, "#ff3b5c", -5)
    return finish(B.frame(s, txt, zoom=1.0 + 0.1 * min(1, t / build), zc=(540, 1000), shake=(3 * math.sin(t * 60) if not done else 0),
                          tint=("rgba(40,0,0,0.2)" if done else None)), bal, vig=0.3 + (0.3 if done else 0.25 * t / build))

def sh_train(t, d):           # asleep on the train, drooling on a stranger, 9 stops past home
    s = E.subway_bg(t)
    sway = 3 * math.sin(t * 3)
    jak = W.jak_stand("deadpan", 520, 1600, 1.0, rot=22 + sway, legs=[((-50, -60), (-70, 30)), ((50, -60), (70, 30))],
                      top=DT.APRON)
    drool = f'<path d="M700 {1160 + 6 * math.sin(t * 5):.0f} C704 1200 700 1240 706 {1270 + 20 * (t / d):.0f}" stroke="#bfe3ff" stroke-width="10" fill="none"/>'
    z = "".join(pop("z", 760 + 40 * k, 980 - 60 * k - 15 * math.sin(t * 4 + k), 44 + 10 * k, "#bfe3ff", -10) for k in range(3))
    stops = min(9, 1 + int(9 * t / (d * 0.8)))
    txt = z + pop("home time... asleep.", 540, 820, 60, "#ffffff", -4)
    txt += pop(f"missed stop #{stops}", 540, 1720, 70, "#ffe14d", 4)
    if t > d * 0.6:
        txt += pop("bro.", 900, 1460, 60, "#ff8fb1", 8)
    return finish(B.frame(s + jak + drool + DT.trash_bag(120, 1800, 0.9) + DT.bill_paper(930, 1840, 12, "LAST STOP"), txt,
                          tint="rgba(10,10,40,0.2)", zoom=1.03 + 0.04 * t / d, zc=(560, 1300)), FINAL, vig=0.35)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: SLEEP: WHEN RICH)
    turn = t > d * 0.45
    s = board6(t, sleep_note=turn) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))],
                      top=DT.GUARD_CAP)
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(sleep is for the rich)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), FINAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: the guru ad ... $997. he has $1.31
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    k = min(1, t / 0.35)
    s += DT.phone_notif(540, 660, 0.55 + 0.35 * k, "Landlord - Gary", "rent. STILL. due.", "last chance.")
    if t > d * 0.3:
        k2 = min(1, (t - d * 0.3) / 0.35)
        s += DT.phone_notif(540, 940, 0.55 + 0.35 * k2, "AD - Guru Trades", "turn $997 into", "$1,000,000 (3 spots left)")
    s += '<text x="540" y="1250" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">$997 COURSE.</text>'
    s += '<text x="540" y="1355" text-anchor="middle" font-family="Arial Black" font-size="80" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">does he buy it?</text>'
    s += '<text x="540" y="1420" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">balance: $1.31</text>'
    return finish(B.frame(s, ""), FINAL, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (7, sh_guard), (4, sh_cctv), (7, sh_dream), (8, sh_barista), (4, sh_spill), (5, sh_payday), (2, sh_smile),
         (7, sh_deduct), (6, sh_train), (3, R.sh_cry), (7, sh_notdone), (7, sh_cliff)]
AUDIO = [[(0, 0.55, True)], [(0, 0.85, False)], [(0, 0.5, True)], [(0, 0.3, True), (0.8, 1.0, False)], [(0, 0.9, False)],
         [(0, 0.9, False), (0.4, 1.0, False)], [(0, 0.8, False), (0.5, 1.0, False)], [(0, 1.0, False)],
         [(0, 0.6, False), (0.35, 0.35, True), (0.72, 0.0, False)], [(0, 0.35, True)], [(0, 0.25, True)],
         [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_twojobs"; os.makedirs(sd, exist_ok=True)
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in (dd * 0.3, dd * 0.9):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
