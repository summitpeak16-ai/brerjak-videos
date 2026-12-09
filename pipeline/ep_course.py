"""Brerjak ep08 'The Course Scam' (Act 1: struggles & dreams).
Callback: the guru ad, balance $1.31 -> the ad escalates (3 spots... 2... 1 SPOT LEFT) -> pawn shop: sells his TV, chair,
microwave, guitar one by one ($1.31 -> $83.31; mom's ring: NO.) -> checkout: '12 easy payments of $83', thumb trembling
over BUY (music ducks) -> PAYMENT SUCCESSFUL, 'welcome, future millionaire' (HOPE) -> smile punch-in -> night: course
downloading, dreams of a supercar -> 99%... freeze. SILENCE -> the PDF: 'STEP 1: buy low. STEP 2: sell high.' page 1 of
1, no refunds -> he finds 'GURU ACADEMY HQ': a strip mall; the car is RENTED, the mansion is CARDBOARD, the cash is PROP,
and the guru is filming a new ad -> tears -> 'I'M NOT DONE.' (the library is free) -> cliffhanger: $12 in tips ->
his FIRST REAL TRADE -> ep09 First Green Day."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_course")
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
BAL = 1.31
ITEMS = [("tv", "+$40", 40), ("chair", "+$12", 12), ("micro", "+$18", 18), ("guitar", "+$12", 12)]
PAWNED = BAL + sum(v for *_, v in ITEMS)           # $83.31
AFTER = round(PAWNED - 83.00, 2)                    # $0.31 after the first 'easy payment'

def board7(t, learn_note=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 7<")
    s += note(240, 1170, -8, "#ff8fb1", "RENT:", "OVERDUE")
    s += note(850, 1150, 7, "#ffe14d", "GET RICH:", "HOW???", fs=26)
    if learn_note:
        s += note(470, 870, -10, "#39ff88", "LEARN IT", "MYSELF", "#111", 26)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    return s

# ---------------- shots ----------------
def sh_open(t, d):            # callback: the guru ad glows on his phone. balance $1.31
    s = board7(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    k = min(1, t / 0.4)
    glow = f'<ellipse cx="760" cy="1450" rx="260" ry="200" fill="#8fb3ff" opacity="{0.25 * k:.2f}"/>'
    s += glow + DT.phone_notif(760, 1500, 0.45 * k + 0.01, "AD - Guru Trades", "turn $997 into", "$1,000,000")
    txt = pop("balance: $1.31", 540, 1000, 70, "#ff3b5c", -4)
    if t > d * 0.55:
        txt += pop("...$997 COURSE?", 540, 1120, 80, "#ffe14d", 4)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(560, 1150)), BAL, vig=0.45)

def sh_ad(t, d):              # the ad escalates: captions build, 3 spots... 2... 1
    n = min(3, int(t / (d / 3)) + 1)
    s = C.phone_frame(DT.guru_ad(t, spots=4 - n, cap=n), outer="#2a1f3a")
    jit = (2 + 3 * n) * math.sin(t * 60)
    txt = pop("1 SPOT LEFT?!", 540, 1760, 84, "#ff3b5c", -4) if n == 3 else ""
    return finish(B.frame(s, txt, zoom=1.0 + 0.05 * n, zc=(540, 1300), shake=jit if n == 3 else 0), BAL, vig=0.15 + 0.1 * n)

def sh_pawn(t, d):            # pawn shop: sells his stuff one by one. mom's ring? NO.
    build = d * 0.7
    n = min(len(ITEMS), int(t / (build / len(ITEMS))) + 1)
    ring = t >= build
    bal = BAL + sum(v for *_, v in ITEMS[:n])
    body = DT.pawn_shop(t)
    pb = DT.pawnbroker(860, 1640, 0.95, t, "smug")
    face = ("smirk", "deadpan", "deadpan", "panic")[n - 1] if not ring else "alert"
    jak = W.jak_stand(face, 300, 1840, 1.0, arms=[((-80, -196), (-60, -110)), ((90, -200), (150, -250))])
    items = ""
    for k in range(n):
        kind, price, _ = ITEMS[k]
        items += DT.pawn_item(kind, 600 + k * 120 if k < 3 else 960, 1600, price, t)
    txt = pop(f"sold: {('TV', 'CHAIR', 'MICROWAVE', 'GUITAR')[n - 1]}", 300, 1240, 58, "#ffe14d", -4) if not ring else ""
    if ring:
        items = DT.pawn_item("ring", 720, 1600, "MOM'S", t)
        txt = pop("mom's ring...?", 320, 1220, 60, "#ff8fb1", -4) + pop("NO.", 300, 1330, 110, "#ff3b5c", 6)
    sw = CH.sweat(4, t, hx=300, hy=1400) if n >= 3 else ""
    return finish(B.frame(body + pb + jak + sw + DT.pawn_fg(t) + items, txt, zoom=1.03 + 0.02 * n, zc=(560, 1500)), bal, col="#ffe14d", vig=0.15)

def sh_checkout(t, d):        # 12 easy payments of $83 ... thumb trembling over BUY
    jit = 4 * math.sin(t * 60)
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff">CHECKOUT</text>'
             '<text x="540" y="600" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#ffe14d">GURU ACADEMY</text>'
             '<text x="540" y="700" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#ffffff">$997</text>'
             '<text x="540" y="800" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="36" fill="#9aa3c7">or 12 EASY payments of</text>'
             '<text x="540" y="880" text-anchor="middle" font-family="Arial Black" font-size="70" fill="#39ff88">$83.08</text>'
             '<text x="540" y="950" text-anchor="middle" font-family="Arial" font-size="22" fill="#6a7098">*interest: yes</text>'
             '<text x="540" y="1060" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#ffffff">PAY TODAY: $83.00</text>'
             '<text x="540" y="1110" text-anchor="middle" font-family="Arial Black" font-size="28" fill="#ff3b5c">(you have $83.31)</text>'
             '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#39ff88"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="74" fill="#111">BUY NOW</text>')
    paw = (f'<g transform="translate({600 + jit:.0f},{1600 - 60 * min(1, t / d):.0f})" stroke="#111" stroke-width="8">'
           '<path d="M-80 400 L-60 40 C-60 -10 60 -10 60 40 L80 400 Z" fill="#7b8cff"/><ellipse cx="0" cy="20" rx="70" ry="60" fill="#f4efe6"/>'
           '<ellipse cx="-10" cy="-40" rx="22" ry="40" fill="#f4efe6"/></g>')
    sw = CH.sweat(5, t, hx=860, hy=760)
    return finish(B.frame(C.phone_frame(inner) + paw + sw, pop("all in...?", 540, 1720, 70, "#ffffff", -4), shake=2 * math.sin(t * 50),
                          zoom=1.0 + 0.06 * t / d, zc=(540, 1300)), PAWNED, col="#ffe14d", vig=0.35 + 0.2 * t / d)

def sh_success(t, d):         # PAYMENT SUCCESSFUL - welcome, future millionaire (HOPE)
    k = min(1, t / (d * 0.4))
    inner = ('<circle cx="540" cy="700" r="140" fill="#39ff88" stroke="#111" stroke-width="10"/>'
             '<path d="M470 700 L525 760 L625 640" fill="none" stroke="#111" stroke-width="24" stroke-linecap="round"/>'
             '<text x="540" y="940" text-anchor="middle" font-family="Arial Black" font-size="48" fill="#ffffff">PAYMENT</text>'
             '<text x="540" y="1000" text-anchor="middle" font-family="Arial Black" font-size="48" fill="#ffffff">SUCCESSFUL</text>'
             '<text x="540" y="1100" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="34" fill="#ffe14d">welcome, future millionaire</text>')
    s = C.phone_frame(inner, outer="#0d2a17")
    for j in range(12):
        ph = (t * 0.9 + j / 12) % 1
        s += f'<rect x="{120 + (j * 83) % 860}" y="{500 + 1300 * ph:.0f}" width="22" height="34" fill="{("#ffe14d", "#ff4fa0", "#39ff88", "#21f3ff")[j % 4]}" stroke="#111" stroke-width="3" transform="rotate({60 * math.sin(t * 5 + j):.0f} {131 + (j * 83) % 860} {517 + 1300 * ph:.0f})"/>'
    txt = pop("WE'RE GONNA MAKE IT", 540, 1730, 74, "#39ff88", -5) if t > d * 0.35 else ""
    return finish(B.frame(s, txt, zoom=1.0 + 0.05 * k, zc=(540, 1000)), AFTER, col="#39ff88", up=True, vig=0.2)

def sh_smile(t, d):           # punch-in: hope (gold rays)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a2208"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1050 L{540 + 1400 * math.cos(a):.0f} {1050 + 1400 * math.sin(a):.0f}" stroke="#f2c230" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1130, 3.2, sface("win"))
    return B.frame(s, pop("FUTURE MILLIONAIRE", 540, 640, 80, "#f2c230", -6))

C_DY = 140
def sh_dream(t, d):           # night: course downloading... dreams of a supercar
    body = E.tiny_room(night=True, t=t)
    x = 330
    jak = W.jak_stand("smirk", x, 1790, 0.95, legs=[((-60, -50), (-80, 10)), ((60, -50), (80, 10))],
                      arms=[((-80, -196), (-20, -150)), ((90, -200), (40, -150))])
    lap = ('<g transform="translate(340,1690)" stroke="#111" stroke-width="6"><path d="M-110 0 L110 0 L90 -130 L-90 -130 Z" fill="#3a3f48"/>'
           '<path d="M-80 -10 L80 -10 L64 -116 L-64 -116 Z" fill="#8fb3ff"/><rect x="-130" y="0" width="260" height="22" rx="6" fill="#5a606a"/></g>'
           '<ellipse cx="340" cy="1600" rx="200" ry="120" fill="#8fb3ff" opacity="0.15"/>')
    cloud = f'<g transform="translate(0,{C_DY})">{R.cloud_svg((x, 1060))}</g>'
    a = 0.5 + 0.5 * math.sin(t * 8)
    dream = (f'<g transform="translate(560,{900 + C_DY - 140})"><g transform="scale(0.55)">' + R.supercar(0, 0) + '</g></g>'
             + DT.DT_head(600, 780, 0.4, t)
             + "".join(f'<path d="M{xx} {yy} l10 -26 l10 26 l26 10 l-26 10 l-10 26 l-10 -26 l-26 -10 Z" fill="#ffe14d" stroke="#111" stroke-width="3" opacity="{a:.2f}"/>'
                       for xx, yy in [(330, 720), (780, 700), (420, 1000), (720, 1010)]))
    txt = pop("supercar by friday...", 700, 1330, 56, "#39ff88", -4)
    return finish(B.frame(body + jak + lap + DT.studio_fg(t) + cloud + dream, txt, tint="rgba(10,10,40,0.2)"), AFTER, vig=0.25)

def sh_download(t, d):        # 12%... 87%... 99%... freeze. silence.
    fr = d * 0.55
    p = min(0.99, 0.12 + 0.87 * t / fr)
    frozen = t >= fr
    s = DT.laptop_close(t, DT.download_screen(p, frozen, t))
    txt = pop("99%...", 540, 1800, 90, "#ffffff", -3) if frozen else ""
    return finish(B.frame(s, txt, zoom=1.0 + 0.18 * t / d, zc=(540, 960), tint=("rgba(0,0,0,0.25)" if frozen else None)), AFTER, vig=0.3 + 0.3 * t / d)

def sh_pdf(t, d):             # the PDF: buy low. sell high. page 1 of 1. no refunds.
    n = min(5, int(t / (d * 0.75 / 5)) + 1)
    s = DT.laptop_close(t, "").replace('fill="#1d2440"', 'fill="#0b0f22"') + '<rect x="-100" y="-100" width="1300" height="2200" fill="#000" opacity="0.35"/>' + DT.pdf_page(n, t)
    s += DT.bill_paper(110, 1700, -14, "$997 RECEIPT") + DT.bill_paper(980, 1680, 12, "NO REFUNDS") + DT.bill_paper(960, 900, 8, "RENT") + DT.sticky(60, 1100, -8) + DT.sticky(1000, 1200, 10, "#ff8fb1")
    txt = pop("...that's it?", 540, 1720, 96, "#ff3b5c", -4) if n >= 5 else ""
    return finish(B.frame(s, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1100), tint=("rgba(40,0,0,0.18)" if n >= 5 else None)), AFTER, vig=0.45)

def sh_hq(t, d):              # GURU ACADEMY HQ: a strip mall. rented car, cardboard mansion, prop cash. filming a new ad.
    n = min(4, int(t / (d * 0.8 / 4)) + 1)
    s = DT.strip_mall(t) + DT.mansion_cutout(820, 1250, 0.8, t)
    s += '<g transform="translate(760,1560)"><g transform="scale(0.72)">' + R.supercar(0, 0) + '</g></g>' + DT.rental_tag(560, 1520)
    s += DT.ring_light(450, 1600, t) + DT.guru(880, 1790, 0.85, t, "laugh") + DT.camera_guy(620, 1880, 0.75, t)
    jak = W.jak_stand("deadpan" if n < 4 else "panic", 160, 1880, 0.95, arms=[((-80, -196), (-60, -110)), ((90, -200), (130, -240))])
    paper = '<g transform="translate(290,1620) rotate(10)" stroke="#111" stroke-width="4"><rect x="-40" y="-52" width="80" height="104" fill="#f4f1ea"/><path d="M-26 -30 L26 -30 M-26 -10 L26 -10 M-26 10 L10 10" stroke-width="3"/></g>'
    txt = ""
    if n >= 2:
        txt += pop("car: RENTED", 820, 1380, 52, "#ffe14d", 5)
    if n >= 3:
        txt += pop("mansion: CARDBOARD", 760, 880, 52, "#ff8fb1", -4)
    if n >= 4:
        txt += pop("\"turn $997 into...\"", 700, 1080, 50, "#39ff88", 3) + pop("that was MY $997.", 420, 1250, 60, "#ff3b5c", -5)
    return finish(B.frame(s + jak + paper + DT.lot_fg(t), txt, zoom=1.03 + 0.03 * n, zc=(560, 1450)), AFTER, vig=0.2 + 0.05 * n)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: LEARN IT MYSELF)
    turn = t > d * 0.45
    s = board7(t, learn_note=turn) + candle_light(t)
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    crumple = '<g transform="translate(820,1800)" stroke="#111" stroke-width="5"><path d="M-50 0 L-40 -50 L-10 -60 L20 -48 L50 -56 L46 -10 L30 6 Z" fill="#f4f1ea"/><path d="M-30 -30 L10 -20 L30 -40" fill="none" stroke-width="3"/></g>'
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(the library is free)", 540, 1210, 50, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak + crumple, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), AFTER, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: $12 in tips ... his FIRST REAL TRADE
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    s += DT.library_card(540, 640, -6)
    if t > d * 0.25:
        k2 = min(1, (t - d * 0.25) / 0.35)
        s += DT.phone_notif(540, 960, 0.55 + 0.35 * k2, "Bean There - tips", "this week: +$12.00", "(you're welcome)")
    s += '<text x="540" y="1160" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">$12. FIRST REAL</text>'
    s += '<text x="540" y="1260" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#f2c230" stroke="#111" stroke-width="10" paint-order="stroke">TRADE.</text>'
    if t > d * 0.5:
        s += '<text x="540" y="1360" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">green... or rekt?</text>'
    return finish(B.frame(s, ""), AFTER, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (7, sh_ad), (8, sh_pawn), (5, sh_checkout), (4, sh_success), (2, sh_smile), (7, sh_dream),
         (4, sh_download), (6, sh_pdf), (8, sh_hq), (3, R.sh_cry), (7, sh_notdone), (7, sh_cliff)]
# (start_fraction, gain, lowpass): low open, ad builds, pawn shop drives, ducks + muffles on BUY, swell on SUCCESS,
# dreamy low-pass, SILENCE at the 99% freeze through the first PDF lines, muffled HQ + tears, swell at I'M NOT DONE.
AUDIO = [[(0, 0.55, True)], [(0, 0.7, False), (0.66, 0.95, False)], [(0, 0.9, False), (0.7, 0.45, True)], [(0, 0.35, True)],
         [(0, 1.0, False)], [(0, 1.0, False)], [(0, 0.35, True)], [(0, 0.5, True), (0.55, 0.0, False)],
         [(0, 0.0, False), (0.6, 0.3, True)], [(0, 0.45, True)], [(0, 0.25, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT
L.AUDIO, L.OUT = AUDIO, OUT

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        L.OUT = OUT; L.assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        L.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        sd = "/home/claude/short/p3/stills_course"; os.makedirs(sd, exist_ok=True)
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.9,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.9)):
                r = fn(u, dd)
                open(f"{sd}/st_{i:02d}_{u:.2f}.svg", "w").write(r[1] if isinstance(r, tuple) else r)
    else:
        print("beats", sum(b for b, _ in SHOTS)); C.render_all()
