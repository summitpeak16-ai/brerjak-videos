"""Brerjak ep02 'Rent Day' v2 - emotional suspense + a season goal.
Goal board ($1,000,000 / mom's house) -> landlord knocks that get louder -> counting coins one by one -> dream ->
deadline eviction ('$1,200 BY FRIDAY') -> splash -> unpaid overtime -> thumb hovering over BUY (music ducks) ->
+12% HOPE (smile) -> freeze... flips red (music cuts to silence) -> tears -> under the goal board: 'I'M NOT DONE.' ->
cliffhanger '4 DAYS LEFT'."""
import os, sys, math, json
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import ep_rent as R
import detail as DT

P, sface, INK, pop = B.P, B.sface, "#111", E.pop
BEAT, FPS = 60 / 140, 24
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_rent2")
os.makedirs(OUT, exist_ok=True)
GOAL = 1_000_000

def goal_bar(bal):
    p = max(0.0, bal / GOAL)
    w = max(6, 560 * min(1, p * 400))            # visually exaggerated so tiny progress is visible
    return ('<g transform="translate(540,330)">'
            '<rect x="-300" y="-26" width="600" height="52" rx="26" fill="#0b0f22" fill-opacity="0.85" stroke="#111" stroke-width="5"/>'
            f'<rect x="-290" y="-16" width="{w:.0f}" height="32" rx="16" fill="#f2c230"/>'
            f'<text x="0" y="9" text-anchor="middle" font-family="Arial Black" font-size="24" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">GOAL $1,000,000 — {p * 100:.4f}%</text></g>')

def vignette(a):
    return (f'<defs><radialGradient id="vg" cx="50%" cy="50%" r="70%"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{a:.2f}"/></radialGradient></defs>'
            '<rect x="0" y="0" width="1080" height="1920" fill="url(#vg)"/>')

def finish(svg, bal=None, col="#ff3b5c", up=False, ban=True, vig=0.0):
    extra = vignette(vig) if vig > 0 else ""
    if bal is not None:
        extra += E.hud(bal, col, up) + goal_bar(bal)
    if ban:
        extra += E.banner(R.BANNER).replace('y="232"', 'y="372"').replace('y="286"', 'y="426"')
    return svg[:svg.rindex("</svg>")] + extra + "</svg>"

# ---------- the goal board ----------
def goal_board(t, crossed=0):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#4a4038"/>'
    s += DT.crack_lw(0, 0)  # (no-op placement, keeps style import warm)
    s += ('<g stroke="#111" stroke-width="10"><rect x="110" y="520" width="860" height="760" rx="14" fill="#b88a5a"/>'
          '<rect x="140" y="550" width="800" height="700" fill="#c99d6c" stroke-width="4"/></g>')
    for k in range(40):                                                    # cork dots
        s += f'<circle cx="{160 + (k * 97) % 760}" cy="{570 + (k * 53) % 660}" r="3" fill="#a07a4c"/>'
    def photo(x, y, rot, inner, cap):
        return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#111" stroke-width="5"><rect x="-130" y="-120" width="260" height="250" fill="#f4f1ea"/>'
                f'<rect x="-112" y="-104" width="224" height="170" fill="#8fd3ff"/>{inner}'
                f'<text x="0" y="104" text-anchor="middle" font-family="Comic Sans MS, Marker Felt, cursive" font-size="24" fill="#111" stroke="none">{cap}</text>'
                '<circle cx="0" cy="-112" r="10" fill="#e0304a"/></g>')
    house = ('<path d="M-70 60 L-70 -10 L0 -70 L70 -10 L70 60 Z" fill="#f4f1ea"/><path d="M-80 -6 L0 -80 L80 -6" fill="none" stroke-width="7"/>'
             '<rect x="-16" y="16" width="32" height="44" fill="#6b4a33"/><rect x="-54" y="0" width="26" height="22" fill="#ffe14d"/><rect x="28" y="0" width="26" height="22" fill="#ffe14d"/>')
    car = '<path d="M-100 40 L-90 10 L-30 0 L10 -30 L70 -28 L100 10 L104 40 Z" fill="#b6ff3a"/><circle cx="-56" cy="40" r="18" fill="#2b2b35"/><circle cx="64" cy="40" r="18" fill="#2b2b35"/>'
    tower = '<rect x="-30" y="-80" width="60" height="140" fill="#2b3a66"/>' + "".join(f'<rect x="{-22 + (k % 3) * 16}" y="{-70 + (k // 3) * 22}" width="8" height="12" fill="#ffd76a"/>' for k in range(15))
    s += photo(300, 760, -6, house, "MOM'S HOUSE") + photo(780, 760, 5, car, "SUPERCAR") + photo(540, 1060, -2, tower, "PENTHOUSE")
    s += ('<path d="M300 650 L540 950 L780 650" fill="none" stroke="#e0304a" stroke-width="4"/>'
          '<text x="540" y="640" text-anchor="middle" font-family="Comic Sans MS, Marker Felt, cursive" font-weight="bold" font-size="76" fill="#c0392b" '
          'stroke="#111" stroke-width="2" transform="rotate(-4 540 640)">$1,000,000</text>')
    # tally marks "DAY 1"
    s += '<text x="900" y="1220" text-anchor="end" font-family="Comic Sans MS, cursive" font-size="40" fill="#111">DAY 1</text>'
    return s

def candle_light(t):
    f = 0.85 + 0.15 * math.sin(t * 13)
    return (f'<ellipse cx="540" cy="1500" rx="520" ry="380" fill="#ffd76a" opacity="{0.16 * f:.2f}"/>'
            '<g stroke="#111" stroke-width="5"><rect x="510" y="1420" width="60" height="110" fill="#f4f1ea"/>'
            f'<path d="M540 1420 C520 {1390 - 10 * f:.0f} 540 {1360 - 14 * f:.0f} 552 1400 Z" fill="#ffb020"/></g>')

# ---------- phone suspense ----------
def phone_frame(inner, bg="#0b1020", outer="#1a1d2e"):
    return (f'<rect x="0" y="0" width="1080" height="1920" fill="{outer}"/>'
            '<g stroke="#111" stroke-width="10"><rect x="190" y="300" width="700" height="1360" rx="80" fill="#111"/>'
            f'<rect x="228" y="380" width="624" height="1200" rx="30" fill="{bg}"/></g>' + inner)

def candles(vals, col_fn):
    s = ""
    for i, h in enumerate(vals):
        x = 270 + i * 64
        s += f'<rect x="{x}" y="{1300 - h:.0f}" width="40" height="{max(h, 20):.0f}" fill="{col_fn(i)}" stroke="#111" stroke-width="4"/>'
    return s

def sh_hover(t, d):          # thumb trembling over BUY - all in?
    jit = 4 * math.sin(t * 60)
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             '<text x="540" y="580" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#9aa3c7">$0.0000042</text>'
             + candles([60, 80, 70, 90, 85, 100, 95, 110, 105], lambda i: "#39ff88" if i % 2 else "#ff3b5c")
             + '<g stroke="#111" stroke-width="8"><rect x="300" y="1380" width="480" height="140" rx="30" fill="#39ff88"/></g>'
             '<text x="540" y="1474" text-anchor="middle" font-family="Arial Black" font-size="78" fill="#111">BUY</text>'
             '<text x="540" y="1350" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#ffffff">AMOUNT: $3.17 (ALL IN)</text>')
    paw = (f'<g transform="translate({600 + jit:.0f},{1600 - 60 * min(1, t / d):.0f})" stroke="#111" stroke-width="8">'
           '<path d="M-80 400 L-60 40 C-60 -10 60 -10 60 40 L80 400 Z" fill="#7b8cff"/><ellipse cx="0" cy="20" rx="70" ry="60" fill="#f4efe6"/>'
           '<ellipse cx="-10" cy="-40" rx="22" ry="40" fill="#f4efe6"/></g>')
    sweat = CH.sweat(5, t, hx=820, hy=700)
    return B.frame(phone_frame(inner) + paw + sweat, pop("all in...?", 540, 260, 70, "#ffffff", -4), shake=2 * math.sin(t * 50))

def sh_hope(t, d):           # it PUMPS +12%... he smiles
    k = min(1, t / (d * 0.6))
    inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
             f'<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#39ff88">+{12 * k:.1f}%</text>'
             + candles([60, 80, 70, 90, 85, 100, 95, 110, 110 + 260 * k], lambda i: "#39ff88"))
    s = phone_frame(inner, outer="#0d2a17")
    s += pop("WE'RE SO BACK", 540, 1050, 92, "#39ff88", -8) if k >= 1 else ""
    return B.frame(s, "")

def sh_smile(t, d):          # punch-in: first smile of the episode (green on his shades)
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#0d2a17"/>'
    for k in range(22):
        a = k * math.pi / 11 + t
        s += f'<path d="M540 1000 L{540 + 1400 * math.cos(a):.0f} {1000 + 1400 * math.sin(a):.0f}" stroke="#39ff88" stroke-width="30" opacity="0.08"/>'
    s += f'<g transform="translate(540,1050) scale(3.3)" stroke="#111" stroke-width="9">' + PR.SH.EAR_L + PR.SH.EAR_R_UP + PR.SH.HEAD + sface("win") + '</g>'
    return B.frame(s, "")

def sh_flip(t, d):           # freeze... then it flips. red. silence.
    frozen = t < d * 0.45
    if frozen:
        inner = ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
                 '<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#39ff88">+12.0%</text>'
                 + candles([60, 80, 70, 90, 85, 100, 95, 110, 370], lambda i: "#39ff88")
                 + '<circle cx="540" cy="1450" r="46" fill="none" stroke="#9aa3c7" stroke-width="10" stroke-dasharray="80 220"/>'
                 '<text x="540" y="1540" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#9aa3c7">reconnecting...</text>')
        s = phone_frame(inner, outer="#141414")
        return B.frame(s, "", tint="rgba(0,0,0,0.25)")
    s = phone_frame(R.phone_rekt(1).split('</g>', 1)[1] if False else "", outer="#2a0c12")
    return B.frame(R.phone_rekt(min(1, (t - d * 0.45) / 0.3)), "", shake=10 * math.sin(t * 80))

def sh_notdone(t, d):        # under the goal board at night, crying -> determined
    s = goal_board(t) + candle_light(t)
    turn = t > d * 0.55
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    face = "deadpan" if turn else "panic"
    jak = W.jak_stand(face, 540, 1760, 1.05, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))])
    txt = pop("I'M NOT DONE.", 540, 1330, 96, "#ffffff", -3) if turn else ""
    return finish(B.frame(s + jak, txt, tint="rgba(10,10,40,0.35)", zoom=1.0 + 0.1 * t / d, zc=(540, 1100)), 0.31, vig=0.55)

def sh_goal_open(t, d):      # cold open: the goal board, DAY 1, slow push-in
    s = goal_board(t) + candle_light(t)
    jak = CH.jak_back(t, 0.0, x=540, y=1720, sc=1.05)
    return finish(B.frame(s + jak, pop("THE GOAL", 540, 1390, 110, "#f2c230", -4), zoom=1.0 + 0.12 * t / d, zc=(540, 900)), 3.17, vig=0.45)

def sh_landlord2(t, d):      # knocks get louder each beat
    n = min(3, int(t / (d / 3)) + 1)
    body = E.tiny_room(t=t) + R.studio_door(t, bang=False) + R.blanket_lump(t)
    x, y = P(180, 0, 300)
    sizes = [50, 78, 120]
    txt = "".join(pop("BANG" + ("!" * (k + 1)), x + 100 + 60 * k, y + 260 + 90 * k, sizes[k], "#ffffff" if k < 2 else "#ff3b5c", -10 + 8 * k) for k in range(n))
    if n == 3:
        txt += pop("RENT!!!", 700, 1250, 90, "#ff3b5c", 6)
    return finish(B.frame(body + DT.studio_fg(t), txt, shake=(2 + 4 * n) * math.sin(t * 60), zoom=1.05 + 0.04 * n, zc=(420, 900)), 3.17, vig=0.2 + 0.1 * n)

def sh_counting(t, d):       # counting coins one... by... one
    k = min(1, t / (d * 0.8))
    amt = [0.25, 0.50, 1.10, 1.85, 2.60, 3.17][min(5, int(k * 6))]
    body = R.kitchen(t) + R.coins(t, 1 + int(k * 6))
    jak = W.jak_stand("deadpan", 760, 1560, 1.15, arms=[((-90, -200), (-40, -160)), ((96, -210), (150, -180))])
    gag = (R.moth(t) if k >= 1 else "") + pop(f"${amt:.2f}", 1000, 800, 64, "#ffe14d", -8)
    return finish(B.frame(body + jak + gag, ""), amt)

def sh_deadline(t, d):       # the eviction notice: $1,200 BY FRIDAY
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#6b4a33"/>'
    for y in range(0, 2000, 140):
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#5a3e2b" stroke-width="6"/>'
    s += ('<g transform="translate(540,1000) rotate(-3)" stroke="#111" stroke-width="8"><rect x="-340" y="-440" width="680" height="880" fill="#f4f1ea"/>'
          '<text x="0" y="-320" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="72" fill="#c0392b" stroke="none">EVICTION</text>'
          '<text x="0" y="-240" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="56" fill="#c0392b" stroke="none">NOTICE</text>'
          '<text x="0" y="-80" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">Pay $1,200</text>'
          '<text x="0" y="0" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">by FRIDAY</text>'
          '<text x="0" y="80" text-anchor="middle" font-family="Georgia" font-size="44" fill="#111" stroke="none">or GET OUT.</text>'
          '<text x="0" y="300" text-anchor="middle" font-family="Comic Sans MS, cursive" font-size="34" fill="#111" stroke="none">- the landlord :)</text>'
          '<rect x="-60" y="-470" width="120" height="50" fill="#d8c49c" opacity="0.8"/></g>')
    return finish(B.frame(s, pop("POP!", 540, 470, 120, "#ffffff", -12) if t < 0.45 else "", zoom=1.0 + 0.15 * t / d, zc=(540, 960)), 3.17, vig=0.4)

def sh_cliff(t, d):          # cliffhanger
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#120c22"/>'
    a = (t * 3) % (2 * math.pi)
    s += ('<g transform="translate(540,900)" stroke="#111" stroke-width="12"><circle r="300" fill="#f4f1ea"/>'
          f'<path d="M0 0 L{200 * math.sin(a):.0f} {-200 * math.cos(a):.0f}" stroke-width="14"/><path d="M0 0 L0 -140" stroke-width="18"/>'
          '<circle r="20" fill="#111"/></g>')
    s += '<text x="540" y="1420" text-anchor="middle" font-family="Arial Black" font-size="120" fill="#ff3b5c" stroke="#111" stroke-width="10" paint-order="stroke">4 DAYS LEFT</text>'
    s += '<text x="540" y="1520" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#ffffff">until the rent is due...</text>'
    return finish(B.frame(s, ""), 0.31, ban=False, vig=0.5)

def _rfinish(svg, bal=None, col="#ff3b5c", up=False, ban=True, dream=None):
    return finish(svg, bal, col, up, ban)
R.finish = _rfinish

SHOTS = [(7, sh_goal_open), (7, sh_landlord2), (2, R.sh_peek), (7, sh_counting), (6, R.sh_daydream), (3, sh_deadline),
         (7, R.sh_bus), (7, R.sh_overtime), (4, sh_hover), (3, sh_hope), (2, sh_smile), (3, sh_flip), (3, R.sh_cry),
         (8, sh_notdone), (6, sh_cliff)]
# audio envelope per shot: (gain, lowpass?) - ducks into the trade, silence at the flip, swells back at "I'M NOT DONE."
AUDIO = [(0.55, True), (0.9, False), (0.9, False), (0.8, False), (0.8, False), (1.0, False), (0.9, False), (0.9, False),
         (0.35, True), (1.0, False), (1.0, False), (0.0, False), (0.25, True), (0.6, True), (1.0, False)]

def render_all():
    total = sum(b for b, _ in SHOTS) * BEAT
    n = int(round(total * FPS))
    bounds, acc = [], 0.0
    for i, (beats, _) in enumerate(SHOTS):
        bounds.append((acc, acc + beats * BEAT, i)); acc += beats * BEAT
    plan = []
    for k in range(n):
        t = k / FPS
        for a, b, i in bounds:
            if a <= t < b or (i == len(SHOTS) - 1 and t >= a):
                plan.append((i, round(math.floor((t - a) * 12) / 12, 4), round(b - a, 4))); break
    dreams = {}
    for (i, u, d) in sorted(set(plan)):
        r = SHOTS[i][1](u, d)
        key = f"{i:02d}_{u:07.4f}"
        if isinstance(r, tuple):
            _, svg, T = r
            # dream shots use ep_rent's finish (old HUD); add goal bar so it matches
            open(f"{OUT}/d{key}.svg", "w").write(B._render_frame(T))
            dreams[key] = 1
        else:
            svg = r
        open(f"{OUT}/s{key}.svg", "w").write(svg)
    json.dump({"plan": plan, "dreams": dreams, "cloud": R.CLOUD, "total": total, "bounds": bounds}, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(set(plan)), "seconds", round(total, 2))

def assemble():
    R.OUT = OUT
    R.assemble()

def audio(src, start, out):
    import numpy as np, wave
    d = json.load(open(f"{OUT}/plan.json"))
    w = wave.open(src); sr = w.getframerate()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    seg = a[int(start * sr): int((start + d["total"]) * sr)].copy()
    lp = seg.copy()
    k = 40
    ker = np.ones(k) / k
    for c in (0, 1):
        lp[:, c] = np.convolve(seg[:, c], ker, mode="same")
    gain = np.zeros(len(seg)); use_lp = np.zeros(len(seg))
    for (a0, b0, i) in d["bounds"]:
        g, l = AUDIO[i]
        gain[int(a0 * sr): int(b0 * sr)] = g
        use_lp[int(a0 * sr): int(b0 * sr)] = 1.0 if l else 0.0
    sm = int(0.08 * sr)                                   # smooth the envelope a little
    gain = np.convolve(gain, np.ones(sm) / sm, mode="same")
    use_lp = np.convolve(use_lp, np.ones(sm) / sm, mode="same")
    mix = seg * (1 - use_lp[:, None]) + lp * use_lp[:, None]
    mix *= gain[:, None]
    fo = int(0.8 * sr); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix = np.clip(mix / max(1e-6, np.abs(mix).max()) * 0.95, -1, 1)
    o = wave.open(out, "wb"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes((mix * 32767).astype(np.int16).tobytes()); o.close()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble()
    elif len(sys.argv) > 1 and sys.argv[1] == "audio":
        audio(sys.argv[2], float(sys.argv[3]), sys.argv[4])
    else:
        render_all()
