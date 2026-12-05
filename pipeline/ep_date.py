"""Brerjak ep04 'Date Night' (Act 1: struggles & dreams; based on ep03 'The Car Died' / ep02 v2 'Rent Day').
Callback: 2 DAYS LEFT ...and she wants dinner -> drip check (cologne = air freshener) -> 'somewhere fancy' (prices pop one
by one, louder) -> menu close-up (AIR $6) -> orders ONE fry to share, she laughs (HOPE) -> smile punch-in -> the bill counts
up (music ducks) -> card terminal: PROCESSING... DECLINED (SILENCE) -> the Chad pays cash, she leaves with him -> washing
dishes to pay it off -> walks home in the dark, dreams of the two girls -> tears -> 'I'M NOT DONE.' -> cliffhanger:
1 DAY LEFT ...and mom wants a family dinner."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_date")
os.environ["EP_OUT"] = OUT
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import ep_rent as R
import detail as DT
import ep_car as C          # goal_board / finish / goal_bar / vignette / candle_light / audio() from ep02 v2 + ep03

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
os.makedirs(OUT, exist_ok=True)
finish, goal_board, candle_light = C.finish, C.goal_board, C.candle_light
def TABLE(*a, **k):
    return '<g transform="translate(0,150)">' + DT.dinner_table(*a, **k) + '</g>'
def jak_at(face, arms=None, top="", x=300):
    return W.jak_stand(face, x, 1930, 1.3, arms=arms, top=top)
def girl_at(mood, arms, x=790, flip=True):
    return W.blonde(mood, arms, x, 1930, 1.45, flip=flip)
BAL = 0.31

def board3(t, crossed=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 3<")
    s += ('<g transform="translate(240,1170) rotate(-8)" stroke="#111" stroke-width="4"><rect x="-90" y="-60" width="180" height="120" fill="#ff8fb1"/>'
          '<text x="0" y="-12" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#111" stroke="none">RENT:</text>'
          '<text x="0" y="30" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#c0392b" stroke="none">$1,200</text>'
          '<circle cx="0" cy="-52" r="8" fill="#e0304a"/></g>')
    s += ('<g transform="translate(850,1150) rotate(7)" stroke="#111" stroke-width="4"><rect x="-100" y="-66" width="200" height="132" fill="#ffe14d"/>'
          '<text x="0" y="-16" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="28" fill="#111" stroke="none">DATE</text>'
          '<text x="0" y="24" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="28" fill="#c0392b" stroke="none">TONIGHT &lt;3</text>'
          '<circle cx="0" cy="-58" r="8" fill="#e0304a"/></g>')
    if crossed:
        s += '<path d="M760 1090 L940 1210 M940 1090 L760 1210" stroke="#c0392b" stroke-width="12"/>'
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += ('<g transform="translate(300,1320) rotate(3)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#2f6bff"/>'
          '<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#fff" stroke="none">BUS PASS</text></g>')
    return s

# ---------------- shots ----------------
def sh_open(t, d):            # callback: 2 DAYS LEFT ...and a date tonight
    s = board3(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    txt = pop("2 DAYS LEFT.", 540, 1400, 104, "#ff3b5c", -4)
    if t > d * 0.5:
        txt += pop("+ A DATE.", 540, 1530, 80, "#ff8fb1", 4)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1000)), BAL, vig=0.45)

def sh_drip(t, d):            # drip check: cologne = air freshener
    body = E.tiny_room(t=t)
    spray = t > d * 0.35
    tie = '<path d="M-26 -250 L0 -236 L-26 -222 Z M26 -250 L0 -236 L26 -222 Z" fill="#c0392b" stroke="#111" stroke-width="4"/><circle cx="0" cy="-236" r="7" fill="#c0392b"/>'
    can = ('<g transform="translate(150,-330) rotate(-20)" stroke="#111" stroke-width="5"><rect x="-22" y="-60" width="44" height="100" rx="8" fill="#2fae6a"/>'
           '<rect x="-12" y="-76" width="24" height="18" fill="#bfc6d0"/><text x="0" y="0" text-anchor="middle" font-family="Arial Black" font-size="13" fill="#fff" stroke="none">PINE</text></g>')
    jak = W.jak_stand("smirk", 520, 1640, 1.05, arms=[((-80, -196), (-80, -100)), ((96, -240), (140, -330))], top=tie + can)
    mist = ""
    if spray:
        for k in range(10):
            ph = (t * 2 + k / 10) % 1
            mist += f'<circle cx="{620 - 160 * ph + 30 * math.sin(k):.0f}" cy="{1180 + 60 * math.cos(k * 2) + 40 * ph:.0f}" r="{14 + 30 * ph:.0f}" fill="#bff5c8" opacity="{0.7 * (1 - ph):.2f}" stroke="#111" stroke-width="2"/>'
    flies = "".join(DT.roach(300 + 40 * k + 30 * math.sin(t * 6 + k), 1700 + 20 * k, t) for k in range(2))
    txt = pop("DRIP CHECK", 540, 640, 92, "#39ff88", -5)
    if spray:
        txt += pop("cologne: PINE AIR FRESHENER", 540, 760, 46, "#ffffff", 3)
    return finish(B.frame(body + jak + mist + DT.studio_fg(t) + flies, txt, zoom=1.04, zc=(520, 1100)), BAL, vig=0.1)

def sh_arrive(t, d):          # 'somewhere fancy': prices pop up one by one, bigger each beat
    body = DT.restaurant(t)
    n = min(3, int(t / (d / 4)))
    jak = jak_at("alert" if n < 2 else "panic")
    girl = girl_at("happy", CH.LOOK_IN)
    wt = DT.waiter(560, 1420, 0.95, "smug", tray=True)
    tab = TABLE(t, fry=None)
    prices = [("$48", 200, 900, 60), ("$96", 870, 880, 80), ("$140", 300, 1050, 104), ("$$$$", 780, 1060, 130)]
    txt = "".join(pop(p, x, y, s, "#ffe14d" if k < 3 else "#ff3b5c", -10 + 6 * k) for k, (p, x, y, s) in enumerate(prices[:n + 1]))
    if n < 1:
        txt += pop("'somewhere fancy ;)'", 540, 620, 64, "#ff8fb1", -3)
    sw = CH.sweat(2 + 2 * n, t, hx=300, hy=1100) if n >= 2 else ""
    return finish(B.frame(body + wt + jak + girl + tab + sw + DT.restaurant_fg(t), txt, zoom=1.0 + 0.05 * t / d, zc=(540, 1300)), BAL, vig=0.1 + 0.08 * n)

def sh_menu(t, d):            # menu close-up: AIR $6
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a1e22"/>' + DT.candle_small(900, 1800, t) + DT.candle_small(160, 1820, t + 2)
    jit = 3 * math.sin(t * 50)
    s += (f'<g transform="translate({540 + jit:.0f},1190) rotate(-2)" stroke="#111" stroke-width="9"><rect x="-380" y="-560" width="760" height="1120" rx="10" fill="#f4f1ea"/>'
          '<rect x="-350" y="-530" width="700" height="1060" fill="none" stroke="#b8963e" stroke-width="6"/>'
          '<text x="0" y="-420" text-anchor="middle" font-family="Georgia" font-style="italic" font-weight="bold" font-size="72" fill="#111" stroke="none">Chez Pricey</text>')
    items = [("Water", "$9"), ("Bread (1 slice)", "$14"), ("Air", "$6"), ("Lobster", "$89"), ("Champagne", "$96"), ("1 Fry", "$4")]
    for k, (a, b) in enumerate(items):
        y = -280 + k * 120
        s += (f'<text x="-300" y="{y}" font-family="Georgia" font-size="48" fill="#111" stroke="none">{a}</text>'
              f'<text x="300" y="{y}" text-anchor="end" font-family="Georgia" font-weight="bold" font-size="48" fill="#111" stroke="none">{b}</text>'
              f'<path d="M-60 {y - 10} L200 {y - 10}" stroke="#999" stroke-width="3" stroke-dasharray="4 10"/>')
    s += '<ellipse cx="0" cy="318" rx="330" ry="66" fill="none" stroke="#c0392b" stroke-width="9"/></g>'
    for x in (150, 930):
        s += f'<ellipse cx="{x + jit:.0f}" cy="1700" rx="80" ry="66" fill="#f4efe6" stroke="#111" stroke-width="8"/>'
    return finish(B.frame(s, pop("the cheapest thing:", 540, 560, 64, "#ffffff", -4) if t > d * 0.4 else "", zoom=1.0 + 0.06 * t / d, zc=(540, 1400)), BAL, vig=0.3)

def sh_fry(t, d):             # ONE fry, cut in half to share... she LAUGHS (hope)
    body = DT.restaurant(t)
    cut = t > d * 0.35
    laugh = t > d * 0.55
    knife = ('<g transform="translate(110,-150) rotate(30)" stroke="#111" stroke-width="4"><rect x="-6" y="-80" width="12" height="70" fill="#bfc6d0"/>'
             '<rect x="-8" y="-12" width="16" height="44" rx="4" fill="#6b4a33"/></g>') if not cut else ""
    jak = jak_at("win" if laugh else "adjust", arms=[((-80, -196), (-80, -100)), ((90, -200), (130, -160))], top=knife)
    girl = girl_at("laugh" if laugh else "meh", CH.LAUGH_B if laugh else CH.LOOK_IN)
    tab = TABLE(t, fry="half" if cut else "whole")
    hearts = ""
    if laugh:
        for k in range(6):
            ph = (t * 1.2 + k / 6) % 1
            x, y = 560 + 200 * math.sin(k * 2.1), 1260 - 500 * ph
            hearts += (f'<path d="M{x - 26:.0f} {y:.0f} C{x - 26:.0f} {y - 30:.0f} {x:.0f} {y - 30:.0f} {x:.0f} {y - 10:.0f} C{x:.0f} {y - 30:.0f} {x + 26:.0f} {y - 30:.0f} {x + 26:.0f} {y:.0f} L{x:.0f} {y + 26:.0f} Z" '
                       f'fill="#ff4fa0" stroke="#111" stroke-width="4" opacity="{1 - ph:.2f}"/>')
    txt = pop("1 FRY. TO SHARE.", 540, 640, 80, "#ffe14d", -5)
    if laugh:
        txt += pop("SHE LAUGHED??", 540, 900, 86, "#ff8fb1", 5)
    return finish(B.frame(body + jak + girl + tab + hearts + DT.restaurant_fg(t), txt, zoom=1.04 + 0.04 * t / d, zc=(540, 1300)), BAL, vig=0.1)

def sh_smile(t, d):           # punch-in: hope (pink rays)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#3a1030"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1000 L{540 + 1400 * math.cos(a):.0f} {1000 + 1400 * math.sin(a):.0f}" stroke="#ff8fb1" stroke-width="30" opacity="0.12"/>'
    s += DT.jak_head(540, 1080, 3.2, sface("win"))
    for k in range(5):
        y = 1500 - (t * 400 + k * 110) % 600
        x = 170 + k * 185
        s += f'<path d="M{x - 30} {y} C{x - 30} {y - 36} {x} {y - 36} {x} {y - 12} C{x} {y - 36} {x + 30} {y - 36} {x + 30} {y} L{x} {y + 30} Z" fill="#ff4fa0" stroke="#111" stroke-width="5"/>'
    return B.frame(s, pop("WE'RE SO BACK", 540, 640, 92, "#ff8fb1", -6))

def sh_bill(t, d):            # the bill counts up line by line - she ordered the lobster
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2a1e22"/>' + DT.candle_small(920, 1820, t)
    k = min(1, t / (d * 0.85))
    lines = [("1 FRY", 4.00), ("LOBSTER (hers)", 89.00), ("CHAMPAGNE (hers)", 96.00), ("AIR x2", 12.00), ("SERVICE 20%", 11.40)]
    n = min(len(lines), int(k * len(lines)) + 1)
    tot = sum(v for _, v in lines[:n])
    jit = (2 + 5 * k) * math.sin(t * 55)
    s += (f'<g transform="translate({540 + jit:.0f},1120) rotate(2)" stroke="#111" stroke-width="8"><path d="M-300 -520 L300 -520 L300 520 L270 545 L240 520 L210 545 L180 520 L150 545 L120 520 L90 545 L60 520 L30 545 L0 520 L-30 545 L-60 520 L-90 545 L-120 520 L-150 545 L-180 520 L-210 545 L-240 520 L-270 545 L-300 520 Z" fill="#f4f1ea"/>'
          '<text x="0" y="-430" text-anchor="middle" font-family="Courier New" font-weight="bold" font-size="52" fill="#111" stroke="none">CHEZ PRICEY</text>')
    for i, (a, v) in enumerate(lines[:n]):
        y = -320 + i * 90
        s += (f'<text x="-260" y="{y}" font-family="Courier New" font-weight="bold" font-size="38" fill="#111" stroke="none">{a}</text>'
              f'<text x="260" y="{y}" text-anchor="end" font-family="Courier New" font-weight="bold" font-size="38" fill="#111" stroke="none">${v:.2f}</text>')
    s += (f'<path d="M-260 180 L260 180" stroke-dasharray="12 10" stroke-width="5"/>'
          f'<text x="-260" y="290" font-family="Courier New" font-weight="bold" font-size="56" fill="#111" stroke="none">TOTAL</text>'
          f'<text x="260" y="290" text-anchor="end" font-family="Courier New" font-weight="bold" font-size="60" fill="#c0392b" stroke="none">${tot:.2f}</text></g>')
    for x in (160, 920):
        s += f'<ellipse cx="{x + jit:.0f}" cy="1620" rx="80" ry="66" fill="#f4efe6" stroke="#111" stroke-width="8"/>'
    s += CH.sweat(3 + int(4 * k), t, hx=540, hy=1750)
    return finish(B.frame(s, "", zoom=1.0 + 0.1 * k, zc=(540, 1300), shake=jit * 0.4), BAL, vig=0.3 + 0.35 * k)

def sh_declined(t, d):        # PROCESSING... (frozen) -> DECLINED. silence.
    frozen = t < d * 0.45
    if frozen:
        return finish(B.frame(DT.card_terminal(t / (d * 0.45) * 0.92, "processing", t), "", tint="rgba(0,0,0,0.25)"), BAL, vig=0.6)
    early = t < d * 0.45 + 0.4
    return finish(B.frame(DT.card_terminal(1, "declined", t), pop("*BEEP*", 540, 520, 110, "#ff3b5c", -8) if early else "",
                          shake=(12 * math.sin(t * 80) if early else 0), tint="rgba(60,0,0,0.15)"), BAL, vig=0.6)

def sh_chad(t, d):            # the Chad slaps down cash... she leaves with him
    body = DT.restaurant(t)
    k1 = min(1, t / (d * 0.3))
    leave = t > d * 0.5
    lk = max(0, (t - d * 0.5) / (d * 0.5))
    cx = 1300 - 340 * k1 + 380 * lk
    gx = 760 + 380 * lk
    chad = W.chad_wrap(W.chad("laugh" if leave else "smug", arm=((140, -400), (190, -470))), cx, 1930, 1.0)
    cash = (f'<g transform="translate({cx + 190:.0f},{1930 - 470:.0f}) rotate(-20)">' + "".join(
        f'<rect x="-30" y="{-k * 10}" width="60" height="34" rx="3" fill="#8fd18a" stroke="#111" stroke-width="4"/>' for k in range(4)) + '</g>') if not leave else ""
    girl = girl_at("laugh" if leave else "happy", CH.WAVEUP if leave else CH.LOOK_IN, gx, flip=not leave)
    jak = jak_at("deadpan")
    tab = TABLE(t, fry="half", lobster=not leave, bill=True)
    txt = pop("I GOT THIS, BABE.", 560, 800, 66, "#ffffff", -4) if not leave else pop("...she left. with him.", 540, 760, 64, "#ffffff", 3)
    return finish(B.frame(body + jak + girl + chad + tab + cash + DT.restaurant_fg(t), txt, zoom=1.02, zc=(540, 1300)), BAL, vig=0.15 + 0.2 * lk)

def sh_dishes(t, d):          # washing dishes to pay off the bill
    body = DT.dish_pit(t)
    rag = 20 * math.sin(t * 16)
    apron = '<path d="M-60 -220 L60 -220 L70 -40 L-70 -40 Z" fill="#f4f1ea" stroke="#111" stroke-width="5"/>'
    plate = f'<ellipse cx="{rag:.0f}" cy="-120" rx="60" ry="16" fill="#f4f1ea" stroke="#111" stroke-width="4"/>'
    jak = W.jak_stand("deadpan", 540, 1760, 1.15, arms=[((-80, -196), (-40 + rag, -130)), ((80, -196), (40 + rag, -130))], top=apron + plate)
    sink = '<g transform="translate(0,170)">' + DT.sink_and_dishes(t, 14) + "</g>"
    cnt = 1 + int(t / (d / 6))
    txt = pop("WORKING OFF THE BILL", 540, 640, 66, "#ffe14d", -4) + pop(f"plate {cnt} / 212", 540, 760, 50, "#ffffff", 3)
    return finish(B.frame(body + jak + sink, txt, tint="rgba(20,30,20,0.15)", zoom=1.02, zc=(540, 1300)), BAL, vig=0.25)

def sh_dream(t, d):           # walking home in the dark, dreaming of the two girls
    s = DT.storefronts(t)
    s += '<rect x="-100" y="-100" width="1300" height="2200" fill="#0a0c24" opacity="0.45"/>'
    s += DT.string_lights([(-40, 900), (540, 940), (1120, 900)], t, cols=("#ffe9a0", "#ff4fa0", "#ffd76a"))
    x = 820
    jak = W.jak_stand("smirk", x, 1700, 0.95, arms=[((-80, -196), (-80, -100)), ((80, -196), (80, -100))])
    s += DT.npc_stand(160, 1560, 0.75, coat="#6b6560", mood="smug")
    cloud = f'<g transform="translate(0,140)">{R.cloud_svg((x, 1150))}</g>'
    fg = DT.sidewalk_fg(t)
    return ("dream", finish(B.frame(s + jak + fg + cloud, pop("someday...", 420, 1330, 64, "#ff4fa0", -4), tint="rgba(10,10,40,0.25)"), BAL), 3.0 + t)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE.
    s = board3(t, crossed=True) + candle_light(t)
    turn = t > d * 0.5
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), BAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: 1 DAY LEFT ...and mom wants a family dinner
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    k = min(1, t / 0.35)
    s += DT.phone_notif(540, 760, 0.6 + 0.4 * k, "MOM", "family dinner sunday.", "your cousin the DENTIST", "is coming. wear a shirt.")
    s += '<text x="540" y="1180" text-anchor="middle" font-family="Arial Black" font-size="124" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">1 DAY LEFT</text>'
    s += '<text x="540" y="1290" text-anchor="middle" font-family="Arial Black" font-size="50" fill="#ffffff">...and mom wants answers.</text>'
    s += '<text x="540" y="1380" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">balance: $0.31</text>'
    return finish(B.frame(s, ""), BAL, ban=False, vig=0.5)

SHOTS = [(7, sh_open), (6, sh_drip), (7, sh_arrive), (3, sh_menu), (6, sh_fry), (2, sh_smile), (6, sh_bill), (4, sh_declined),
         (8, sh_chad), (5, sh_dishes), (6, sh_dream), (3, R.sh_cry), (7, sh_notdone), (7, sh_cliff)]
# hope swells at the fry, ducks + low-pass on the bill, SILENCE on DECLINED, low-pass dishes/dream/tears, swell at I'M NOT DONE
AUDIO = [(0.55, True), (0.9, False), (0.85, False), (0.6, True), (1.0, False), (1.0, False), (0.35, True), (0.0, False),
         (0.7, False), (0.55, True), (0.3, True), (0.25, True), (0.85, False), (1.0, False)]
C.SHOTS, C.AUDIO, C.OUT = SHOTS, AUDIO, OUT

CLOUD_DY = 140                      # the dream cloud is drawn 140 px lower (clear of the banner); composite to match

def assemble():
    from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
    d = json.load(open(f"{OUT}/plan.json"))
    sx = 1080 / 1052
    for k, (i, u, dd) in enumerate(d["plan"]):
        key = f"{i:02d}_{u:07.4f}"
        im = Image.open(f"{OUT}/s{key}.png").convert("RGB")
        if key in d["dreams"]:
            dr = Image.open(f"{OUT}/d{key}.png").convert("RGB")
            dr = ImageEnhance.Color(dr).enhance(1.25).resize((int(1080 * 0.62), int(1920 * 0.62)))
            mask = Image.new("L", im.size, 0); md = ImageDraw.Draw(mask)
            for x, y, r in d["cloud"]:
                X, Y, Rr = (x - 14) * sx, (y + CLOUD_DY - 25) * sx, r * sx
                md.ellipse([X - Rr, Y - Rr, X + Rr, Y + Rr], fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(6))
            layer = Image.new("RGB", im.size, (255, 255, 255))
            cx, cy = int((560 - 14) * sx), int((690 + CLOUD_DY - 25) * sx)
            layer.paste(dr, (cx - dr.width // 2, cy - dr.height // 2 - 40))
            layer = Image.blend(layer, Image.new("RGB", im.size, (255, 200, 240)), 0.12)
            im = Image.composite(layer, im, mask)
        im.save(f"{OUT}/f{k:04d}.png")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        C.audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in (dd * 0.3, dd * 0.8):
                r = fn(u, dd)
                svg = r[1] if isinstance(r, tuple) else r
                open(f"{OUT}/../still_{i:02d}_{u:.2f}.svg", "w").write(svg)
    else:
        C.render_all()
