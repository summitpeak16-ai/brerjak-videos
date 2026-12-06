"""Brerjak ep05 'Family Dinner' (Act 1: struggles & dreams).
Callback: 1 DAY LEFT + family dinner -> mom's porch with $2.99 gas-station flowers, the cousin parked his BOAT ->
the question builds word by word: 'SO... WHEN... WILL YOU GET... A REAL JOB?' -> cousin the dentist flexes (teeth
sparkle, numbers count up) -> uncle's crypto advice (down 97%, 'long game') -> the kids table at 29 -> grandma's
envelope (HOPE) -> smile punch-in -> scratch ticket: carrot... carrot... TRY AGAIN (SILENCE) -> 'we're hiring...
a RECEPTIONIST', everyone laughs -> alone in the backyard, dreams of buying mom a house -> tears -> mom's leftovers +
note 'proud of you anyway' -> 'I'M NOT DONE.' -> cliffhanger: RENT DUE TOMORROW ...and HR wants a 'quick chat'."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_family")
os.environ["EP_OUT"] = OUT
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import ep_rent as R
import detail as DT
import ep_car as C

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
os.makedirs(OUT, exist_ok=True)
finish, goal_board, candle_light = C.finish, C.goal_board, C.candle_light
BAL = 0.31

def board4(t, crossed=False, note=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 4<")
    s += ('<g transform="translate(240,1170) rotate(-8)" stroke="#111" stroke-width="4"><rect x="-90" y="-60" width="180" height="120" fill="#ff8fb1"/>'
          '<text x="0" y="-12" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#111" stroke="none">RENT:</text>'
          '<text x="0" y="30" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="30" fill="#c0392b" stroke="none">$1,200</text>'
          '<circle cx="0" cy="-52" r="8" fill="#e0304a"/></g>')
    s += ('<g transform="translate(850,1150) rotate(7)" stroke="#111" stroke-width="4"><rect x="-110" y="-66" width="220" height="132" fill="#ffe14d"/>'
          '<text x="0" y="-16" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#111" stroke="none">FAMILY DINNER</text>'
          '<text x="0" y="24" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="26" fill="#c0392b" stroke="none">(wear a shirt)</text>'
          '<circle cx="0" cy="-58" r="8" fill="#e0304a"/></g>')
    if crossed:
        s += '<path d="M750 1090 L950 1210 M950 1090 L750 1210" stroke="#c0392b" stroke-width="12"/>'
    if note:
        s += ('<g transform="translate(470,860) rotate(-10)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#ffe14d"/>'
              '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
              '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text>'
              '<circle cx="0" cy="-30" r="7" fill="#e0304a"/></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    s += ('<g transform="translate(300,1320) rotate(3)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#2f6bff"/>'
          '<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#fff" stroke="none">BUS PASS</text></g>')
    return s

def jak_seat(face, x=870, arms=None, top="", sc=1.3, fy=1880):
    return W.jak_stand(face, x, fy, sc, arms=arms, top=top)

FAM = lambda t, ask=None, laugh=False: (
    DT.relative("mom", 150, 1790, 1.28, "laugh" if laugh else ("meh" if not ask else "smug"), t)
    + DT.relative("cousin", 395, 1790, 1.28, "laugh" if laugh else "smug", t)
    + DT.relative("uncle", 645, 1790, 1.28, "laugh" if laugh else "meh", t))

# ---------------- shots ----------------
def sh_open(t, d):            # callback: 1 DAY LEFT ...+ family dinner
    s = board4(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    txt = pop("1 DAY LEFT.", 540, 1400, 104, "#ff3b5c", -4)
    if t > d * 0.5:
        txt += pop("+ FAMILY DINNER.", 540, 1530, 74, "#ffe14d", 4)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1000)), BAL, vig=0.45)

def sh_porch(t, d):           # gas-station flowers... the cousin brought his BOAT
    body = DT.porch(t)
    late = t > d * 0.5
    fl = DT.wilted_flowers(120, -230, -20)
    jak = W.jak_stand("smirk" if not late else "deadpan", 300, 1800, 1.1, arms=[((-80, -196), (-80, -100)), ((90, -200), (130, -230))], top=fl)
    mom = DT.relative("mom", 560, 1500, 1.05, "laugh", t, arm_up=True)
    boat = DT.boat_trailer(820, 1640, 0.8) if late else ""
    txt = pop("MY BABY!!", 600, 880, 76, "#ff8fb1", 5) if not late else pop("cousin brought his BOAT.", 540, 700, 58, "#ffffff", -3)
    txt += pop("$2.99 flowers", 260, 1230, 44, "#ffe14d", -8)
    return finish(B.frame(body + mom + boat + jak + DT.porch_fg(t), txt, zoom=1.02 + 0.03 * t / d, zc=(540, 1300)), BAL, vig=0.1)

def sh_ask(t, d):             # the question builds word by word, bigger and bigger
    body = DT.dining_room(t)
    n = min(3, int(t / (d / 4)))
    words = [("SO...", 260, 760, 70), ("WHEN...", 760, 820, 82), ("WILL YOU GET...", 470, 960, 84), ("A REAL JOB?", 540, 1130, 120)]
    txt = "".join(pop(w, x, y, s, "#ffffff" if k < 3 else "#ff3b5c", -8 + 5 * k) for k, (w, x, y, s) in enumerate(words[:n + 1]))
    jak = jak_seat("alert" if n < 2 else "panic")
    sw = CH.sweat(2 + 2 * n, t, hx=900, hy=1260) if n >= 1 else ""
    s = body + FAM(t, ask=True) + jak + DT.family_table(t) + sw + DT.dining_fg(t)
    return finish(B.frame(s, txt, zoom=1.0 + 0.04 * n, zc=(620, 1350), shake=(3 * math.sin(t * 60) if n == 3 else 0)), BAL, vig=0.1 + 0.1 * n)

def sh_cousin(t, d):          # cousin the dentist flexes - stats count up, teeth sparkle
    body = DT.dining_room(t)
    k = min(3, int(t / (d / 4)))
    rays = ""
    for i in range(16):
        a = i * math.pi / 8 + t * 2
        rays += f'<path d="M440 1160 L{440 + 900 * math.cos(a):.0f} {1160 + 900 * math.sin(a):.0f}" stroke="#ffffff" stroke-width="26" opacity="0.10"/>'
    cous = DT.relative("cousin", 440, 1800, 1.35, "smug", t, arm_up=True)
    mom = DT.relative("mom", 140, 1820, 1.0, "laugh", t)
    jak = jak_seat("deadpan", x=880, sc=1.2 - 0.08 * k, fy=1800 - 30 * k)
    stats = [("$400K / YEAR", 300, 680), ("2nd BOAT", 800, 760), ("3 KIDS + A WIFE", 330, 880), ("PERFECT TEETH", 720, 1000)]
    txt = "".join(pop(w, x, y, 50 + 6 * i, "#ffe14d", -6 + 4 * i) for i, (w, x, y) in enumerate(stats[:k + 1]))
    s = body + rays + mom + cous + jak + DT.family_table(t, plates=3) + DT.dining_fg(t)
    return finish(B.frame(s, txt, zoom=1.02 + 0.03 * t / d, zc=(540, 1300)), BAL, vig=0.1)

def sh_uncle(t, d):           # uncle's crypto advice
    body = DT.dining_room(t)
    later = t > d * 0.5
    unc = DT.relative("uncle", 380, 1800, 1.35, "smug" if not later else "laugh", t, arm_up=True)
    jak = jak_seat("alert" if not later else "deadpan", x=820, sc=1.25)
    txt = pop("kid. buy $GUTTERCOIN.", 540, 900, 60, "#39ff88", -4)
    if later:
        txt += pop("i'm down 97%...", 420, 1020, 56, "#ff3b5c", 4) + pop("it's a LONG game.", 620, 1120, 56, "#ffffff", -3)
    s = body + unc + jak + DT.family_table(t, turkey=True, plates=2) + DT.dining_fg(t)
    return finish(B.frame(s, txt, zoom=1.03, zc=(540, 1300)), BAL, vig=0.12)

def sh_kids(t, d):            # the kids table. age 29.
    body = DT.dining_room(t)
    k1 = DT.relative("kid", 300, 1700, 0.62, "laugh", t)
    k2 = DT.relative("kid2", 780, 1700, 0.62, "smug", t)
    jak = W.jak_stand("deadpan", 540, 1800, 1.0, legs=[((-60, -50), (-90, 10)), ((60, -50), (90, 10))])
    s = body + k1 + k2 + jak + DT.kids_table(t)
    txt = pop("the kids table.", 540, 720, 70, "#ffffff", -4) + pop("age: 29", 540, 830, 62, "#ff3b5c", 4)
    if t > d * 0.5:
        txt += pop("my allowance > ur balance", 540, 1000, 46, "#ffe14d", -3)
    return finish(B.frame(s + DT.dining_fg(t), txt, zoom=1.04, zc=(540, 1350)), BAL, vig=0.15)

def sh_kitchen(t, d):         # grandma slips him an envelope... HOPE
    body = DT.moms_kitchen(t)
    got = t > d * 0.45
    env = ('<g transform="translate(100,-260) rotate(-12)" stroke="#111" stroke-width="5"><rect x="-60" y="-38" width="120" height="76" fill="#f4f1ea"/>'
           '<path d="M-60 -38 L0 6 L60 -38" fill="none"/><path d="M-10 10 C-10 0 10 0 10 10 L0 22 Z" fill="#e0304a" stroke-width="3"/></g>')
    gma = DT.relative("grandma", 300, 1760, 1.0, "laugh", t, arm_up=not got)
    jak = W.jak_stand("win" if got else "alert", 700, 1800, 1.1, arms=[((-80, -196), (-80, -100)), ((90, -200), (120, -250))], top=env if got else "")
    if not got:
        jak += ('<g transform="translate(410,1400) rotate(-12)" stroke="#111" stroke-width="5"><rect x="-60" y="-38" width="120" height="76" fill="#f4f1ea"/>'
                '<path d="M-60 -38 L0 6 L60 -38" fill="none"/></g>')
    txt = pop("psst... take this", 330, 1030, 54, "#ff8fb1", -5)
    if got:
        txt += pop("GRANDMA ENVELOPE??", 600, 760, 72, "#39ff88", 4)
    return finish(B.frame(body + gma + jak, txt, zoom=1.02 + 0.04 * t / d, zc=(540, 1300)), BAL, vig=0.1)

def sh_smile(t, d):           # punch-in: hope (gold rays)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#3a2a08"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1050 L{540 + 1400 * math.cos(a):.0f} {1050 + 1400 * math.sin(a):.0f}" stroke="#f2c230" stroke-width="30" opacity="0.14"/>'
    s += DT.jak_head(540, 1130, 3.2, sface("win"))
    return B.frame(s, pop("WE'RE SO BACK", 540, 640, 92, "#f2c230", -6))

def sh_scratch(t, d):         # carrot... carrot... freeze... TRY AGAIN.
    build = d * 0.62
    if t < build:
        k = t / build * 2.2
        coin = f'<g transform="translate({300 + 220 * min(2, int(k)) + 40 * math.sin(t * 30):.0f},1110)" stroke="#111" stroke-width="6"><circle r="44" fill="#d8b04a"/><circle r="30" fill="none" stroke-width="3"/></g>'
        s = DT.scratch_ticket(k, False, t) + coin + CH.sweat(int(2 + 3 * k), t, hx=540, hy=1700)
        return finish(B.frame(s, "", zoom=1.0 + 0.12 * t / build, zc=(760, 1100), shake=1.5 * math.sin(t * 50)), BAL, vig=0.3 + 0.2 * t / build)
    early = t < build + 0.4
    s = DT.scratch_ticket(3, True, t)
    return finish(B.frame(s, pop("TRY AGAIN.", 540, 560, 100, "#ff3b5c", -6) if not early else "", shake=(10 * math.sin(t * 80) if early else 0),
                          zoom=1.12, zc=(760, 1100), tint="rgba(40,0,0,0.18)"), BAL, vig=0.6)

def sh_laugh(t, d):           # 'we're hiring at the clinic... a RECEPTIONIST' - everyone laughs
    body = DT.dining_room(t)
    l = t > d * 0.45
    jak = jak_seat("deadpan")
    s = body + FAM(t, laugh=l) + jak + DT.family_table(t) + DT.dining_fg(t)
    txt = pop("we're hiring at the clinic...", 480, 900, 52, "#ffffff", -4)
    if l:
        txt += pop("...a RECEPTIONIST", 540, 1010, 66, "#ff8fb1", 4)
        for k in range(4):
            txt += pop("HA", 160 + 230 * k, 1180 + 30 * math.sin(t * 12 + k), 56, "#ffe14d", -12 + 8 * k)
    return finish(B.frame(s, txt, zoom=1.0 + 0.06 * t / d, zc=(680, 1300)), BAL, vig=0.2 + 0.25 * (t / d))

def sh_dream(t, d):           # alone in the backyard - dreams of buying mom a house
    s = DT.backyard(t)
    x = 320
    jak = W.jak_stand("smirk", x, 1760, 0.95, legs=[((-60, -50), (-80, 10)), ((60, -50), (80, 10))])
    cloud = f'<g transform="translate(0,{C_DY})">{R.cloud_svg((x, 1080))}</g>' + DT.dream_house_cloud(t, C_DY)
    return finish(B.frame(s + jak + DT.backyard_fg(t) + cloud, pop("someday, mom...", 760, 1480, 62, "#ff8fb1", -4), tint="rgba(10,10,40,0.2)"), BAL, vig=0.2)
C_DY = 140

def sh_leftovers(t, d):       # at the door, mom hands him leftovers + a note
    body = DT.porch(t)
    give = t > d * 0.35
    mom = DT.relative("mom", 560, 1500, 1.05, "meh" if not give else "smug", t, arm_up=not give)
    tw = DT.tupperware(140, -240, 0.8, note=True) if give else ""
    jak = W.jak_stand("deadpan" if not give else "smirk", 320, 1800, 1.1, arms=[((-80, -196), (-60, -120)), ((90, -200), (120, -220))], top=tw)
    if not give:
        jak += DT.tupperware(680, 1300, 0.8, note=False)
    txt = pop("leftovers.", 540, 720, 70, "#ffffff", -4)
    if give:
        txt += pop("+ a note.", 560, 830, 62, "#ffe14d", 4)
    s = body + mom + jak + DT.porch_fg(t)
    return finish(B.frame(s, txt, tint="rgba(10,10,40,0.25)", zoom=1.02 + 0.05 * t / d, zc=(420, 1300)), BAL, vig=0.3)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (mom's note pinned)
    s = board4(t, crossed=True, note=True) + candle_light(t)
    turn = t > d * 0.45
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(for mom.)", 540, 1210, 56, "#ff8fb1", 3) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), BAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: RENT DUE TOMORROW ...and HR wants a 'quick chat'
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    k = min(1, t / 0.35)
    s += DT.phone_notif(540, 760, 0.6 + 0.4 * k, "HR - Karen", "quick chat tomorrow 9am?", "bring your badge.", "...and a box.")
    s += '<text x="540" y="1180" text-anchor="middle" font-family="Arial Black" font-size="104" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">RENT DUE</text>'
    s += '<text x="540" y="1290" text-anchor="middle" font-family="Arial Black" font-size="104" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">TOMORROW</text>'
    s += '<text x="540" y="1390" text-anchor="middle" font-family="Arial Black" font-size="48" fill="#ffffff">...and HR wants a "quick chat".</text>'
    s += '<text x="540" y="1470" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">balance: $0.31</text>'
    return finish(B.frame(s, ""), BAL, ban=False, vig=0.5)

SHOTS = [(6, sh_open), (7, sh_porch), (7, sh_ask), (6, sh_cousin), (6, sh_uncle), (4, sh_kids), (6, sh_kitchen), (2, sh_smile),
         (5, sh_scratch), (5, sh_laugh), (6, sh_dream), (3, R.sh_cry), (5, sh_leftovers), (6, sh_notdone), (7, sh_cliff)]
# per shot: list of (start_fraction, gain, lowpass). ducks as the question builds, swells at grandma's envelope,
# low + muffled while scratching, SILENCE at TRY AGAIN, low-pass laugh/dream/tears/leftovers, swell at I'M NOT DONE.
AUDIO = [[(0, 0.55, True)], [(0, 0.9, False)], [(0, 0.8, False), (0.75, 0.5, True)], [(0, 1.0, False)], [(0, 0.9, False)],
         [(0, 0.85, False)], [(0, 0.9, False), (0.45, 1.0, False)], [(0, 1.0, False)], [(0, 0.3, True), (0.62, 0.0, False)],
         [(0, 0.45, True)], [(0, 0.3, True)], [(0, 0.25, True)], [(0, 0.4, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
C.SHOTS, C.OUT = SHOTS, OUT

def audio(src, start, out):
    import numpy as np, wave
    d = json.load(open(f"{OUT}/plan.json"))
    w = wave.open(src); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    seg = a[int(start * sr): int((start + d["total"]) * sr)].copy()
    lp = seg.copy(); ker = np.ones(40) / 40
    for c in (0, 1):
        lp[:, c] = np.convolve(seg[:, c], ker, mode="same")
    gain = np.zeros(len(seg)); use_lp = np.zeros(len(seg))
    for (a0, b0, i) in d["bounds"]:
        parts = AUDIO[i]
        for j, (f, g, l) in enumerate(parts):
            s0 = a0 + f * (b0 - a0); e0 = a0 + (parts[j + 1][0] if j + 1 < len(parts) else 1) * (b0 - a0)
            gain[int(s0 * sr): int(e0 * sr)] = g
            use_lp[int(s0 * sr): int(e0 * sr)] = 1.0 if l else 0.0
    sm = int(0.08 * sr)
    gain = np.convolve(gain, np.ones(sm) / sm, mode="same")
    use_lp = np.convolve(use_lp, np.ones(sm) / sm, mode="same")
    mix = (seg * (1 - use_lp[:, None]) + lp * use_lp[:, None]) * gain[:, None]
    fo = int(0.8 * sr); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.95, -1, 1)
    o = wave.open(out, "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

def assemble():               # no composited dreams this episode (the house is drawn in the cloud) - just copy in plan order
    import shutil
    d = json.load(open(f"{OUT}/plan.json"))
    for k, (i, u, dd) in enumerate(d["plan"]):
        shutil.copyfile(f"{OUT}/s{i:02d}_{u:07.4f}.png", f"{OUT}/f{k:04d}.png")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    elif len(sys.argv) > 1 and sys.argv[1] == "stills":
        os.makedirs(f"{OUT}/../stills_family", exist_ok=True)
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.85,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.85)):
                r = fn(u, dd)
                svg = r[1] if isinstance(r, tuple) else r
                open(f"{OUT}/../stills_family/st_{i:02d}_{u:.2f}.svg", "w").write(svg)
    else:
        C.render_all()
