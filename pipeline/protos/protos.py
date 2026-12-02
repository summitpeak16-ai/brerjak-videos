"""Brerjak + girls body/face prototype sheets (bold-outline v11 style)."""
import sys, math
sys.path.insert(0, "/home/claude"); sys.path.insert(0, "/home/claude/short")
import sheet as SH
import anatomy as AN
import math

INK = "#141018"
SW = 6
FUR, FUR_SH = "#f4efe6", "#d5ccbc"
SKIN, SKIN_SH = "#ffd9c4", "#f2b9a0"

def _closed_catmull(pts):
    n = len(pts); d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + " Z"

def sym(profile, dx=0):
    """profile: [(y, halfwidth)] top->bottom -> symmetric smooth closed shape"""
    right = [(dx + w, y) for y, w in profile]
    left = [(dx - w, y) for y, w in reversed(profile)]
    return _closed_catmull(right + left)

def P(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def g(body, x, y, sc):
    return (f'<g transform="translate({x},{y}) scale({sc})" stroke="{INK}" stroke-width="{SW}" '
            f'stroke-linejoin="round" stroke-linecap="round">{body}</g>')

# ------------------------------------------------------------------ BRERJAK
def jak_head(face):
    return (f'<g transform="translate(0,-330) scale(0.56)" stroke-width="10">'
            + SH.EAR_L + SH.EAR_R_BENT + SH.HEAD + face + '</g>')

def face_smug():
    s = SH.cheeks()
    s += ('<path d="M-70 -40 C-55 -62 -20 -62 -8 -40 Z" fill="#fff"/><path d="M8 -40 C20 -62 55 -62 70 -40 Z" fill="#fff"/>'
          '<circle cx="-30" cy="-46" r="9" fill="#111" stroke="none"/><circle cx="46" cy="-46" r="9" fill="#111" stroke="none"/>'
          '<path d="M-74 -40 L-4 -40 M4 -40 L74 -40" stroke-width="9"/>'
          '<path d="M-74 -78 L-14 -70 M14 -72 L74 -84" stroke-width="8"/>'
          '<path d="M-44 70 C-10 84 30 78 58 52" fill="none" stroke-width="6"/>')
    return s + SH.TEETH

def face_wojak():
    s = SH.cheeks()
    s += ('<ellipse cx="-38" cy="-36" rx="22" ry="16" fill="#fff"/><ellipse cx="38" cy="-36" rx="22" ry="16" fill="#fff"/>'
          '<circle cx="-36" cy="-34" r="7" fill="#111" stroke="none"/><circle cx="36" cy="-34" r="7" fill="#111" stroke="none"/>'
          '<path d="M-62 -16 C-48 -8 -28 -8 -16 -16 M16 -16 C28 -8 48 -8 62 -16" fill="none" stroke="#8a7f9a" stroke-width="5"/>'
          '<path d="M-62 -64 L-16 -58 M16 -58 L62 -64" stroke-width="7"/>'
          '<path d="M-26 78 C-10 70 10 70 26 78" fill="none" stroke-width="6"/>')
    return s

def jak_slim():
    hood = "#7b8cff"
    legs = (P(AN.leg((-24, -120), (-26, -40), (-24, 40), thigh=22, knee_w=17, calf=17, ankle_w=15), "#3c4a8a")
            + P(AN.leg((24, -120), (26, -40), (24, 40), thigh=22, knee_w=17, calf=17, ankle_w=15), "#3c4a8a")
            + '<path d="M-58 36 C-58 22 -6 22 -6 36 L-4 58 L-60 58 Z" fill="#fff"/><path d="M6 36 C6 22 58 22 58 36 L60 58 L4 58 Z" fill="#fff"/>'
            + '<path d="M-60 50 L-4 50 M4 50 L60 50" stroke="#ff4fa0" stroke-width="5"/>')
    # lean V-taper: wider shoulders/chest, narrow waist
    torso = P(sym([(-272, 22), (-260, 70), (-236, 68), (-204, 58), (-170, 46), (-134, 46), (-110, 44)]), hood)
    torso += ('<path d="M-30 -262 C-26 -236 26 -236 30 -262" fill="none"/>'
              '<path d="M-10 -244 L-14 -206 M10 -244 L14 -206" stroke-width="4"/>'
              '<path d="M-40 -214 C-26 -204 -8 -206 -2 -214 M40 -214 C26 -204 8 -206 2 -214" fill="none" stroke="#5563d8" stroke-width="4"/>'
              '<path d="M-30 -152 L30 -152 L27 -124 L-27 -124 Z" fill="#6676ee"/>'
              '<text x="0" y="-168" font-family="Arial Black" font-size="21" text-anchor="middle" fill="#fff" stroke="none">HODL</text>')
    arms = ""
    for sx in (-1, 1):
        # sleeves pushed up to the elbow, toned fur forearms
        arms += P(AN.arm((sx*62, -248), (sx*80, -196), (sx*84, -166), w=(19, 19, 17, 16)), hood)
        arms += f'<path d="M{sx*66} -170 L{sx*102} -162" stroke-width="5"/>'
        arms += P(AN.limb([(sx*84, -168), (sx*88, -148), (sx*86, -122), (sx*80, -100)], [13, 15, 11, 9]), FUR)
        arms += f'<path d="M{sx*80} -150 C{sx*86} -140 {sx*90} -134 {sx*88} -126" fill="none" stroke-width="3.5"/>'
        arms += f'<circle cx="{sx*80}" cy="-92" r="15" fill="{FUR}"/>'
    return legs + torso + arms + jak_head(face_wojak())

def jak_chad():
    legs = (P(AN.leg((-26, -120), (-28, -40), (-26, 40), thigh=18, knee_w=13, calf=14, ankle_w=11), FUR)
            + P(AN.leg((26, -120), (28, -40), (26, 40), thigh=18, knee_w=13, calf=14, ankle_w=11), FUR)
            + P("M-52 -136 L52 -136 L60 -78 L8 -76 L0 -102 L-8 -76 L-60 -78 Z", "#ff4fa0")
            + '<ellipse cx="-30" cy="48" rx="28" ry="13" fill="#111"/><ellipse cx="30" cy="48" rx="28" ry="13" fill="#111"/>')
    arms_b = (P(AN.arm((-96, -246), (-128, -170), (-104, -104), w=(36, 34, 24, 20)), FUR)
              + P(AN.arm((96, -246), (128, -170), (104, -104), w=(36, 34, 24, 20)), FUR)
              + f'<circle cx="-102" cy="-94" r="24" fill="{FUR}"/><circle cx="102" cy="-94" r="24" fill="{FUR}"/>'
              '<path d="M-140 -200 C-130 -186 -118 -184 -110 -192 M140 -200 C130 -186 118 -184 110 -192" fill="none" stroke-width="4"/>')
    torso = P(sym([(-276, 24), (-262, 104), (-232, 100), (-196, 80), (-160, 56), (-130, 50)]), FUR)
    tank = P(sym([(-250, 46), (-232, 72), (-196, 70), (-160, 54), (-130, 51)]), "#1d1d24")
    tank += ('<path d="M-46 -250 L-60 -270 M46 -250 L60 -270" stroke-width="9"/>'
             '<path d="M-38 -212 C-20 -200 -4 -204 0 -214 C4 -204 20 -200 38 -212" fill="none" stroke="#555" stroke-width="4"/>'
             '<path d="M-36 -262 C-24 -228 24 -228 36 -262" fill="none" stroke="#f2c230" stroke-width="7"/>'
             '<circle cx="0" cy="-234" r="11" fill="#f2c230" stroke-width="4"/>')
    return legs + arms_b + torso + tank + jak_head(SH.face("smirk"))

def jak_boss():
    legs = (P(AN.leg((-30, -110), (-32, -30), (-30, 40), thigh=24, knee_w=19, calf=19, ankle_w=16), FUR)
            + P(AN.leg((30, -110), (32, -30), (30, 40), thigh=24, knee_w=19, calf=19, ankle_w=16), FUR)
            + '<path d="M-64 52 C-64 30 -2 30 -2 52 Z" fill="#b5122e"/><path d="M2 52 C2 30 64 30 64 52 Z" fill="#b5122e"/>')
    robe_back = P(sym([(-272, 30), (-258, 82), (-200, 96), (-140, 104), (-80, 100), (-20, 92)]), "#5b1a8c")
    belly = P(sym([(-250, 30), (-210, 66), (-160, 84), (-120, 82), (-86, 60), (-70, 30)]), "#fff")
    belly += '<path d="M-40 -186 C-30 -176 -18 -176 -10 -186" fill="none" stroke-width="4"/><circle cx="0" cy="-118" r="4" fill="#111"/>'
    lapels = ('<path d="M-30 -268 C-60 -220 -84 -150 -70 -20 L-96 -20 C-104 -120 -92 -220 -46 -268 Z" fill="#7a2ab8"/>'
              '<path d="M30 -268 C60 -220 84 -150 70 -20 L96 -20 C104 -120 92 -220 46 -268 Z" fill="#7a2ab8"/>'
              '<path d="M-80 -110 C-30 -96 30 -96 80 -110" fill="none" stroke="#f2c230" stroke-width="9"/>'
              '<path d="M-30 -262 C-20 -210 20 -210 30 -262" fill="none" stroke="#f2c230" stroke-width="8" stroke-dasharray="10 6"/>')
    cash = ('<g transform="translate(112,-118) rotate(-12)">' + "".join(
        f'<rect x="-14" y="-60" width="32" height="58" rx="4" fill="#8fe08a" stroke-width="4" transform="rotate({r})"/>' for r in (-28, -8, 12)) + '</g>')
    arms = (P(AN.arm((-86, -244), (-114, -170), (-94, -112), w=(22, 20, 18, 16)), "#5b1a8c") + f'<circle cx="-92" cy="-102" r="19" fill="{FUR}"/>'
            + P(AN.arm((86, -244), (114, -180), (112, -128), w=(22, 20, 18, 16)), "#5b1a8c") + cash + f'<circle cx="110" cy="-118" r="19" fill="{FUR}"/>')
    return legs + robe_back + belly + lapels + arms + jak_head(face_smug())

# ------------------------------------------------------------------ GIRLS
def girl_face(kind, cx=0, cy=-345):
    lips = {"bombshell": "#e0193f", "baddie": "#9c2b4f", "glam": "#ff5a8a"}[kind]
    if kind == "bombshell":       # big round eyes, heavy lashes, beauty mark
        eyes = "".join(
            f'<ellipse cx="{cx+s*15}" cy="{cy}" rx="10" ry="12" fill="#fff" stroke-width="3"/>'
            f'<circle cx="{cx+s*14}" cy="{cy+2}" r="6.5" fill="#2e7de0" stroke="none"/><circle cx="{cx+s*14}" cy="{cy+2}" r="3" fill="#111" stroke="none"/>'
            f'<circle cx="{cx+s*12}" cy="{cy-2}" r="2" fill="#fff" stroke="none"/>'
            f'<path d="M{cx+s*4} {cy-8} C{cx+s*10} {cy-16} {cx+s*22} {cy-16} {cx+s*28} {cy-6} L{cx+s*32} {cy-12}" fill="none" stroke-width="4"/>'
            f'<path d="M{cx+s*6} {cy-24} C{cx+s*14} {cy-29} {cx+s*22} {cy-28} {cx+s*28} {cy-22}" fill="none" stroke-width="3"/>' for s in (-1, 1))
        eyes += f'<circle cx="{cx+16}" cy="{cy+22}" r="2.2" fill="#111" stroke="none"/>'
        mouth = (f'<path d="M{cx-11} {cy+24} C{cx-5} {cy+19} {cx-1} {cy+21} {cx} {cy+22} C{cx+1} {cy+21} {cx+5} {cy+19} {cx+11} {cy+24} '
                 f'C{cx+6} {cy+33} {cx-6} {cy+33} {cx-11} {cy+24} Z" fill="{lips}" stroke-width="3"/>')
    elif kind == "baddie":        # sharp winged liner, half-lidded, glossy lips
        eyes = "".join(
            f'<path d="M{cx+s*5} {cy+2} C{cx+s*10} {cy-8} {cx+s*22} {cy-8} {cx+s*27} {cy} C{cx+s*20} {cy+6} {cx+s*10} {cy+6} {cx+s*5} {cy+2} Z" fill="#fff" stroke-width="3"/>'
            f'<circle cx="{cx+s*15}" cy="{cy}" r="5" fill="#5a3418" stroke="none"/>'
            f'<path d="M{cx+s*4} {cy-2} C{cx+s*12} {cy-8} {cx+s*22} {cy-8} {cx+s*28} {cy-1} L{cx+s*36} {cy-8}" fill="none" stroke-width="4.5"/>'
            f'<path d="M{cx+s*5} {cy-18} L{cx+s*28} {cy-20}" stroke-width="4"/>' for s in (-1, 1))
        mouth = (f'<path d="M{cx-12} {cy+23} C{cx-5} {cy+18} {cx+5} {cy+18} {cx+12} {cy+23} C{cx+6} {cy+34} {cx-6} {cy+34} {cx-12} {cy+23} Z" fill="{lips}" stroke-width="3"/>'
                 f'<path d="M{cx-3} {cy+28} L{cx+4} {cy+28}" stroke="#fff" stroke-width="2.5" opacity="0.8"/>')
    else:                         # glam: winking, cat eye
        eyes = (f'<path d="M{cx-26} {cy} C{cx-20} {cy+6} {cx-10} {cy+6} {cx-4} {cy}" fill="none" stroke-width="4.5"/>'
                f'<path d="M{cx-27} {cy+1} L{cx-33} {cy-4} M{cx-22} {cy+4} L{cx-26} {cy+9}" stroke-width="3"/>'
                f'<ellipse cx="{cx+15}" cy="{cy}" rx="10" ry="11" fill="#fff" stroke-width="3"/>'
                f'<circle cx="{cx+14}" cy="{cy+1}" r="6" fill="#2fae6a" stroke="none"/><circle cx="{cx+14}" cy="{cy+1}" r="2.6" fill="#111" stroke="none"/>'
                f'<path d="M{cx+4} {cy-8} C{cx+12} {cy-15} {cx+22} {cy-14} {cx+27} {cy-5} L{cx+35} {cy-12}" fill="none" stroke-width="4"/>'
                f'<path d="M{cx-26} {cy-18} L{cx-6} {cy-21} M{cx+6} {cy-23} L{cx+28} {cy-20}" stroke-width="3.5"/>')
        mouth = (f'<path d="M{cx-10} {cy+22} C{cx-4} {cy+18} {cx+6} {cy+17} {cx+13} {cy+20} C{cx+8} {cy+31} {cx-4} {cy+32} {cx-10} {cy+22} Z" fill="{lips}" stroke-width="3"/>')
    blush = (f'<ellipse cx="{cx-24}" cy="{cy+14}" rx="8" ry="5" fill="#ff8fa6" stroke="none" opacity="0.7"/>'
             f'<ellipse cx="{cx+24}" cy="{cy+14}" rx="8" ry="5" fill="#ff8fa6" stroke="none" opacity="0.7"/>')
    nose = f'<path d="M{cx+1} {cy+10} L{cx+4} {cy+14}" stroke-width="2.5"/>'
    return blush + eyes + nose + mouth

def hair_back(style, col):
    if style == "waves":
        return P(f"M-46 -380 C-90 -360 -84 -300 -96 -250 C-104 -210 -80 -190 -60 -196 C-50 -230 -40 -260 -34 -300 L34 -300 "
                 f"C40 -260 50 -230 60 -196 C80 -190 104 -210 96 -250 C84 -300 90 -360 46 -380 Z", col)
    if style == "long":
        return P("M-44 -384 C-70 -360 -66 -300 -70 -220 C-72 -170 -60 -150 -50 -150 L-36 -300 L36 -300 L50 -150 C60 -150 72 -170 70 -220 C66 -300 70 -360 44 -384 Z", col)
    return P("M-48 -380 C-70 -370 -66 -330 -60 -305 C-52 -296 -44 -300 -40 -310 L40 -310 C44 -300 52 -296 60 -305 C66 -330 70 -370 48 -380 Z", col)

def hair_front(style, col):
    if style == "waves":
        return P("M-40 -362 C-38 -398 38 -400 40 -362 C30 -376 10 -380 4 -366 C-6 -382 -28 -380 -40 -362 Z", col) + \
               P("M-40 -362 C-52 -340 -48 -318 -40 -300 C-36 -320 -34 -340 -30 -352 Z", col)
    if style == "long":
        return P("M-38 -352 C-40 -398 40 -400 38 -352 C24 -378 -6 -380 -8 -372 C-14 -366 -26 -364 -38 -352 Z", col)
    return P("M-40 -340 C-46 -398 46 -400 40 -340 C28 -362 -20 -366 -40 -340 Z", col)

def _arm(a, i):
    sx = -1 if i == 0 else 1
    (el, wr) = a[0], a[1]
    prop = a[2] if len(a) > 2 else ""
    return (P(AN.arm((sx * 42, -272), el, wr, w=(13, 11, 9, 8)), SKIN)
            + prop.replace("WX", str(wr[0])).replace("WY", str(wr[1]))
            + f'<circle cx="{wr[0]}" cy="{wr[1]}" r="10" fill="{SKIN}"/>')

def laugh_face(kind, cx=0, cy=-345):
    return (f'<ellipse cx="{cx-24}" cy="{cy+12}" rx="9" ry="6" fill="#ff7f9a" stroke="none" opacity="0.8"/>'
            f'<ellipse cx="{cx+24}" cy="{cy+12}" rx="9" ry="6" fill="#ff7f9a" stroke="none" opacity="0.8"/>'
            + "".join(f'<path d="M{cx+s*6} {cy+2} C{cx+s*10} {cy-8} {cx+s*20} {cy-8} {cx+s*25} {cy+2}" fill="none" stroke-width="4.5"/>'
                      f'<path d="M{cx+s*25} {cy+1} L{cx+s*31} {cy-4}" stroke-width="3"/>'
                      f'<path d="M{cx+s*6} {cy-16} C{cx+s*12} {cy-22} {cx+s*22} {cy-22} {cx+s*28} {cy-16}" fill="none" stroke-width="3.5"/>' for s in (-1, 1))
            + f'<path d="M{cx+1} {cy+10} L{cx+4} {cy+14}" stroke-width="2.5"/>'
            + f'<path d="M{cx-14} {cy+19} C{cx-6} {cy+16} {cx+6} {cy+16} {cx+14} {cy+19} C{cx+12} {cy+38} {cx-12} {cy+38} {cx-14} {cy+19} Z" fill="#7a1530" stroke-width="3"/>'
            + f'<path d="M{cx-11} {cy+21} L{cx+11} {cy+21} L{cx+9} {cy+26} L{cx-9} {cy+26} Z" fill="#fff" stroke="none"/>'
            + f'<path d="M{cx-6} {cy+33} C{cx-2} {cy+29} {cx+2} {cy+29} {cx+6} {cy+33}" fill="#ff6f8a" stroke="none"/>')

def meh_face(kind, cx=0, cy=-345):
    lips = {"bombshell": "#e0193f", "baddie": "#9c2b4f", "glam": "#ff5a8a"}[kind]
    return (f'<ellipse cx="{cx-24}" cy="{cy+14}" rx="8" ry="5" fill="#ff8fa6" stroke="none" opacity="0.6"/>'
            f'<ellipse cx="{cx+24}" cy="{cy+14}" rx="8" ry="5" fill="#ff8fa6" stroke="none" opacity="0.6"/>'
            + "".join(f'<path d="M{cx+s*5} {cy+1} C{cx+s*10} {cy+5} {cx+s*20} {cy+5} {cx+s*26} {cy+1} Z" fill="#fff" stroke-width="3"/>'
                      f'<circle cx="{cx+s*15}" cy="{cy+2}" r="3.5" fill="#3a2a22" stroke="none"/>'
                      f'<path d="M{cx+s*3} {cy} L{cx+s*30} {cy-2}" stroke-width="5"/>'
                      f'<path d="M{cx+s*6} {cy-14} L{cx+s*28} {cy-10}" stroke-width="3.5"/>' for s in (-1, 1))
            + f'<path d="M{cx+1} {cy+10} L{cx+4} {cy+14}" stroke-width="2.5"/>'
            + f'<path d="M{cx-9} {cy+25} C{cx-3} {cy+21} {cx+3} {cy+21} {cx+9} {cy+25} C{cx+3} {cy+28} {cx-3} {cy+28} {cx-9} {cy+25} Z" fill="{lips}" stroke-width="3"/>')

def girl(body, hair_style, hair, outfit, face, shoes, ear="#f2c230", short=0, pose=None):
    """body: 'hourglass' | 'thicc' | 'slimthick'"""
    if body == "hourglass":
        bust, waist, hip, thigh = 48, 22, 66, 32
    elif body == "thicc":
        bust, waist, hip, thigh = 44, 24, 80, 40
    else:
        bust, waist, hip, thigh = 40, 21, 58, 28
    hx = hip * 0.5
    pose = pose or {}
    LEGS = pose.get("legs", [((-20, -10), (-13, 70)), ((21, -10), (14, 70))])
    ARMS = pose.get("arms", [((-hip * 0.95 - 22, -206), (-hip * 0.95 + 2, -148)), ((bust + 10, -196), (hip + 14, -112))])
    leg_l = AN.leg((-hx, -120), LEGS[0][0], LEGS[0][1], thigh=thigh, knee_w=12, calf=15, ankle_w=6)
    leg_r = AN.leg((hx, -120), LEGS[1][0], LEGS[1][1], thigh=thigh, knee_w=12, calf=15, ankle_w=6)
    k = short
    prof = [(-302, 11), (-292, 26), (-280, 42), (-264, 38), (-240, bust * 0.95), (-222, bust), (-204, bust * 0.72),
            (-184 - k * 0.6, waist + 4), (-170 - k * 0.9, waist), (-150 - k, hip * 0.75), (-126 - k * 0.7, hip), (-100 - k * 0.3, hip * 0.92), (-86, hip * 0.6)]
    if outfit in ("crop_skirt", "red_dress"):
        prof[-1] = (-106, hip * 0.8)
    s = hair_back(hair_style, hair)
    s += "".join(_arm(ARMS[i], i) for i in pose.get("behind", []))
    for (kn, an), ld in zip(LEGS, (leg_l, leg_r)):
        s += P(ld, SKIN)
        ang = math.degrees(math.atan2(an[1] - kn[1], an[0] - kn[0])) - 90
        s += (f'<g transform="translate({an[0]},{an[1]}) rotate({ang:.1f})">'
              f'<path d="M-10 -8 C-12 6 -6 26 0 38 C6 26 12 6 10 -8 Z" fill="{shoes}"/>'
              f'<path d="M-9 -4 C-3 0 3 0 9 -4" fill="none" stroke-width="4"/></g>')
    s += P(sym(prof), SKIN)
    # outfit
    if outfit == "red_dress":
        dress = [(-236, bust * 0.98), (-222, bust + 2), (-204, bust * 0.74), (-184, waist + 5), (-170, waist + 1),
                 (-150, hip * 0.77), (-126, hip + 2), (-108, hip * 0.99), (-99, hip * 0.97), (-94, hip * 0.95)]
        s += P(sym(dress), "#e8173c")
        s += P(f"M{-bust} -238 C{-bust*0.6} -250 -6 -246 0 -232 C6 -246 {bust*0.6} -250 {bust} -238 L{bust} -232 L{-bust} -232 Z", "#e8173c", 'stroke="none"')
        s += (f'<path d="M{-bust} -236 C{-bust*0.6} -252 -6 -248 0 -230 C6 -248 {bust*0.6} -252 {bust} -236" fill="none"/>'
              '<path d="M0 -230 L0 -218" stroke-width="4"/>'
              f'<path d="M{-bust*0.55} -226 C{-bust*0.4} -232 {-bust*0.2} -232 -12 -226 M{bust*0.55} -226 C{bust*0.4} -232 {bust*0.2} -232 12 -226" fill="none" stroke="#ff8aa0" stroke-width="5"/>'
              f'<path d="M{hip*0.55} -97 L{hip*0.45} -118" stroke-width="4"/>')
    elif outfit == "crop_skirt":
        top = [(-240, bust * 0.97), (-222, bust + 2), (-204, bust * 0.75), (-196, bust * 0.62)]
        s += P(sym(top), "#141418")
        s += (f'<path d="M{-bust*0.9} -244 C-20 -232 20 -232 {bust*0.9} -244" fill="none"/>'
              '<path d="M0 -234 L0 -214" stroke-width="4"/>'
              f'<path d="M{-bust*0.6} -228 C{-bust*0.4} -234 {-bust*0.2} -234 -12 -228 M{bust*0.6} -228 C{bust*0.4} -234 {bust*0.2} -234 12 -228" fill="none" stroke="#5a5a6a" stroke-width="5"/>'
              f'<path d="M-30 -284 L{-bust*0.75} -238 M30 -284 L{bust*0.75} -238" stroke-width="4"/>')
        s += f'<circle cx="0" cy="{-176-k*0.9}" r="3" fill="{INK}" stroke="none"/>'
        skirt = [(-140, hip * 0.98), (-130, hip + 3), (-112, hip * 0.99), (-100, hip * 0.96), (-95, hip * 0.94)]
        s += P(sym(skirt), "#ff4fa0")
        s += P(f"M{-hip*0.99} -141 L{hip*0.99} -141 L{hip*1.01} -133 L{-hip*1.01} -133 Z", "#f2c230", 'stroke-width="4"')
    else:  # gown with slit
        gown = [(-238, bust * 0.98), (-222, bust + 2), (-204, bust * 0.74), (-184, waist + 5), (-170, waist + 1),
                (-150, hip * 0.77), (-126, hip + 2), (-90, hip * 0.9), (-20, hip * 0.62), (40, hip * 0.55), (70, hip * 0.7)]
        s += P(sym(gown), "#7d3cff")
        s += P(f"M{hip*0.34} -96 C{hip*0.22} -40 {hip*0.12} 20 {hip*0.1} 66 L{hip*0.5} 66 C{hip*0.5} 20 {hip*0.5} -40 {hip*0.34} -96 Z", SKIN)
        s += (f'<path d="M{-bust} -238 L{-bust*0.2} -214 L0 -228 L{bust*0.2} -214 L{bust} -238" fill="none" stroke-width="5"/>'
              f'<path d="M{-bust*0.6} -228 C{-bust*0.4} -234 {-bust*0.2} -232 -12 -224 M{bust*0.6} -228 C{bust*0.4} -234 {bust*0.2} -232 12 -224" fill="none" stroke="#b58aff" stroke-width="5"/>'
              '<path d="M-40 -170 C-10 -160 10 -160 40 -170" fill="none" stroke="#f2c230" stroke-width="6"/>')
    s += (f'<path d="M{-bust*0.98} -216 C{-bust*0.7} -200 -14 -200 -4 -214 M{bust*0.98} -216 C{bust*0.7} -200 14 -200 4 -214" fill="none" stroke-width="4" opacity="0.9"/>')
    # arms, one waving / hair-touch
    s += "".join(_arm(ARMS[i], i) for i in (0, 1) if i not in pose.get("behind", []))
    # neck + head
    s += P(sym([(-322, 9), (-300, 11), (-288, 13)]), SKIN)
    s += f'<ellipse cx="0" cy="-345" rx="34" ry="40" fill="{SKIN}"/>'
    s += f'<path d="M-24 -312 C-12 -304 12 -304 24 -312" fill="none" stroke="{SKIN_SH}" stroke-width="5"/>'
    md = pose.get("mood", "happy")
    s += girl_face(face) if md == "happy" else (laugh_face(face) if md == "laugh" else meh_face(face))
    s += hair_front(hair_style, hair)
    s += '<circle cx="-36" cy="-326" r="9" fill="none" stroke="EAR" stroke-width="4"/><circle cx="36" cy="-326" r="9" fill="none" stroke="EAR" stroke-width="4"/>'.replace("EAR", ear)
    return s + pose.get("top", "")

# ------------------------------------------------------------------ SHEETS
def label(x, y, big, small, col="#fff"):
    return (f'<text x="{x}" y="{y}" font-family="Arial Black, Arial" font-weight="900" font-size="40" text-anchor="middle" fill="{col}">{big}</text>'
            f'<text x="{x}" y="{y+34}" font-family="Arial" font-weight="bold" font-size="21" text-anchor="middle" fill="#c9bfff">{small}</text>')

def sheet(title, cells, fname, sc=1.42, y0=900):
    W, H = 1800, 1250
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         '<defs><radialGradient id="bg" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#3a1f6e"/><stop offset="1" stop-color="#150b2a"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<text x="900" text-anchor="middle" y="74" font-family="Arial Black, Arial" font-weight="900" font-size="52" fill="#fff">{title}</text>']
    for i, (svg, big, small, accent) in enumerate(cells):
        cx = 300 + i * 600
        o.append(f'<rect x="{cx-270}" y="110" width="540" height="1110" rx="30" fill="#ffffff" fill-opacity="0.06" stroke="{accent}" stroke-width="5"/>')
        o.append(f'<ellipse cx="{cx}" cy="1050" rx="170" ry="26" fill="#000" opacity="0.35"/>')
        o.append(g(svg, cx, y0, sc))
        o.append(label(cx, 1140, big, small))
    o.append('</svg>')
    open(fname, "w").write("".join(o))

if __name__ == "__main__":
    D = "/home/claude/short/protos"
    sheet("FINAL CAST", [
        (jak_slim(), "BRERJAK", "skinny degen, lean muscle", "#7b8cff"),
        (girl("hourglass", "waves", "#ffd34d", "red_dress", "bombshell", "#e8173c", ear="#111"), "THE BLONDE", "bombshell, black hoops", "#e8173c"),
        (girl("thicc", "long", "#2a1a14", "crop_skirt", "baddie", "#141418", short=10), "THE BRUNETTE", "baddie, shorter waist", "#ff4fa0"),
    ], f"{D}/final_cast.svg", sc=1.5, y0=925)
    