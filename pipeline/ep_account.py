"""Brerjak ep13 'The $1,000 Account' (Act 2: grinding & learning - tiny wins, painful losses).
Callback: 30 days later, the jar: $1,000 + 'wanna 10x that?' -> DAY 42 under the goal board: FIRST REAL ACCOUNT ->
the bank: the teller counts 4,217 coins one... by... one ('it's mostly pennies'), coin fee 8%?! -> DEPOSIT SUCCESSFUL $1,000.00 ->
the DMs pile up one by one ('elon's cousin', 'send 1k get 10k') -> SEND $1,000 GET $10,000, offer ends in 0:09, thumb trembling ->
punch-in: 'wait.' (the 'bank' is @crypto_kingg_88's cashapp) -> BLOCKED + REPORTED: NOT TODAY. -> first disciplined trade:
risk 1%, stop loss set, +$12... +$31... +$58 (HOPE) -> punch-in I'M A REAL TRADER -> one wick: STOP LOSS HIT by $0.01 ... SILENCE
-> it pumps +300% without him -> tears -> 'I'M NOT DONE.' -> cliffhanger: -$10... he wants it BACK. ALL of it. REVENGE TRADE (ep14)."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_account")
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
import ep_discipline as Q

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
os.makedirs(OUT, exist_ok=True)
finish, goal_board, candle_light, note = C.finish, C.goal_board, C.candle_light, L.note
R.BANNER = "day in the life of a grinding trader:"
import ep_charts as K
phone, paw, jak_xy = Q.phone, K.paw, Q.jak_xy

BAL0, PEAK, FINAL = 1000.00, 1058.00, 990.00

def board13(t, acct="$1,000", extra=None):
    s = goal_board(t).replace(">DAY 1<", ">DAY 42<")
    s += note(240, 1170, -8, "#ffe14d", "STEP 3:", "DISCIPLINE ✓", "#2f8a5a", 26)
    s += note(850, 1150, 7, "#ff8fb1", "ACCOUNT:", acct)
    if extra:
        s += note(470, 870, -10, "#39ff88", extra[0], extra[1], "#111", 24)
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += DT.trash_bag(110, 1760, 1.0) + DT.bill_paper(250, 1840, -10, "OVERDUE") + DT.bill_paper(820, 1860, 12, "LATE FEE")
    s += DT.dumbbell(990, 1800, 0.9, 10) + DT.celery(160, 1640, 1.0, -10) + DT.energy_can(930, 1620, 10, 0.8, crushed=True)
    return s

def chart(vals, red_from=None, wick=None, stop=None, label="$CARROT  15M"):
    s = f'<text x="540" y="660" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#ffffff">{label}</text>'
    for i, h in enumerate(vals):
        x = 180 + i * 52
        col = "#ff3b5c" if (red_from is not None and i >= red_from) else ("#39ff88" if i == 0 or h >= vals[i - 1] else "#ff3b5c")
        s += f'<path d="M{x + 17} {1130 - h * 1.4 - 30:.0f} L{x + 17} {1130 - h * 1.4 + 60:.0f}" stroke="#9aa3c7" stroke-width="4"/>'
        s += f'<rect x="{x}" y="{1130 - h * 1.4:.0f}" width="34" height="40" fill="{col}" stroke="#111" stroke-width="3"/>'
    if stop is not None:
        y = 1130 - stop * 1.4 + 40
        s += (f'<path d="M160 {y:.0f} L920 {y:.0f}" stroke="#ff3b5c" stroke-width="5" stroke-dasharray="16 10"/>'
              f'<text x="910" y="{y - 12:.0f}" text-anchor="end" font-family="Arial Black" font-size="24" fill="#ff3b5c">STOP LOSS</text>')
    if wick is not None:
        i, depth = wick
        x = 180 + i * 52 + 17
        s += f'<path d="M{x} {1130 - vals[i] * 1.4:.0f} L{x} {1130 - vals[i] * 1.4 + depth:.0f}" stroke="#ff3b5c" stroke-width="10"/>'
    return s

# ---------------- shots ----------------
def sh_open(t, d):            # callback: 30 days later. DAY 42. $1,000. FIRST REAL ACCOUNT.
    s = board13(t) + candle_light(t)
    s += DT.jar(820, 1720, 0.95, "TRADING FUND", "$1,000.00", sc=0.7)
    arms = [((-80, -196), (-150, -300)), ((80, -196), (90, -110))]
    jak = W.jak_stand("smirk", 420, 1880, 1.0, arms=arms, ears_up=True)
    txt = pop("DAY 42. $1,000.", 540, 1000, 88, "#39ff88", -4)
    if t > d * 0.5:
        txt = pop("FIRST REAL", 540, 960, 92, "#ffffff", -4) + pop("ACCOUNT.", 540, 1080, 110, "#ffe14d", 3)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.1 * t / d, zc=(540, 1150)), BAL0, col="#39ff88", up=True, vig=0.45)

COUNT = ["1", "2", "3", "...", "1,402", "4,217"]
def sh_bank(t, d):            # the bank: teller counts 4,217 coins one... by... one. 'it's mostly pennies.'
    n = min(len(COUNT), int(t / (d * 0.8 / len(COUNT))) + 1)
    s = DT.bank(t)
    s += DT.role_npc("job", 120, 1420, 0.7, mood="meh") + DT.role_npc("job", 230, 1440, 0.7, mood="smug")
    tel = DT.teller(560, 1010, 0.85, mood="meh" if n < len(COUNT) else "smug", t=t)
    pile = DT.coin_pile(560, 1000, 10 + 3 * n, 1.2)
    arms = [((-80, -196), (-40, -120)), ((80, -196), (40, -120))]
    jak = W.jak_stand("deadpan" if n < len(COUNT) else "panic", 820, 1760, 0.95, arms=arms) + CH.sweat(min(4, n), t, hx=820, hy=1330)
    jarr = DT.jar(820, 1560, 0.15, "TRADING FUND", "", sc=0.45)
    txt = pop(COUNT[n - 1], 380, 1180, 70 + 8 * n, "#ffe14d", -6)
    if n == len(COUNT):
        txt += pop('"it\'s mostly pennies."', 540, 1340, 54, "#ffffff", 3)
    return finish(B.frame(s + tel + pile + jak + DT.bank_fg(t), txt, zoom=1.02 + 0.05 * t / d, zc=(540, 1300)), BAL0, col="#39ff88", vig=0.3)

def sh_funded(t, d):          # DEPOSIT SUCCESSFUL $1,000.00
    inner = ('<rect x="228" y="380" width="624" height="140" fill="#1d6b45"/>'
             '<text x="540" y="470" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#ffffff">HOPPR BROKER</text>'
             '<circle cx="540" cy="720" r="100" fill="#39ff88" stroke="#111" stroke-width="8"/>'
             '<path d="M490 720 L530 760 L600 680" fill="none" stroke="#111" stroke-width="18"/>'
             '<text x="540" y="900" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#ffffff">DEPOSIT SUCCESSFUL</text>'
             '<text x="540" y="1020" text-anchor="middle" font-family="Arial Black" font-size="92" fill="#39ff88">$1,000.00</text>'
             '<text x="540" y="1090" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="28" fill="#9aa3c7">(after a $0 coin fee. Deb liked him.)</text>')
    txt = pop("ACCOUNT: FUNDED.", 540, 1760, 80, "#39ff88", -4) if t > d * 0.35 else ""
    return finish(B.frame(phone(inner), txt, zoom=1.0 + 0.05 * t / d, zc=(540, 1000)), BAL0, col="#39ff88", up=True, vig=0.3)

DMS = [("@crypto_kingg_88", "hey bro wanna 10x that?"), ("@crypto_kingg_88", "send 1k get 10k back"),
       ("@crypto_kingg_88", "im elon's cousin btw"), ("@crypto_kingg_88", "trust me bro 🙏"), ("@crypto_kingg_88", "BRO??? hello???")]
def sh_dms(t, d):             # his room: the DMs pile up one by one around him
    n = min(len(DMS), int(t / (d * 0.82 / len(DMS))) + 1)
    s = E.tiny_room(night=True, t=t)
    arms = [((-80, -196), (-40, -260)), ((80, -196), (40, -260))]
    jak = W.jak_stand("adjust", 300, 1830, 0.95, arms=arms)
    bub = ""
    pos = [(560, 880, -3), (580, 1010, 2), (540, 1140, -2), (590, 1270, 3), (560, 760, -4)]
    for k in range(n):
        x, y, r = pos[k]
        bub += DT.dm_bubble(x, y, DMS[k][0], DMS[k][1], r, 0.95 + 0.05 * k)
    cnt = f'<g stroke="#111" stroke-width="5"><circle cx="880" cy="1560" r="48" fill="#ff3b5c"/></g><text x="880" y="1578" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#fff">{n * 9}</text>'
    return finish(B.frame(s + jak + bub + cnt + DT.studio_fg(t), "", zoom=1.02 + 0.06 * t / d, zc=(540, 1300)), BAL0, col="#39ff88", vig=0.35 + 0.1 * t / d)

def sh_tempt(t, d):           # SEND $1,000 -> GET $10,000. offer ends in 0:09. thumb trembling over SEND.
    left = max(1, 10 - int(t / d * 8))
    inner = ('<text x="540" y="470" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#ff8fb1">@crypto_kingg_88</text>'
             '<text x="540" y="600" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff">SEND $1,000</text>'
             '<text x="540" y="690" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff">GET $10,000</text>'
             '<text x="540" y="760" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#9aa3c7">(100% legit. guaranteed. no risk.)</text>'
             f'<text x="540" y="930" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#ff3b5c">OFFER ENDS IN 0:0{left % 10}</text>'
             + R.supercar(540, 1110).replace("translate", "translate") +
             '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#ffe14d"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="78" fill="#111">SEND</text>')
    sw = CH.sweat(5, t, hx=860, hy=760)
    return finish(B.frame(phone(inner) + paw(t, d) + sw, pop("10x...?", 540, 1730, 84, "#ffe14d", -4), shake=2 * math.sin(t * 50),
                          zoom=1.0 + 0.07 * t / d, zc=(540, 1300)), BAL0, col="#ffe14d", vig=0.35 + 0.3 * t / d)

def sh_wait(t, d):            # punch-in: wait. (eyes narrow)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1a1d2e"/>'
    s += DT.jak_head(540, 1330, 3.0, sface("deadpan"))
    s += '<path d="M300 1190 L480 1230 M780 1190 L600 1230" stroke="#111" stroke-width="22"/>'
    return finish(B.frame(s, pop("wait.", 540, 680, 120, "#ffffff", -4), zoom=1.0 + 0.08 * t / d, zc=(540, 1150)), BAL0, col="#ffe14d", vig=0.45)

def sh_block(t, d):           # BLOCKED + REPORTED. NOT TODAY, KING.
    inner = ('<text x="540" y="470" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#ff8fb1">@crypto_kingg_88</text>'
             '<text x="540" y="560" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#9aa3c7">bio: "elon\'s cousin. 2 followers."</text>'
             '<g stroke="#111" stroke-width="8"><rect x="270" y="700" width="540" height="300" rx="30" fill="#2a0c12"/></g>'
             '<text x="540" y="830" text-anchor="middle" font-family="Arial Black" font-size="74" fill="#ff3b5c">BLOCKED</text>'
             '<text x="540" y="930" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#ffffff">+ REPORTED</text>')
    if t > d * 0.3:
        inner += ('<g transform="translate(540,1220) rotate(-10)" stroke="#c0392b" stroke-width="10"><rect x="-230" y="-80" width="460" height="160" rx="16" fill="none"/></g>'
                  '<text x="540" y="1250" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#c0392b" transform="rotate(-10 540 1220)">SCAM DENIED</text>')
    txt = pop("NOT TODAY, KING.", 540, 1760, 84, "#39ff88", -4) if t > d * 0.45 else ""
    return finish(B.frame(phone(inner), txt, shake=(6 * math.sin(t * 60) if t < d * 0.3 else 0)), BAL0, col="#39ff88", up=True, vig=0.25)

UPS = [(0, ""), (12, "+$12"), (31, "+$31"), (58, "+$58")]
BASE = [120, 110, 118, 112, 125, 130, 128, 140, 150, 160, 170, 182, 190]
def sh_trade(t, d):           # first disciplined trade: risk 1%, stop loss set. +$12... +$31... +$58 (HOPE)
    n = min(len(UPS), int(t / (d * 0.8 / len(UPS))) + 1)
    gain, lab = UPS[n - 1]
    vals = BASE[:9 + n]
    s = DT.laptop_close(t, chart(vals, stop=100) + '<text x="180" y="720" font-family="Arial Black" font-size="28" fill="#ffe14d">RISK: 1%  ✓</text>')
    s += DT.celery(150, 1520, 1.0, -12) + DT.dumbbell(860, 1700, 1.0, 8) + DT.jar(540, 1820, 0.05, "TRADING FUND", "(empty, proudly)", sc=0.6)
    txt = pop("STOP LOSS: SET.", 540, 1520, 66, "#ffffff", -4) if n == 1 else pop(lab, 540, 1520, 110, "#39ff88", -5)
    if n == len(UPS):
        txt += pop("WE'RE SO BACK.", 540, 1650, 70, "#ffe14d", 3)
    return finish(B.frame(s, txt, zoom=1.0 + 0.1 * t / d, zc=(540, 950)), BAL0 + gain, col="#39ff88", up=n > 1, vig=0.3)

def sh_smile(t, d):           # punch-in: I'M A REAL TRADER.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#10301c"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1150 L{540 + 1400 * math.cos(a):.0f} {1150 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1230, 3.2, sface("win"))
    return finish(B.frame(s, pop("I'M A REAL TRADER.", 540, 640, 82, "#39ff88", -6)), PEAK, col="#39ff88", up=True, vig=0.2)

def sh_wick(t, d):            # freeze... ONE wick down. STOP LOSS HIT. by $0.01. silence.
    fr = d * 0.4
    vals = BASE[:13]
    if t < fr:
        s = DT.laptop_close(t, chart(vals, stop=100) + '<text x="540" y="760" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#9aa3c7">...</text>')
        return finish(B.frame(s, "", tint="rgba(0,0,0,0.25)", zoom=1.06, zc=(540, 950)), PEAK, col="#9aa3c7", vig=0.55)
    k = min(1, (t - fr) / (d * 0.2))
    s = DT.laptop_close(t, chart(vals, wick=(12, 140 + 300 * k), stop=100)
                        + '<g stroke="#111" stroke-width="6"><rect x="250" y="700" width="580" height="150" rx="20" fill="#2a0c12"/></g>'
                        '<text x="540" y="770" text-anchor="middle" font-family="Arial Black" font-size="52" fill="#ff3b5c">STOP LOSS HIT</text>'
                        '<text x="540" y="826" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#ffffff">by $0.01</text>')
    txt = pop("-$68.", 540, 1560, 110, "#ff3b5c", -5) if t > fr + 0.35 else ""
    return finish(B.frame(s, txt, zoom=1.06 + 0.05 * (t - fr) / d, zc=(540, 950)), FINAL if t > fr + 0.35 else PEAK, col="#ff3b5c", vig=0.55)

PUMP = ["+40%", "+120%", "+300%"]
def sh_pump(t, d):            # ...and then it pumps +300%. without him.
    n = min(len(PUMP), int(t / (d * 0.7 / len(PUMP))) + 1)
    vals = BASE[:12] + [60] + [260, 420, 600][:n]
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0b1a12"/>'
    s += '<g stroke="#111" stroke-width="10"><rect x="110" y="560" width="860" height="900" rx="30" fill="#0b1020"/></g>'
    for i, h in enumerate(vals):
        x = 150 + i * 50
        hh = min(h, 700) * 0.95
        s += f'<rect x="{x}" y="{1380 - hh:.0f}" width="38" height="{max(30, min(hh, 120)):.0f}" fill="{"#39ff88" if i != 12 else "#ff3b5c"}" stroke="#111" stroke-width="4"/>'
    s += f'<text x="540" y="680" text-anchor="middle" font-family="Arial Black" font-size="{90 + 10 * n}" fill="#39ff88">{PUMP[n - 1]}</text>'
    s += f'<g opacity="0.55">{DT.jak_head(860, 1300, 0.9, sface("deadpan"))}</g>'
    txt = pop("without him. AGAIN.", 540, 1640, 78, "#ffffff", -4) if n == len(PUMP) else ""
    return finish(B.frame(s, txt, tint="rgba(0,0,0,0.2)", zoom=1.0 + 0.05 * n, zc=(540, 1000)), FINAL, col="#9aa3c7", vig=0.45)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: 1 SCAMMER BLOCKED)
    turn = t > d * 0.45
    s = board13(t, "$990", extra=("SCAMMERS", "BLOCKED: 1") if turn else None) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1840, 1.0, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(still $990. still in.)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), FINAL, col="#ff3b5c", vig=0.55)

def sh_cliff(t, d):           # cliffhanger: eye twitch. he wants it BACK. tomorrow: REVENGE TRADE.
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#200c10"/>'
    for k in range(18):
        a = k * math.pi / 9
        s += f'<path d="M540 900 L{540 + 1400 * math.cos(a):.0f} {900 + 1400 * math.sin(a):.0f}" stroke="#ff3b5c" stroke-width="40" opacity="0.08"/>'
    tw = 8 * math.sin(t * 80) if int(t * 4) % 2 else 0
    s += f'<g transform="translate({tw:.1f},0)">' + DT.jak_head(540, 980, 2.0, sface("panic")) + '</g>'
    s += '<path d="M380 820 L500 860 M700 820 L580 860" stroke="#111" stroke-width="16"/>'
    s += '<text x="540" y="1340" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">-$68 by one cent...</text>'
    if t > d * 0.3:
        s += '<text x="540" y="1430" text-anchor="middle" font-family="Arial Black" font-size="60" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">he wants it BACK.</text>'
    if t > d * 0.55:
        s += '<text x="540" y="1520" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#21f3ff" stroke="#111" stroke-width="8" paint-order="stroke">tomorrow:</text>'
        s += '<text x="540" y="1620" text-anchor="middle" font-family="Arial Black" font-size="92" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">REVENGE TRADE.</text>'
    return finish(B.frame(s, ""), FINAL, col="#ff3b5c", ban=False, vig=0.5)

SHOTS = [(6, sh_open), (8, sh_bank), (4, sh_funded), (7, sh_dms), (5, sh_tempt), (2, sh_wait), (4, sh_block), (7, sh_trade),
         (2, sh_smile), (6, sh_wick), (5, sh_pump), (3, R.sh_cry), (7, sh_notdone), (8, sh_cliff)]
# low open -> swell on FIRST REAL ACCOUNT, steady through the bank count, full at FUNDED, ducks + muffles as the DMs pile up and
# the countdown runs, near-silent 'wait.', full on BLOCKED, builds through the trade, swell on I'M A REAL TRADER,
# SILENCE on the frozen candle and the wick, muffled pump + tears, swell at I'M NOT DONE, full cliffhanger.
AUDIO = [[(0, 0.5, True), (0.5, 0.95, False)], [(0, 0.8, False)], [(0, 1.0, False)], [(0, 0.6, True)], [(0, 0.35, True)],
         [(0, 0.15, True)], [(0, 1.0, False)], [(0, 0.75, False), (0.5, 0.95, False)], [(0, 1.0, False)],
         [(0, 0.0, False), (0.6, 0.2, True)], [(0, 0.25, True)], [(0, 0.25, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_account"; os.makedirs(sd, exist_ok=True)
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
