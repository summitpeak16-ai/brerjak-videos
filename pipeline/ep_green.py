"""Brerjak ep09 'First Green Day' (Act 2: grinding & learning - tiny wins, painful losses).
Callback: $12 in tips -> his FIRST REAL TRADE (goal board DAY 9) -> the free public library PC (session ends in 0:59) ->
thumb trembling over BUY, $12 ALL IN (music ducks) -> the numbers count up one by one +$0.40 ... +$12.00 = +100% (HOPE) ->
'WE'RE RICH!!!' in the library - librarian: SHHHHH -> smile punch-in -> celebrates like he won the lottery: makes it rain
($12 in ones), sprays a soda like champagne ('bro it's 12 dollars') -> cafe: the most expensive latte, 'treat yourself
king' (-$6) -> calculator: if it doubles every day... MILLIONAIRE BY DEC 26 -> in bed, dreams of mom's house -> 'one last
check...' -> reconnecting... SILENCE -> -98% -> tears -> 'I'M NOT DONE.' (new note: TAKE PROFIT) -> cliffhanger:
3 AM. THE LIBRARY. he's going to learn the charts -> ep10 Studying Charts."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_green")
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

# Act 2 banner (smaller type so the longer line fits the white box)
R.BANNER = "day in the life of a grinding trader:"
_banner = E.banner
E.banner = lambda text="": _banner(text).replace('font-size="42"', 'font-size="37"')

BAL0 = 12.31             # $12 tips + $0.31
LEFT = 0.31              # after going all in with $12
PEAK = 24.31             # +100%
SPENT = 18.31            # after the $6 latte
FINAL = 0.67             # $18 position -98% + 0.31

def board9(t, profit_note=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 9<")
    s += note(240, 1170, -8, "#ff8fb1", "RENT:", "OVERDUE")
    s += note(850, 1150, 7, "#ffe14d", "$12 TIPS =", "1ST TRADE!", fs=24)
    if profit_note:
        s += note(470, 870, -10, "#39ff88", "TAKE PROFIT", "NEXT TIME!!", "#111", 24)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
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

# ---------------- shots ----------------
def sh_open(t, d):            # callback: $12 in tips. DAY 9. his first real trade.
    s = board9(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    cash = "".join(DT.dollar_bill(700 + 26 * k, 1560 - 8 * k, -10 + 7 * k, 0.9) for k in range(4))
    txt = pop("$12 IN TIPS.", 540, 1000, 84, "#39ff88", -4)
    if t > d * 0.5:
        txt += pop("first REAL trade.", 540, 1110, 74, "#ffe14d", 4)
    return finish(B.frame(s + jak + cash, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1100)), BAL0, col="#ffe14d", vig=0.45)

def sh_library(t, d):         # the free public library PC. session ends in 0:59.
    body = DT.library(t)
    jak = CH.jak_back(t, 0.15, x=330, y=1700, sc=0.85)
    secs = max(0, 59 - int(t * 4))
    timer = (f'<g transform="translate(330,1170)"><rect x="-58" y="-26" width="116" height="36" fill="#0b0f22" opacity="0.8"/>'
             f'<text x="0" y="2" text-anchor="middle" font-family="Courier New, monospace" font-weight="bold" font-size="24" fill="#ff3b5c">0:{secs:02d}</text></g>')
    txt = pop("free wifi.", 540, 860, 62, "#bfe3ff", -4)
    if t > d * 0.4:
        txt += pop("PC session ends in 0:59", 560, 1460, 50, "#ff3b5c", 3)
    return finish(B.frame(body + timer + jak + DT.library_fg(t), txt, zoom=1.02 + 0.05 * t / d, zc=(400, 1300)), BAL0, col="#ffe14d", vig=0.2)

def sh_hover(t, d):           # thumb trembling over BUY. $12. all in.
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             '<text x="540" y="580" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">$0.0000039</text>'
             + C.candles([60, 80, 70, 90, 85, 100, 95, 110, 105], lambda i: "#39ff88" if i % 2 else "#ff3b5c")
             + '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#39ff88"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="78" fill="#111">BUY</text>'
             '<text x="540" y="1350" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffffff">AMOUNT: $12.00 (ALL IN)</text>')
    sw = CH.sweat(5, t, hx=860, hy=760)
    return finish(B.frame(phone(inner) + paw(t, d) + sw, pop("all in... again?", 540, 1730, 70, "#ffffff", -4),
                          shake=2 * math.sin(t * 50), zoom=1.0 + 0.06 * t / d, zc=(540, 1300)), BAL0, col="#ffe14d", vig=0.35 + 0.2 * t / d)

STEPS = [0.40, 1.10, 3.00, 6.50, 9.80, 12.00]
def sh_count(t, d):           # numbers count up... one... by... one. +100%
    n = min(len(STEPS), int(t / (d * 0.8 / len(STEPS))) + 1)
    gain = STEPS[n - 1]
    pct = gain / 12 * 100
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             f'<text x="540" y="600" text-anchor="middle" font-family="Arial Black" font-size="{80 + 4 * n}" fill="#39ff88">+${gain:.2f}</text>'
             f'<text x="540" y="680" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#39ff88">+{pct:.0f}%</text>'
             + C.candles([60, 70, 80, 90, 105, 120, 140, 160, 160 + 40 * n], lambda i: "#39ff88"))
    s = phone(inner, outer=("#1a1d2e", "#14261c", "#0f2a18", "#0d2a17", "#0b3018", "#0a3a1a")[n - 1])
    txt = pop(("+$0.40", "+$1.10", "+$3", "+$6.50", "+$9.80", "+$12!!")[n - 1], 820 - (n % 2) * 600, 1700 - 10 * n, 56 + 8 * n, "#39ff88", (-8, 6)[n % 2])
    if n == len(STEPS):
        txt += pop("+100%?!", 540, 1080, 130, "#ffe14d", -6)
    bal = LEFT + 12 + gain
    return finish(B.frame(s, txt, zoom=1.0 + 0.03 * n, zc=(540, 900), shake=(3 * math.sin(t * 60) if n == len(STEPS) else 0)),
                  bal, col="#39ff88", up=True, vig=0.3 - 0.04 * n)

def sh_shh(t, d):             # 'WE'RE RICH!!!' in the library. SHHHHHH.
    body = DT.library(t)
    arms = [((-80, -196), (-150, -330)), ((90, -200), (160, -330))]
    hop = abs(math.sin(t * 9)) * 40
    chair = ('<g stroke="#111" stroke-width="6"><rect x="250" y="1560" width="200" height="30" rx="6" fill="#e07a3a"/>'
             '<path d="M270 1590 L260 1700 M430 1590 L440 1700" stroke-width="10"/></g>')
    jak = W.jak_stand("win", 350, 1560 - hop, 0.95, arms=arms, ears_up=True)
    lib = DT.librarian(820, 1780, 1.05, t, angry=t > d * 0.35)
    txt = pop("WE'RE RICH!!!", 380, 870, 96, "#39ff88", -8)
    if t > d * 0.35:
        txt += pop("SHHHHHHH!!", 760, 1180, 110 + 20 * min(1, (t - d * 0.35) / 0.3), "#ff3b5c", 6)
    return finish(B.frame(body + chair + jak + lib + DT.library_fg(t), txt, shake=4 * math.sin(t * 60), zoom=1.03, zc=(540, 1400)), PEAK, col="#39ff88", up=True, vig=0.1)

def sh_smile(t, d):           # punch-in: his first green day
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0d2a17"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1100 L{540 + 1400 * math.cos(a):.0f} {1100 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.1"/>'
    s += DT.jak_head(540, 1180, 3.2, sface("win"))
    return finish(B.frame(s, pop("FIRST GREEN DAY", 540, 640, 84, "#39ff88", -6)), PEAK, col="#39ff88", up=True, vig=0.2)

def sh_party(t, d):           # celebrates like he won the lottery: makes it rain ($12). soda champagne.
    body = DT.storefronts(t)
    npcs = (DT.npc_stand(820, 1820, 0.95, coat="#7c838d", mood="meh") + DT.npc_stand(990, 1760, 0.85, coat="#6b7480", mood="smug", hair="#2b2b35"))
    arms = [((-80, -196), (-160, -300)), ((90, -200), (150, -150))]
    jak = W.jak_stand("win", 360, 1860, 1.05, arms=arms, top=DT.party_hat() + W.gold_chain(), ears_up=True)
    bills = ""
    for k in range(12):
        ph = (t * 0.7 + k / 12) % 1
        x = 120 + (k * 137) % 640 + 40 * math.sin(t * 4 + k)
        bills += DT.dollar_bill(x, 560 + 1300 * ph, 40 * math.sin(t * 5 + k * 1.7), 0.8)
    spray = DT.soda_spray(500, 1580, t)
    txt = pop("MAKING IT RAIN", 400, 1000, 82, "#39ff88", -6)
    if t > d * 0.5:
        txt += pop("bro it's 12 dollars", 800, 1220, 50, "#ffffff", 4)
    return finish(B.frame(body + npcs + jak + spray + bills + DT.sidewalk_fg(t), txt, zoom=1.03, zc=(540, 1400)), PEAK, col="#39ff88", up=True, vig=0.1)

def sh_latte(t, d):           # the most expensive latte. treat yourself king. -$6
    body = DT.cafe(t, tickets=5)
    bar = DT.role_npc("job", 360, 1700, 1.0, "smug", t)
    cup = DT.paper_cup(560, 1540, 1.3, txt="$6")
    arms = [((-80, -196), (-140, -250)), ((90, -200), (130, -120))]
    jak = W.jak_stand("smirk", 860, 1960, 1.05, arms=arms, top=DT.party_hat("#39ff88") + W.gold_chain())
    paid = t > d * 0.5
    txt = pop("the BIGGEST latte.", 540, 900, 66, "#ffe14d", -4)
    if paid:
        txt += pop("treat yourself king", 540, 1020, 58, "#ff8fb1", 3) + pop("-$6", 860, 1250, 90, "#ff3b5c", -6)
    return finish(B.frame(body + bar + DT.cafe_counter_fg(t) + cup + jak, txt, zoom=1.03, zc=(600, 1450)),
                  SPENT if paid else PEAK, col="#ff3b5c" if paid else "#39ff88", up=not paid, vig=0.12)

CALC = ["$18", "x2 = $36", "x2 = $72", "x2 = $144", "x2 = $288", "...", "DAY 16:", "$1,179,648"]
def sh_calc(t, d):            # if it doubles every day... MILLIONAIRE BY DEC 26
    n = min(len(CALC), int(t / (d * 0.75 / len(CALC))) + 1)
    s = DT.calc_screen(CALC[:n], t)
    s += DT.sticky(110, 600, -10) + DT.sticky(980, 700, 8, "#ff8fb1") + DT.bill_paper(140, 1800, -12, "RENT") + DT.bill_paper(960, 1820, 10, "OVERDUE")
    txt = pop("if it doubles every day...", 540, 1250, 56, "#ffffff", -3)
    if n == len(CALC):
        txt = pop("MILLIONAIRE BY DEC 26", 540, 1250, 68, "#39ff88", -3)
    return finish(B.frame(s, txt, zoom=1.0 + 0.1 * t / d, zc=(540, 900)), SPENT, col="#39ff88", up=True, vig=0.3)

C_DY = 140
def sh_dream(t, d):           # in bed: dreams of mom's house
    body = E.tiny_room(night=True, t=t)
    x = 330
    jak = W.jak_stand("smirk", x, 1790, 0.95, legs=SEATED_LEGS, arms=[((-80, -196), (-20, -150)), ((90, -200), (40, -150))],
                      top=DT.party_hat())
    cloud = f'<g transform="translate(0,{C_DY})">{R.cloud_svg((x, 1080))}</g>' + DT.dream_house_cloud(t, C_DY)
    txt = pop("mom's house by new year...", 700, 1350, 54, "#39ff88", -4)
    return finish(B.frame(body + jak + DT.studio_fg(t) + cloud, txt, tint="rgba(10,10,40,0.2)"), SPENT, col="#39ff88", up=True, vig=0.25)

def sh_check(t, d):           # 'one last check before bed...'
    body = E.tiny_room(night=True, t=t)
    x = 480
    jak = W.jak_stand("alert", x, 1800, 1.05, legs=SEATED_LEGS, arms=[((-80, -196), (10, -300)), ((90, -200), (40, -300))], top=DT.party_hat())
    ph = ('<g transform="translate(505,1430)" stroke="#111" stroke-width="6"><rect x="-44" y="-80" width="88" height="160" rx="14" fill="#111"/>'
          '<rect x="-34" y="-66" width="68" height="128" rx="6" fill="#bfe3ff"/></g>'
          '<ellipse cx="505" cy="1330" rx="260" ry="220" fill="#bfe3ff" opacity="0.18"/>')
    txt = pop("one last check", 540, 1000, 72, "#ffffff", -4) + (pop("before bed...", 540, 1100, 60, "#bfe3ff", 3) if t > d * 0.4 else "")
    return finish(B.frame(body + jak + ph + DT.studio_fg(t), txt, tint="rgba(5,5,30,0.45)", zoom=1.0 + 0.2 * t / d, zc=(500, 1350)),
                  SPENT, col="#39ff88", up=True, vig=0.4 + 0.3 * t / d)

def sh_flip(t, d):            # reconnecting... SILENCE... -98%
    fr = d * 0.45
    if t < fr:
        inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
                 '<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#39ff88">+100%</text>'
                 + C.candles([60, 70, 80, 90, 105, 120, 140, 160, 400], lambda i: "#39ff88")
                 + '<circle cx="540" cy="1450" r="46" fill="none" stroke="#9aa3c7" stroke-width="10" stroke-dasharray="80 220"/>'
                 '<text x="540" y="1540" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#9aa3c7">reconnecting...</text>')
        return finish(B.frame(phone(inner, outer="#141414"), "", tint="rgba(0,0,0,0.25)"), SPENT, col="#9aa3c7", vig=0.5)
    k = min(1, (t - fr) / 0.35)
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             f'<text x="540" y="600" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#ff3b5c">-{int(98 * k)}%</text>'
             + "".join(f'<rect x="{270 + i * 64}" y="{1300 - max(30, 380 - 40 * i - (220 * k if i == 8 else 0)):.0f}" width="40" '
                       f'height="{max(30, 380 - 40 * i - (220 * k if i == 8 else 0)):.0f}" fill="#ff3b5c" stroke="#111" stroke-width="4"/>' for i in range(9))
             + '<text x="540" y="1420" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">rug pulled at 11:58 PM</text>')
    txt = pop("-98%", 540, 1760, 150, "#ff3b5c", -8) if k >= 1 else ""
    return finish(B.frame(phone(inner, outer="#2a0c12"), txt, shake=10 * math.sin(t * 80)), FINAL if k >= 1 else SPENT, vig=0.5)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: TAKE PROFIT)
    turn = t > d * 0.45
    s = board9(t, profit_note=turn) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    hat = ('<g transform="translate(830,1820) rotate(70)" stroke="#111" stroke-width="5"><path d="M-40 0 L0 -110 L40 0 Z" fill="#ff4fa0"/>'
           '<path d="M-26 -36 L26 -36" stroke="#ffe14d" stroke-width="8"/></g>')
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(learn the charts first)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak + hat, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), FINAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: 3 AM. THE LIBRARY. he's going to learn the charts.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    a = (t * 3) % (2 * math.pi)
    s += ('<g transform="translate(540,720)" stroke="#111" stroke-width="12"><circle r="230" fill="#f4f1ea"/>'
          f'<path d="M0 0 L{160 * math.sin(a):.0f} {-160 * math.cos(a):.0f}" stroke-width="14"/><path d="M0 0 L110 0" stroke-width="18"/>'
          '<circle r="18" fill="#111"/></g>')
    s += DT.library_card(820, 960, 8).replace("translate(820,960)", "translate(820,960) scale(0.7)")
    s += '<text x="540" y="1180" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">3 AM. LIBRARY.</text>'
    if t > d * 0.35:
        s += '<text x="540" y="1280" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">he\'s going to learn</text>'
        s += '<text x="540" y="1360" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">EVERY chart.</text>'
    return finish(B.frame(s, ""), FINAL, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (7, sh_library), (5, sh_hover), (7, sh_count), (4, sh_shh), (2, sh_smile), (7, sh_party),
         (5, sh_latte), (5, sh_calc), (6, sh_dream), (4, sh_check), (4, sh_flip), (3, R.sh_cry), (7, sh_notdone), (6, sh_cliff)]
# (start_fraction, gain, lowpass): low open, library drives, ducks + muffles on BUY, builds with every number, full swell
# for the party, dreamy low-pass, ducks for 'one last check', SILENCE at reconnecting/-98%, tears, swell at I'M NOT DONE.
AUDIO = [[(0, 0.55, True)], [(0, 0.75, False)], [(0, 0.35, True)], [(0, 0.55, False), (0.5, 0.8, False), (0.8, 1.0, False)],
         [(0, 1.0, False)], [(0, 1.0, False)], [(0, 1.0, False)], [(0, 0.9, False)], [(0, 0.8, False)], [(0, 0.4, True)],
         [(0, 0.3, True)], [(0, 0.0, False)], [(0, 0.25, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_green"; os.makedirs(sd, exist_ok=True)
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.9,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.9)):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
