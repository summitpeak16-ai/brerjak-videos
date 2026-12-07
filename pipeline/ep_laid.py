"""Brerjak ep06 'Laid Off' (Act 1: struggles & dreams).
Callback: RENT DUE TODAY + HR at 9am -> walks in, coworkers whisper 'dead man walking' -> HR Karen: the words build
'we're... RESTRUCTURING... and you're... the structure' -> 'BUT there's a SEVERANCE package!' (HOPE) -> smile punch-in ->
the envelope opens slowly... freeze... a $5 COFFEE GIFT CARD (SILENCE) -> box walk with a security escort ('can I have ur
chair?') -> outside in the rain the box bottom falls out -> unemployment office, ticket #847, NOW SERVING 003 ->
dozes off: dreams of being his OWN boss (CEO: BRERJAK, the old boss brings his latte) -> home at 2am: applied 1..100,
rejected 100 ('entry level: 10 yrs exp') -> tears -> 'I'M NOT DONE.' -> cliffhanger: RENT DUE TONIGHT ...and 2 jobs
just called back (night guard + barista) -> ep07 Two Jobs."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_laid")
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

def note(x, y, rot, col, l1, l2, c2="#c0392b", fs=26):
    return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="4"><rect x="-110" y="-60" width="220" height="120" fill="{col}"/>'
            f'<text x="0" y="-12" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="{fs}" fill="#111" stroke="none">{l1}</text>'
            f'<text x="0" y="28" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="{fs}" fill="{c2}" stroke="none">{l2}</text>'
            '<circle cx="0" cy="-52" r="8" fill="#e0304a"/></g>')

def board5(t, crossed=False, boss_note=False):
    s = goal_board(t).replace(">DAY 1<", ">DAY 5<")
    s += note(240, 1170, -8, "#ff8fb1", "RENT:", "TODAY!!")
    s += note(850, 1150, 7, "#ffe14d", "HR 9:00 AM", "(bring a box??)", fs=24)
    if crossed:
        s += '<path d="M750 1090 L950 1210 M950 1090 L750 1210" stroke="#c0392b" stroke-width="12"/>'
    if boss_note:
        s += note(470, 870, -10, "#39ff88", "BE YOUR", "OWN BOSS", "#111", 22)
    s += ('<g transform="translate(470,1330) rotate(-4)" stroke="#111" stroke-width="4"><rect x="-80" y="-34" width="160" height="68" fill="#f4f1ea"/>'
          '<text x="0" y="-4" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#111" stroke="none">proud of you</text>'
          '<text x="0" y="20" text-anchor="middle" font-family="Comic Sans MS, cursive" font-weight="bold" font-size="18" fill="#c0392b" stroke="none">anyway &lt;3 mom</text></g>')
    s += DT.string_lights([(40, 490), (540, 476), (1040, 490)], t)
    return s

BOX_ARMS = [((-80, -196), (-70, -236)), ((80, -196), (70, -236))]

# ---------------- shots ----------------
def sh_open(t, d):            # callback: RENT DUE TODAY + HR at 9am
    s = board5(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    txt = pop("RENT DUE TODAY.", 540, 1430, 92, "#ff3b5c", -4)
    if t > d * 0.5:
        txt += pop("+ HR wants a \"chat\".", 540, 1550, 64, "#ffe14d", 4)
    return finish(B.frame(s + jak, txt, zoom=1.0 + 0.12 * t / d, zc=(540, 1000)), BAL, vig=0.45)

def sh_walk(t, d):            # walking in... everyone already knows
    body = E.office_room(t)
    late = t > d * 0.5
    x = 380 + 220 * t / d
    jak = W.jak_stand("smirk" if not late else "alert", x, 1500, 0.85,
                      arms=[((-80, -196), (-80, -100)), ((90, -200), (120, -150))],
                      top='<g transform="translate(128,-150)" stroke="#111" stroke-width="5"><path d="M-18 -26 L18 -26 L14 22 L-14 22 Z" fill="#f4f1ea"/><rect x="-20" y="-34" width="40" height="10" fill="#2f6bff"/></g>')
    guard = DT.role_npc("guard", 880, 1560, 0.85, "meh", t) if late else ""
    txt = pop("9:00 AM.", 300, 820, 64, "#ffffff", -5)
    if late:
        txt += pop("psst... dead man walking", 560, 960, 46, "#ff8fb1", 4)
        txt += pop("(security is waiting)", 700, 1200, 40, "#ffe14d", -3)
    return finish(B.frame(body + jak + guard + DT.office_fg(t), txt, zoom=1.02 + 0.04 * t / d, zc=(540, 1300)), BAL, vig=0.15)

def hr_scene(t, face, karen_mood="smug", env=False, arm=False, sweat=0, jsc=1.25, jy=1880):
    body = DT.hr_office(t)
    kar = DT.role_npc("karen", 300, 1700, 1.3, karen_mood, t, arm_up=arm)
    jak = W.jak_stand(face, 830, jy, jsc)
    sw = CH.sweat(sweat, t, hx=830, hy=1250) if sweat else ""
    return body + kar + jak + sw + DT.hr_desk(t, box=True, envelope=env)

def sh_hr(t, d):              # the words build: we're... RESTRUCTURING... and you're... the structure.
    n = min(3, int(t / (d / 4)))
    words = [("we're...", 250, 760, 66, "#ffffff"), ("RESTRUCTURING.", 560, 870, 86, "#ffe14d"),
             ("and you're...", 330, 1000, 66, "#ffffff"), ("THE STRUCTURE.", 560, 1130, 94, "#ff3b5c")]
    txt = "".join(pop(w, x, y, s, c, -8 + 5 * k) for k, (w, x, y, s, c) in enumerate(words[:n + 1]))
    s = hr_scene(t, "alert" if n < 2 else "panic", sweat=2 + 2 * n if n else 0)
    return finish(B.frame(s, txt, zoom=1.0 + 0.04 * n, zc=(620, 1350), shake=(3 * math.sin(t * 60) if n == 3 else 0)), BAL, vig=0.1 + 0.1 * n)

def sh_hope(t, d):            # BUT... a severance package! (HOPE)
    got = t > d * 0.4
    s = hr_scene(t, "win" if got else "alert", "laugh" if got else "smug", env=True, arm=True)
    glow = '<ellipse cx="560" cy="1420" rx="260" ry="120" fill="#f2c230" opacity="0.25"/>' if got else ""
    txt = pop("BUT... good news!", 330, 820, 62, "#ffffff", -5)
    if got:
        txt += pop("SEVERANCE PACKAGE!", 560, 960, 76, "#39ff88", 4)
    return finish(B.frame(s + glow, txt, zoom=1.02 + 0.05 * t / d, zc=(560, 1400)), BAL, vig=0.1)

def sh_smile(t, d):           # punch-in: hope (gold rays)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#3a2a08"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1050 L{540 + 1400 * math.cos(a):.0f} {1050 + 1400 * math.sin(a):.0f}" stroke="#f2c230" stroke-width="30" opacity="0.14"/>'
    s += DT.jak_head(540, 1130, 3.2, sface("win"))
    return B.frame(s, pop("RENT = PAID??", 540, 640, 92, "#f2c230", -6))

def envelope_close(k, reveal, t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#4a4a40"/>'
    s += '<path d="M-100 1500 L1200 1500 L1200 2100 L-100 2100 Z" fill="#a8956f" stroke="#111" stroke-width="8"/>'
    s += DT.bill_paper(200, 1700, -10, "NDA") + DT.bill_paper(880, 1740, 12, "SIGN HERE") + DT.sticky(620, 1800, 6)
    g = '<g transform="translate(540,1120) rotate(-3)" stroke="#111" stroke-width="10">'
    up = min(1, k) * 300
    if not reveal:
        g += f'<rect x="-250" y="{-150 - up:.0f}" width="500" height="300" fill="#f2c230"/>'
        g += f'<text x="0" y="{-60 - up:.0f}" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#111" stroke="none">$ $ $ ?</text>'
    else:
        g += ('<g transform="translate(0,-330) rotate(6)"><rect x="-250" y="-150" width="500" height="300" rx="26" fill="#6b4a33"/>'
              '<circle cx="-150" cy="-40" r="50" fill="#f4f1ea" stroke-width="6"/><path d="M-176 -50 L-124 -50 L-130 -14 L-170 -14 Z" fill="#6b4a33" stroke-width="4"/>'
              '<text x="70" y="-50" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#f4f1ea" stroke="none">COFFEE</text>'
              '<text x="70" y="30" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#f2c230" stroke="none">$5</text>'
              '<text x="0" y="116" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#f4f1ea" stroke="none">thanks for your service :)</text></g>'
              '<g transform="translate(260,-120)"><circle r="70" fill="#ff8fb1" stroke-width="6"/><text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">STRESS</text>'
              '<text x="0" y="38" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111" stroke="none">BALL</text></g>')
    g += ('<rect x="-280" y="-160" width="560" height="340" fill="#f4f1ea"/><path d="M-280 -160 L0 40 L280 -160" fill="none"/>'
          '<text x="0" y="140" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#c0392b" stroke="none">SEVERANCE</text></g>')
    s += g
    for k2, (px, py) in enumerate(((330, 1540), (760, 1560))):                                  # trembling paws
        s += f'<g transform="translate({px + 4 * math.sin(t * 50 + k2):.0f},{py})" stroke="#111" stroke-width="8"><ellipse rx="70" ry="50" fill="#f4efe6"/></g>'
    return s

def sh_reveal(t, d):          # opens it slowly... freeze... a $5 coffee gift card. silence.
    build = d * 0.6
    if t < build:
        k = t / build
        s = envelope_close(k, False, t) + CH.sweat(int(2 + 4 * k), t, hx=540, hy=1750)
        return finish(B.frame(s, "", zoom=1.0 + 0.12 * k, zc=(540, 1100), shake=1.5 * math.sin(t * 50)), BAL, vig=0.3 + 0.25 * k)
    early = t < build + 0.4
    s = envelope_close(1, True, t)
    txt = "" if early else pop("a $5 GIFT CARD.", 540, 1560, 92, "#ff3b5c", -5)
    return finish(B.frame(s, txt, shake=(10 * math.sin(t * 80) if early else 0), zoom=1.1, zc=(540, 1050), tint="rgba(40,0,0,0.18)"), BAL, vig=0.6)

def sh_boxwalk(t, d):         # the walk of shame: box + security escort. 'can I have ur chair?'
    body = E.office_room(t)
    x = 640 - 200 * t / d
    jak = W.jak_stand("deadpan", x, 1560, 0.9, arms=BOX_ARMS, top=DT.cardboard_box(0, -200, 0.75))
    guard = DT.role_npc("guard", x + 260, 1600, 0.9, "meh", t)
    txt = pop("walk of shame.", 540, 800, 70, "#ffffff", -4)
    if t > d * 0.4:
        txt += pop("can I have ur chair?", 330, 960, 50, "#ff8fb1", 5)
    if t > d * 0.7:
        txt += pop("and ur stapler?", 740, 1060, 50, "#ffe14d", -4)
    return finish(B.frame(body + jak + guard + DT.office_fg(t), txt, tint="rgba(10,10,40,0.12)", zoom=1.02 + 0.03 * t / d, zc=(540, 1300)), BAL, vig=0.25)

def sh_rain(t, d):            # outside in the rain: the box bottom gives out
    body = DT.storefronts(t)
    broke = t > d * 0.45
    if not broke:
        jak = W.jak_stand("deadpan", 520, 1720, 1.05, arms=BOX_ARMS, top=DT.cardboard_box(0, -200, 0.75))
        stuff = ""
    else:
        jak = W.jak_stand("panic", 520, 1720, 1.05, arms=BOX_ARMS, top=DT.cardboard_box(0, -200, 0.75, items=False, broken=True))
        stuff = (DT.plant(380, 1800, 0.7, dead=True) + DT.bill_paper(640, 1780, 20, "#1 DAD") +
                 '<rect x="700" y="1740" width="70" height="30" rx="8" fill="#c0392b" stroke="#111" stroke-width="5" transform="rotate(-20 735 1755)"/>'
                 '<rect x="250" y="1730" width="80" height="100" fill="#cfe8ff" stroke="#111" stroke-width="5" transform="rotate(14 290 1780)"/>')
    txt = pop("then it rained.", 540, 760, 70, "#ffffff", -4)
    if broke:
        txt += pop("*rip*", 760, 1300, 80, "#ff3b5c", 8)
    return finish(B.frame(body + jak + stuff + DT.sidewalk_fg(t) + W.rain(t), txt, tint="rgba(10,10,40,0.25)", zoom=1.03, zc=(540, 1350)), BAL, vig=0.3)

def sh_line(t, d):            # unemployment office: NOW SERVING 003. his ticket: #847
    body = DT.unemployment_office(t, 3)
    q = ""
    for k in range(6):
        q += DT.role_npc("job", 120 + k * 150, 1650 + (k % 2) * 20, 0.72 + 0.02 * (k % 3), "meh", t)
    jak = W.jak_stand("deadpan", 960, 1760, 0.95, arms=[((-80, -196), (-80, -100)), ((90, -200), (110, -240))],
                      top=DT.number_ticket(110, -280, 847, -10, 0.9))
    txt = pop("unemployment office.", 540, 820, 58, "#ffffff", -4)
    if t > d * 0.4:
        txt += pop("ticket #847", 760, 1080, 66, "#ff8fb1", 5)
    if t > d * 0.7:
        txt += pop("now serving: #3", 380, 1180, 58, "#ff3b5c", -3)
    return finish(B.frame(body + q + jak + DT.unemp_fg(t), txt, zoom=1.02 + 0.05 * t / d, zc=(700, 1400)), BAL, vig=0.2)

C_DY = 140
def sh_dream(t, d):           # dozes off in a plastic chair: dreams of being his OWN boss
    body = DT.unemployment_office(t, 4)
    ch = DT.plastic_chairs(1700, (220, 560, 900), t)
    sleeper = DT.role_npc("job", 900, 1760, 0.8, "meh", t)
    x = 330
    jak = W.jak_stand("smirk", x, 1790, 0.95, legs=[((-60, -50), (-80, 10)), ((60, -50), (80, 10))])
    z = "".join(pop("z", 470 + 40 * k, 1180 - 60 * k - 20 * math.sin(t * 4 + k), 44 + 10 * k, "#bfe3ff", -10) for k in range(3))
    cloud = f'<g transform="translate(0,{C_DY})">{R.cloud_svg((x, 1080))}</g>' + DT.ceo_dream_cloud(t, C_DY)
    return finish(B.frame(body + ch + sleeper + jak + DT.unemp_fg(t) + cloud, z + pop("my OWN boss...", 760, 1490, 62, "#39ff88", -4),
                          tint="rgba(10,10,40,0.15)"), BAL, vig=0.2)

def sh_apply(t, d):           # 2am at home: applied 1..100. rejected 100.
    body = E.tiny_room(night=True, t=t)
    mons = '<rect x="380" y="560" width="300" height="190" rx="10" fill="#2b2b35" stroke="#111" stroke-width="6"/>'
    k = t / d
    n_app = min(100, max(1, int(100 * (k / 0.55) ** 2))) if k < 0.55 else 100
    rej = 0 if k < 0.55 else min(100, int(100 * (k - 0.55) / 0.25))
    scr = "#39ff88" if rej == 0 else "#ff3b5c"
    mons += f'<rect x="396" y="576" width="268" height="158" fill="{scr}" opacity="0.9" stroke="#111" stroke-width="4"/>'
    body += '<rect x="330" y="740" width="440" height="40" fill="#5a4a3c" stroke="#111" stroke-width="5"/>' + mons
    jak = CH.jak_back(t * 3, 0.35, x=560, y=1240, sc=0.95)
    txt = pop(f"APPLIED: {n_app}", 540, 1500, 84, "#39ff88", -4)
    if rej:
        txt += pop(f"REJECTED: {rej}", 540, 1620, 84, "#ff3b5c", 4)
    if k > 0.82:
        txt += pop("\"entry level: 10 yrs exp.\"", 540, 1740, 44, "#ffe14d", -3)
    return finish(B.frame(body + jak + DT.studio_fg(t), txt, tint="rgba(10,10,40,0.35)", zoom=1.03 + 0.06 * k, zc=(560, 1000),
                          shake=(4 * math.sin(t * 60) if 0.55 < k < 0.8 else 0)), BAL, vig=0.3 + 0.2 * k)

def sh_notdone(t, d):         # under the goal board: I'M NOT DONE. (new note: BE YOUR OWN BOSS)
    s = board5(t, crossed=True, boss_note=t > d * 0.45) + candle_light(t)
    turn = t > d * 0.45
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("deadpan" if turn else "panic", 540, 1780, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = (pop("I'M NOT DONE.", 540, 1100, 100, "#ffffff", -3) + pop("(boss mode: loading)", 540, 1210, 52, "#39ff88", 3)) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1200)), BAL, vig=0.55)

def sh_cliff(t, d):           # cliffhanger: RENT DUE TONIGHT ...and 2 jobs just called back
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    k = min(1, t / 0.35)
    s += DT.phone_notif(540, 660, 0.55 + 0.35 * k, "Landlord - Gary", "rent. TONIGHT.", "or I change the locks.")
    if t > d * 0.3:
        k2 = min(1, (t - d * 0.3) / 0.35)
        s += DT.phone_notif(540, 940, 0.55 + 0.35 * k2, "2 MISSED CALLS", "night guard: start 10pm", "barista: start 5am")
    s += '<text x="540" y="1250" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">2 JOBS.</text>'
    s += '<text x="540" y="1355" text-anchor="middle" font-family="Arial Black" font-size="96" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">0 SLEEP?</text>'
    s += '<text x="540" y="1420" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">balance: $0.31</text>'
    return finish(B.frame(s, ""), BAL, ban=False, vig=0.5)

SHOTS = [(6, sh_open), (6, sh_walk), (7, sh_hr), (5, sh_hope), (2, sh_smile), (6, sh_reveal), (6, sh_boxwalk), (4, sh_rain),
         (6, sh_line), (6, sh_dream), (8, sh_apply), (3, R.sh_cry), (6, sh_notdone), (7, sh_cliff)]
# per shot: list of (start_fraction, gain, lowpass). ducks as HR's words build, swells at the severance, low + muffled while
# the envelope opens, SILENCE at the $5 gift card, low-pass walk/rain/line/dream/applications/tears, swell at I'M NOT DONE.
AUDIO = [[(0, 0.55, True)], [(0, 0.85, False)], [(0, 0.75, False), (0.5, 0.45, True)], [(0, 0.8, False), (0.4, 1.0, False)],
         [(0, 1.0, False)], [(0, 0.3, True), (0.6, 0.0, False)], [(0, 0.4, True)], [(0, 0.4, True)], [(0, 0.55, True)],
         [(0, 0.35, True)], [(0, 0.5, True), (0.55, 0.65, False)], [(0, 0.25, True)], [(0, 0.5, True), (0.45, 0.95, False)], [(0, 1.0, False)]]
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
        os.makedirs(f"{OUT}/../stills_laid", exist_ok=True)
        for i, (b, fn) in enumerate(SHOTS):
            dd = b * BEAT
            for u in ((dd * 0.85,) if len(sys.argv) < 3 else (dd * 0.3, dd * 0.85)):
                r = fn(u, dd)
                svg = r[1] if isinstance(r, tuple) else r
                open(f"{OUT}/../stills_laid/st_{i:02d}_{u:.2f}.svg", "w").write(svg)
    else:
        C.render_all()
