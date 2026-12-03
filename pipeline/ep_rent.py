"""Brerjak ep02 'Rent Day' - Act 1 (struggles & dreams only, no riches yet).
Landlord bangs the door -> hides under the blanket -> empty fridge, cereal with water, counts $3.17 -> daydream of the
penthouse (dream bubble) -> POP: eviction notice -> bus stop in the rain, supercar splashes him -> boss dumps unpaid
overtime -> ramen at his desk while coworkers eat sushi -> puts his last $3 into $CARROT: -90% -> tears -> night on the
mattress, dreams of the girls -> roach steals his last ramen."""
import os, sys, math, json, random
os.environ.update(YETI="1", PRO="1", LUMINOUS="1", NOTEXT="1")
sys.path.insert(0, "/home/claude/short"); sys.path.insert(0, "/home/claude/short/protos")
import build_part3 as B
import chars as CH
import protos as PR
import ep_wins as W
import ep_9to5 as E
import detail as DT

P, sface, INK = B.P, B.sface, "#111"
BEAT, FPS = 60 / 140, 24
OUT = os.environ.get("EP_OUT", "/home/claude/short/p3/frames_rent")
os.makedirs(OUT, exist_ok=True)
poly, box, pop = W.poly, W.box, E.pop
BANNER = "day in the life of a broke trader:"

def finish(svg, bal=None, col="#9aa3c7", up=False, ban=True, dream=None):
    extra = (E.hud(bal, col, up) if bal is not None else "") + (E.banner(BANNER) if ban else "")
    return svg[:svg.rindex("</svg>")] + extra + "</svg>"

# ---------- dream bubble (penthouse composited in by the assembler) ----------
CLOUD = [(560, 700, 230), (380, 760, 170), (740, 760, 170), (470, 560, 170), (660, 560, 170), (560, 860, 170)]
def cloud_svg(trail_to):
    s = "".join(f'<circle cx="{x}" cy="{y}" r="{r + 14}" fill="#ffffff" stroke="#111" stroke-width="8"/>' for x, y, r in CLOUD)
    s += "".join(f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="#ffffff"/>' for x, y, r in CLOUD)
    tx, ty = trail_to
    for k, rr in enumerate((40, 28, 18)):
        f = (k + 1) / 4
        s += f'<circle cx="{560 + (tx - 560) * f:.0f}" cy="{1000 + (ty - 1000) * f:.0f}" r="{rr}" fill="#ffffff" stroke="#111" stroke-width="6"/>'
    return s

# ---------- props ----------
def studio_door(t, bang=False, notice=False):
    j = 6 * math.sin(t * 70) if bang else 0
    s = (f'<g transform="translate({j:.1f},0)">' + poly([P(110, 0, 0), P(250, 0, 0), P(250, 0, 290), P(110, 0, 290)], "#6b4a33")
         + poly([P(128, 0, 20), P(232, 0, 20), P(232, 0, 270), P(128, 0, 270)], "#7d5a40")
         + f'<circle cx="{P(140, 0, 130)[0]:.0f}" cy="{P(140, 0, 130)[1]:.0f}" r="9" fill="#f2c230" stroke="#111" stroke-width="3"/></g>')
    if notice:
        s += poly([P(150, 0, 140), P(215, 0, 140), P(215, 0, 230), P(150, 0, 230)], "#f4f1ea")
        s += DT.lw_text(212, 205, "EVICTION", 15, "#c0392b") + DT.lw_text(212, 180, "NOTICE", 15, "#c0392b")
    if bang:
        x, y = P(180, 0, 300)
        s += pop("*BANG BANG*", x + 120, y + 300, 58, "#ffffff", -10) + pop("RENT!!!", x + 160, y + 380, 72, "#ff3b5c", 6)
        s += f'<path d="M{x - 90} {y + 120} l-30 -14 M{x - 96} {y + 170} l-36 0 M{x - 90} {y + 220} l-30 14" stroke="#111" stroke-width="7"/>'
    return s

def blanket_lump(t, shake=True):
    x, y = P(410, 215, 34)
    j = 5 * math.sin(t * 50) if shake else 0
    return (f'<g transform="translate({x + j:.0f},{y:.0f})" stroke="#111" stroke-width="6">'
            '<path d="M-40 -110 C-50 -200 -10 -220 -6 -140 Z" fill="#f4efe6"/><path d="M14 -116 C30 -210 60 -200 40 -130 Z" fill="#f4efe6"/>'
            '<path d="M-36 -128 C-40 -180 -18 -190 -16 -140 Z" fill="#f2a6b6" stroke="none"/>'
            '<path d="M-190 30 C-200 -80 -100 -150 0 -140 C120 -140 200 -80 190 30 C100 60 -100 60 -190 30 Z" fill="#5f6b8a"/>'
            '<path d="M-120 -40 C-60 -70 40 -70 120 -40 M-150 0 C-60 -20 60 -20 150 0" fill="none" stroke="#4a5470" stroke-width="5"/></g>'
            + CH.sweat(3, t, hx=x, hy=y - 80).replace("translate", "translate"))

def kitchen(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#8a8172"/>'
    for y in range(300, 1300, 70):                                     # tiles
        s += f'<path d="M-100 {y} L1200 {y}" stroke="#7a7264" stroke-width="3"/>'
    for x in range(-100, 1200, 70):
        s += f'<path d="M{x} 300 L{x} 1300" stroke="#7a7264" stroke-width="3"/>'
    s += DT.crack_lw(300, 600, 0)
    s += '<path d="M-100 1300 L1200 1300 L1200 2100 L-100 2100 Z" fill="#5c544a" stroke="#111" stroke-width="6"/>'
    for k in range(10):
        s += f'<path d="M{-100 + k * 140} 1300 L{-260 + k * 160} 2100" stroke="#4e473e" stroke-width="5"/>'
    # open, empty fridge (one sad egg, moldy cheese, light glowing)
    s += ('<g stroke="#111" stroke-width="8"><rect x="40" y="420" width="360" height="900" rx="20" fill="#e8e8e8"/>'
          '<rect x="70" y="450" width="300" height="840" fill="#fdfbe8"/>'
          '<path d="M70 700 L370 700 M70 950 L370 950" stroke-width="6"/>'
          '<path d="M400 430 L560 380 L560 1370 L400 1320 Z" fill="#dadada"/></g>'
          '<ellipse cx="220" cy="560" rx="160" ry="120" fill="#fffbd0" opacity="0.5"/>'
          '<ellipse cx="200" cy="676" rx="22" ry="28" fill="#ffffff" stroke="#111" stroke-width="5"/>'
          '<path d="M260 930 L330 930 L330 900 Z" fill="#e0c240" stroke="#111" stroke-width="5"/><circle cx="300" cy="920" r="6" fill="#6b8a3a"/>'
          '<text x="220" y="1200" text-anchor="middle" font-family="Arial Black" font-size="30" fill="#c0392b">EMPTY</text>')
    # counter with cereal + coins
    s += ('<g stroke="#111" stroke-width="7"><rect x="600" y="1080" width="560" height="60" fill="#c9b591"/>'
          '<rect x="620" y="1140" width="520" height="400" fill="#8a6a4a"/><path d="M880 1140 L880 1540" stroke-width="5"/></g>')
    s += ('<g stroke="#111" stroke-width="6"><path d="M700 1010 C700 1090 860 1090 860 1010 Z" fill="#f4f4f4"/>'
          '<ellipse cx="780" cy="1010" rx="80" ry="18" fill="#bfe3ff"/></g>'
          '<g stroke="#111" stroke-width="5"><rect x="660" y="840" width="90" height="170" rx="6" fill="#e0304a"/>'
          '<text x="705" y="935" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#fff" stroke="none">O\'s</text></g>'
          '<g stroke="#111" stroke-width="5"><rect x="900" y="900" width="70" height="110" rx="10" fill="#bfe3ff" opacity="0.8"/>'
          '<text x="935" y="970" text-anchor="middle" font-family="Arial Black" font-size="16" fill="#111" stroke="none">TAP</text></g>')
    return s

def coins(t, n=7):
    s = ""
    for k in range(n):
        x, y = 1000 + (k % 4) * 28 - 40, 1066 - (k // 4) * 10
        s += f'<ellipse cx="{x}" cy="{y}" rx="18" ry="8" fill="#e0b030" stroke="#111" stroke-width="3"/>'
    return s

def moth(t):
    x, y = 1000 + 120 * math.sin(t * 3), 880 - 140 * t
    w = 12 * math.sin(t * 40)
    return (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="3"><ellipse rx="8" ry="16" fill="#8a7a6a"/>'
            f'<path d="M0 -6 C-30 {-30 + w:.0f} -40 {10 + w:.0f} 0 6 Z M0 -6 C30 {-30 + w:.0f} 40 {10 + w:.0f} 0 6 Z" fill="#b5a58f"/></g>')

def bus_stop(t, splash_t=None):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#5d6673"/>'
    s += E.subway_bg(0).split('<rect x="-100" y="420"')[0] if False else ""
    for k in range(6):                                               # grey buildings + windows
        x = -80 + k * 210
        s += f'<rect x="{x}" y="{200 + (k % 3) * 60}" width="190" height="900" fill="#6e7683" stroke="#111" stroke-width="5"/>'
        for yy in range(260 + (k % 3) * 60, 1050, 70):
            for xx in range(x + 20, x + 170, 50):
                s += f'<rect x="{xx}" y="{yy}" width="30" height="40" fill="#8f9aa8" stroke="#111" stroke-width="3"/>'
    s += '<path d="M-100 1100 L1200 1100 L1200 1260 L-100 1260 Z" fill="#7d8591" stroke="#111" stroke-width="6"/>'   # sidewalk
    s += '<path d="M-100 1260 L1200 1260 L1200 2100 L-100 2100 Z" fill="#3a3f48" stroke="#111" stroke-width="6"/>'    # road
    for x in range(-60, 1200, 260):
        s += f'<rect x="{x}" y="1640" width="140" height="22" fill="#e8e8e8"/>'
    s += '<ellipse cx="560" cy="1330" rx="300" ry="40" fill="#4f6a8a" opacity="0.8"/>'                                  # puddle
    s += ('<g stroke="#111" stroke-width="7"><path d="M120 1100 L120 560" stroke-width="14"/><rect x="40" y="480" width="160" height="110" rx="14" fill="#2f6bff"/>'
          '<text x="120" y="548" text-anchor="middle" font-family="Arial Black" font-size="40" fill="#fff" stroke="none">BUS</text></g>')
    s += ('<g stroke="#111" stroke-width="7"><path d="M780 700 L1180 700 L1180 1100 L780 1100 Z" fill="#9fb4c8" opacity="0.5"/>'
          '<path d="M760 690 L1200 690" stroke-width="16"/><rect x="820" y="1000" width="320" height="30" fill="#6b4a33"/></g>')
    s += ('<g transform="translate(940,1000)" stroke="#111" stroke-width="5"><rect x="-120" y="-260" width="240" height="160" fill="#ffe14d"/>'
          '<text x="0" y="-200" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111" stroke="none">TIRED OF</text>'
          '<text x="0" y="-160" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#111" stroke="none">BEING BROKE?</text>'
          '<text x="0" y="-124" text-anchor="middle" font-family="Arial Black" font-size="18" fill="#c0392b" stroke="none">CALL 1-800-COPE</text></g>')
    for k, x in enumerate((300, 1000)):                               # grey NPCs with umbrellas
        s += (f'<g transform="translate({x},1100)" stroke="#111" stroke-width="6"><path d="M-60 0 L-50 -240 C-30 -290 30 -290 50 -240 L60 0 Z" fill="#7c838d"/>'
              '<circle cx="0" cy="-320" r="54" fill="#d9d9d9"/><path d="M-18 -330 L-6 -330 M6 -330 L18 -330 M-12 -300 L12 -300" stroke-width="5"/>'
              '<path d="M0 -380 L0 -270" stroke-width="5"/><path d="M-150 -380 C-120 -470 120 -470 150 -380 Z" fill="#2b2b35"/></g>')
    return s

def supercar(x, y):
    return (f'<g transform="translate({x:.0f},{y:.0f})" stroke="#111" stroke-width="7">'
            '<path d="M-330 40 L-300 -30 L-120 -70 L20 -130 L200 -120 L330 -40 L340 40 Z" fill="#b6ff3a"/>'
            '<path d="M-90 -70 L20 -118 L170 -110 L230 -64 Z" fill="#1d2a3a"/>'
            '<circle cx="-200" cy="40" r="60" fill="#2b2b35"/><circle cx="-200" cy="40" r="26" fill="#bfc6d0"/>'
            '<circle cx="210" cy="40" r="60" fill="#2b2b35"/><circle cx="210" cy="40" r="26" fill="#bfc6d0"/>'
            '<path d="M330 -30 L360 -30" stroke="#ffe14d" stroke-width="12"/></g>')

def splash(x, y, a):
    s = ""
    r = random.Random(4)
    for k in range(16):
        ang = math.radians(200 + k * 9)
        d = 80 + 420 * a
        s += f'<ellipse cx="{x + d * math.cos(ang) * r.uniform(0.6, 1.1):.0f}" cy="{y + d * math.sin(ang) * 0.9 + 300 * a * a:.0f}" rx="{20 + 10 * (k % 3)}" ry="12" fill="#4f6a8a" stroke="#111" stroke-width="3"/>'
    return s

def phone_rekt(t):
    k = min(1, t / 0.5)
    s = '<rect x="0" y="0" width="1080" height="1920" fill="#2a0c12"/>'
    s += ('<g stroke="#111" stroke-width="10"><rect x="190" y="300" width="700" height="1360" rx="80" fill="#111"/>'
          '<rect x="228" y="380" width="624" height="1200" rx="30" fill="#0b1020"/></g>')
    s += ('<text x="540" y="500" text-anchor="middle" font-family="Arial Black" font-size="72" fill="#ffffff">$CARROT</text>'
          f'<text x="540" y="590" text-anchor="middle" font-family="Arial Black" font-size="84" fill="#ff3b5c">-{int(90 * k)}%</text>')
    for i in range(9):
        h = 380 - 40 * i - (200 * k if i == 8 else 0)
        x = 270 + i * 64
        s += f'<rect x="{x}" y="{1450 - max(h, 30):.0f}" width="40" height="{max(h, 30):.0f}" fill="#ff3b5c" stroke="#111" stroke-width="4"/>'
    s += '<text x="540" y="1530" text-anchor="middle" font-family="Arial Black" font-size="34" fill="#9aa3c7">YOUR BALANCE: $0.31</text>'
    if k >= 1:
        s += pop("REKT", 540, 1040, 170, "#ff3b5c", -10)
    return s

def crying_close(t):
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#1a1d2e"/>'
    s += (f'<g transform="translate(540,1000) scale(3.4)" stroke="#111" stroke-width="9">' + PR.SH.EAR_L + PR.SH.EAR_R_BENT + PR.SH.HEAD + sface("panic") + '</g>')
    for side in (-1, 1):                                             # tear waterfalls
        x = 540 + side * 210
        for k in range(8):
            yy = 980 + ((t * 900 + k * 120) % 900)
            s += f'<path d="M{x + side * 10 * math.sin(k)} {yy:.0f} c-14 26 -14 44 0 46 c14 -2 14 -20 0 -46 Z" fill="#8ccbe6" stroke="#111" stroke-width="4"/>'
    return s

# ---------- shots ----------
def sh_landlord(t, d):        # hiding under the blanket while the landlord bangs
    body = E.tiny_room(t=t) + studio_door(t, bang=True) + blanket_lump(t)
    return finish(B.frame(body + DT.studio_fg(t), "", shake=4 * math.sin(t * 60), zoom=1.05, zc=(520, 960)), 3.17, "#ff3b5c")

def sh_peek(t, d):            # punch-in: eyes peeking out from the blanket
    s = '<rect x="-100" y="-100" width="1300" height="2200" fill="#2e2a3a"/>'
    s += ('<g stroke="#111" stroke-width="10"><path d="M-100 1300 C200 900 880 900 1180 1300 L1180 2100 L-100 2100 Z" fill="#5f6b8a"/>'
          '<path d="M100 1180 C300 1080 780 1080 980 1180" fill="none" stroke="#4a5470" stroke-width="8"/></g>')
    s += (f'<g transform="translate(540,1180) scale(3.0)" stroke="#111" stroke-width="9"><clipPath id="pk"><rect x="-200" y="-400" width="400" height="392"/></clipPath>'
          f'<g clip-path="url(#pk)">' + PR.SH.EAR_L + PR.SH.EAR_R_UP + PR.SH.HEAD + sface("alert") + '</g></g>')
    s += CH.sweat(6, t, hx=540, hy=900)
    return finish(B.frame(s, pop("*BANG BANG*", 540, 520, 80, "#ffffff", -6), shake=8 * math.sin(t * 80)), None, ban=False)

def sh_kitchen(t, d):         # empty fridge, cereal with tap water, counting $3.17, a moth flies out
    body = kitchen(t) + coins(t)
    jak = W.jak_stand("deadpan", 760, 1560, 1.15, arms=[((-90, -200), (-40, -160)), ((96, -210), (150, -180))])
    gag = moth(t) + pop("$3.17", 1000, 800, 64, "#ffe14d", -8)
    return finish(B.frame(body + jak + gag, ""), 3.17, "#ff3b5c")

def sh_daydream(t, d):        # daydreams of the penthouse (composited into the cloud)
    body = kitchen(t) + coins(t)
    jak = W.jak_stand("smirk", 760, 1560, 1.15, arms=[((-90, -200), (-40, -160)), ((96, -280), (60, -330))])
    return ("dream", finish(B.frame(body + jak + cloud_svg((700, 1180)), ""), 3.17, "#ff3b5c"), 7.3 + t)

def sh_eviction(t, d):        # POP - back to reality: eviction notice on the door
    body = E.tiny_room(t=t) + studio_door(t, notice=True)
    x, y = P(330, 160, 0)
    jak = W.jak_stand("panic", x, y, 0.95, arms=[((-110, -282), (-64, -356)), ((110, -282), (64, -356))], ears_up=True, paws_front=True)
    popt = pop("POP!", 560, 640, 120, "#ffffff", -12) if t < 0.5 else ""
    return finish(B.frame(body + jak + DT.studio_fg(t), popt, zoom=1.05, zc=(520, 960)), 3.17, "#ff3b5c")

def sh_bus(t, d):             # bus stop in the rain, a supercar splashes him
    body = bus_stop(t)
    hit = t > d * 0.45
    jak = W.jak_stand("panic" if hit else "deadpan", 560, 1110, 1.0, arms=[((-80, -196), (-80, -100)), ((80, -196), (86, -100))])
    if hit:
        jak += "".join(f'<path d="M{480 + k * 30} {700 + (k % 3) * 60 + (t * 300) % 80:.0f} c-8 14 -8 24 0 25 c8 -1 8 -11 0 -25 Z" fill="#4f6a8a" stroke="#111" stroke-width="2"/>' for k in range(6))
    cx = 1500 - 3200 * (t / d)
    car = supercar(cx, 1400)
    sp = splash(560, 1300, min(1, max(0, (t - d * 0.4) / 0.4))) if t > d * 0.4 else ""
    txt = pop("SPLASH!", 560, 560, 110, "#bfe3ff", -10) if hit else ""
    return finish(B.frame(body + jak + car + sp + W.rain(t), txt, tint="rgba(30,40,70,0.2)"), 3.17, "#ff3b5c")

def sh_overtime(t, d):        # boss dumps a tower of unpaid overtime
    body = E.office_room(t)
    jak = CH.jak_seated(sface("deadpan"), [((-96, -200), (-40, -120)), ((96, -200), (40, -120))], x=560, y=1180, sc=1.0)
    k = min(1, t / 0.5)
    tower = "".join(f'<rect x="{360 + 6 * math.sin(i)}" y="{1100 - i * 34 - (1 - k) * 900:.0f}" width="170" height="32" fill="#e8d9a8" stroke="#111" stroke-width="4"/>' for i in range(14))
    tower += f'<text x="445" y="{620 - (1 - k) * 900:.0f}" text-anchor="middle" font-family="Arial Black" font-size="26" fill="#c0392b">OVERTIME</text>'
    tower += f'<text x="445" y="{652 - (1 - k) * 900:.0f}" text-anchor="middle" font-family="Arial Black" font-size="22" fill="#111">(UNPAID)</text>'
    bossg = CH.wrap(E.boss("laugh"), 940, 1220, 0.78)
    return finish(B.frame(body + jak + E.desk_front(560, 1150) + tower + bossg + DT.office_fg(t), pop("THX CHAMP!", 880, 700, 60, "#ffffff", 6)), 3.17, "#ff3b5c")

def sh_ramen(t, d):           # ramen at his desk while the office eats sushi
    body = E.office_room(t)
    jak = CH.jak_seated(sface("deadpan"), [((-96, -200), (-30, -180)), ((96, -200), (40, -150))], x=560, y=1180, sc=1.0,
                        top='<g transform="translate(-10,-200)" stroke="#111" stroke-width="4"><path d="M-30 -40 L30 -40 L22 20 L-22 20 Z" fill="#f4f1ea"/>'
                            '<path d="M-30 -30 L30 -30" stroke="#c0392b" stroke-width="7"/><path d="M-8 -40 C-10 -80 4 -100 10 -130 M8 -40 C6 -80 20 -100 26 -130" fill="none" stroke-width="4"/></g>')
    sushi = ('<g transform="translate(900,980)" stroke="#111" stroke-width="5"><ellipse rx="160" ry="44" fill="#2b2b35"/>'
             + "".join(f'<g transform="translate({-110 + k * 55},-14)"><rect x="-20" y="-16" width="40" height="30" rx="8" fill="#ffffff"/><rect x="-20" y="-24" width="40" height="14" rx="6" fill="#ff8f6a"/></g>' for k in range(5))
             + '</g>')
    return finish(B.frame(body + jak + E.desk_front(560, 1150) + sushi + DT.office_fg(t), pop("SUSHI FRIDAY!", 860, 820, 56, "#ffffff", 6)), 3.17, "#ff3b5c")

def sh_rekt(t, d):
    return B.frame(phone_rekt(t), "")

def sh_cry(t, d):
    return B.frame(crying_close(t), "")

def sh_nightdream(t, d):      # night, on the mattress staring at LAMBO SOON - dreams of the girls
    body = E.tiny_room(night=True, t=t)
    x, y = 560, 1640
    legs = [((-60, -60), (-80, 40)), ((60, -60), (80, 40))]
    jak = W.jak_stand("smirk", x, y, 1.0, legs=legs, arms=[((-90, -170), (-70, -90)), ((90, -170), (70, -90))],
                      top='<g transform="translate(70,-120)" stroke="#111" stroke-width="4"><path d="M-30 -50 L30 -50 L22 0 L-22 0 Z" fill="#f4f1ea"/><path d="M-30 -40 L30 -40" stroke="#c0392b" stroke-width="7"/></g>')
    return ("dream", finish(B.frame(body + jak + DT.studio_fg(t) + cloud_svg((x, y - 420)), "", tint="rgba(10,10,40,0.35)", zoom=1.05, zc=(520, 960)), 0.31, "#ff3b5c"), 3.0 + t)

def sh_roach(t, d):           # asleep... a roach drags away his last ramen
    body = E.tiny_room(night=True, t=t) + blanket_lump(t, shake=False)
    zz = "".join(f'<text x="{560 + 30 * k}" y="{720 - 60 * k - (t * 40) % 40:.0f}" font-family="Arial Black" font-size="{40 + 10 * k}" fill="#ffffff" stroke="#111" stroke-width="4" paint-order="stroke">Z</text>' for k in range(3))
    rx = 200 + 600 * (t / d)
    cup = (f'<g transform="translate({rx + 40:.0f},1500)" stroke="#111" stroke-width="4"><path d="M-30 -50 L30 -50 L22 0 L-22 0 Z" fill="#f4f1ea"/>'
           '<path d="M-30 -40 L30 -40" stroke="#c0392b" stroke-width="7"/></g>')
    roach = DT.roach(rx - 10, 1500, 0).replace('rx="12" ry="7"', 'rx="26" ry="15"')
    txt = pop("...tomorrow.", 560, 1100, 70, "#ffffff", -4) if t > d * 0.55 else ""
    return finish(B.frame(body + zz + cup + roach, txt, tint="rgba(10,10,40,0.4)", zoom=1.05, zc=(520, 960)), 0.31, "#ff3b5c")

SHOTS = [(8, sh_landlord), (2, sh_peek), (7, sh_kitchen), (8, sh_daydream), (4, sh_eviction), (8, sh_bus), (8, sh_overtime),
         (5, sh_ramen), (3, sh_rekt), (3, sh_cry), (8, sh_nightdream), (9, sh_roach)]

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
            open(f"{OUT}/d{key}.svg", "w").write(B._render_frame(T))
            dreams[key] = 1
        else:
            svg = r
        open(f"{OUT}/s{key}.svg", "w").write(svg)
    json.dump({"plan": plan, "dreams": dreams, "cloud": CLOUD, "total": total}, open(f"{OUT}/plan.json", "w"))
    print("frames", n, "unique", len(set(plan)), "seconds", round(total, 2))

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
                X, Y, R = (x - 14) * sx, (y - 25) * sx, r * sx
                md.ellipse([X - R, Y - R, X + R, Y + R], fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(6))
            layer = Image.new("RGB", im.size, (255, 255, 255))
            cx, cy = int((560 - 14) * sx), int((690 - 25) * sx)
            layer.paste(dr, (cx - dr.width // 2, cy - dr.height // 2 - 40))
            tint = Image.new("RGB", im.size, (255, 200, 240))
            layer = Image.blend(layer, tint, 0.12)
            im = Image.composite(layer, im, mask)
        im.save(f"{OUT}/f{k:04d}.png")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "assemble":
        assemble()
    else:
        render_all()
