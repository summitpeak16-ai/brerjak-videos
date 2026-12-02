"""Final cast (from protos/final_cast) posed for the Part 3 animation."""
import sys, math
sys.path.insert(0, "/home/claude/short/protos")
import protos as PR

BL = dict(body="hourglass", hair_style="waves", hair="#ffd34d", outfit="red_dress", face="bombshell", shoes="#e8173c", ear="#111")
BR = dict(body="thicc", hair_style="long", hair="#2a1a14", outfit="crop_skirt", face="baddie", shoes="#141418", short=10)

PHONE = ('<g transform="translate(WX,WY) rotate(-12)"><rect x="-11" y="-40" width="22" height="36" rx="4" fill="#111"/>'
         '<rect x="-7" y="-36" width="14" height="26" fill="#3df0ff" stroke="none"/></g>')
CASH = ('<g transform="translate(WX,WY)">' + "".join(
    f'<rect x="-13" y="-56" width="28" height="52" rx="3" fill="#8fd18a" stroke-width="4" transform="rotate({r})"/>' for r in (-30, -10, 10, 30))
    + '</g>')

def wrap(svg, x, y, sc, rot=0, flip=False):
    sx = -sc if flip else sc
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sx:.3f},{sc:.3f})" stroke="{PR.INK}" stroke-width="6" '
            f'stroke-linejoin="round" stroke-linecap="round">{svg}</g>')

# ---- lounging on the bed (room shots) ----
def recline_blonde():
    pose = dict(legs=[((-18, -10), (-10, 72)), ((36, -34), (-12, 62))],
                arms=[((-74, -398), (-22, -392)), ((74, -238), (54, -300), PHONE)], behind=[0])
    return wrap(PR.girl(pose=pose, **BL), 388, 978, 0.82, rot=-32)

def recline_brunette():
    pose = dict(legs=[((-26, -12), (-22, 72)), ((58, -36), (34, 64))],
                arms=[((-86, -218), (-100, -150)), ((84, -300), (72, -382), CASH)], behind=[0])
    return wrap(PR.girl(pose=pose, **BR), 772, 948, 0.82, rot=-31)

# ---- dancing during the celebration ----
def dancer(x, y, blonde, t, phase, lean):
    w = t * 2 * math.pi / 0.5 + phase
    sway = 6 * math.sin(w)
    bob = -12 * abs(math.sin(w / 2))
    up = math.sin(w) > 0
    a1 = 18 * math.sin(w)
    pose = dict(
        legs=[((-24 - 6 * math.sin(w), -10), (-16, 72)), ((24 - 6 * math.sin(w), -12), (16, 72))],
        arms=[((-78, -318), (-70 - a1 * 0.4, -404 if up else -372)),
              ((78, -318), (70 + a1 * 0.4, -372 if up else -404), CASH)],
    )
    return wrap(PR.girl(pose=pose, **(BL if blonde else BR)), x, y - 74 + bob, 0.7, rot=lean + sway)

# ---- walking out, unimpressed (faces left) ----
def walker(x, y, blonde, t, phase, wave=False, phone=False, flip=True, mood="meh"):
    step = math.sin(t * 2 * math.pi / 0.55 + phase)
    bob = -8 * abs(step)
    k = 26 * step
    front = ((60, -230), (40, -170), PHONE) if phone else ((50, -220), (46, -152))
    if wave:
        wy = -404 + 12 * math.sin(t * 14)
        front = ((74, -324), (80, wy))
    pose = dict(legs=[((-20 + k * 0.6, -10), (-13 + k, 72)), ((20 - k * 0.6, -10), (13 - k, 72))],
                arms=[((-50, -206), (-46 - k * 0.5, -146)), front], mood=mood)
    return wrap(PR.girl(pose=pose, **(BL if blonde else BR)), x, y - 78 + bob, 0.74, flip=flip)

# ================= animated girls on the bed (keyframed) =================
def _R(rot, x, y):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return x * c - y * s, x * s + y * c

def _place(svg, hip, rot, sc):
    ox, oy = _R(rot, 0, -120)
    return wrap(svg, hip[0] - ox * sc, hip[1] - oy * sc, sc, rot=rot)

def _lerp(a, b, k):
    if isinstance(a, (int, float)):
        return a + (b - a) * k
    return type(a)(_lerp(x, y, k) for x, y in zip(a, b))

BLEG_R = [((-18, -10), (-10, 72)), ((36, -34), (-12, 62))]
BLEG_S = [((40, -74), (84, 8)), ((98, -66), (134, 14))]
RLEG_R = [((-26, -12), (-22, 72)), ((58, -36), (34, 64))]
RLEG_S = [((52, -80), (94, 2)), ((114, -72), (148, 8))]
PH2 = [((-58, -215), (-14, -252)), ((58, -215), (14, -252))]
HB, HR = (336, 895), (721, 864)          # reclining hip anchors
SB, SR = (352, 905), (602, 892)          # sitting hip anchors

def K(T, hip, rot, legs, arms, props=("", ""), behind=(), mood="happy"):
    return dict(T=T, hip=hip, rot=rot, legs=legs, arms=arms, props=props, behind=behind, mood=mood)

def _iso(u, v, h):
    return 640 + 1.2 * (-u + v), 470 + 0.72 * (u + v) - 1.2 * h

# both sit cross-legged ON the mattress (top face u 355..595, v 22..465, h 100)
_SB = _iso(505, 195, 100); SB = (_SB[0], _SB[1] - 22)
_SR = _iso(420, 300, 100); SR = (_SR[0], _SR[1] - 22)
XLEG = [((-84, -98), (24, -84)), ((84, -98), (-24, -80))]
STRETCH = [((48, -72), (126, -26)), ((112, -70), (186, -28))]
PHONE_L = [((-58, -215), (-14, -252)), ((58, -215), (14, -252))]        # phone held at chest
SHOW_R = [((-58, -215), (-30, -170)), ((86, -246), (146, -268))]        # blonde shows phone to the right
SHOW_L = [((-86, -246), (-146, -268)), ((58, -215), (30, -170))]        # brunette shows phone to the left
WHISPER = [((-66, -282), (-36, -324)), ((62, -210), (40, -160))]
LISTEN = [((-58, -215), (-30, -170)), ((60, -270), (16, -318))]
LAUGH_B = [((-50, -222), (-10, -190)), ((74, -186), (74, -112))]
LAUGH_R = [((-60, -270), (-14, -318)), ((60, -210), (40, -160))]
LOOK_IN = [((-58, -215), (-30, -170)), ((58, -215), (30, -170))]
SELFIE = [((-58, -215), (-20, -236)), ((84, -330), (112, -420))]
WAVEUP = [((-74, -324), (-84, -404)), ((60, -210), (40, -160))]
MEH = [((-58, -215), (-30, -170)), ((58, -215), (40, -160))]

BL_K = [
    K(0.0, SB, -2, XLEG, PHONE_L, ("", PHONE)),
    K(0.45, SB, -2, XLEG, PHONE_L, ("", PHONE)),
    K(0.85, SB, -4, STRETCH, [((-74, -324), (-60, -410)), ((74, -324), (60, -410))], mood="laugh"),
    K(1.15, SB, -2, STRETCH, PHONE_L, ("", PHONE)),
    K(1.5, SB, 16, STRETCH, LISTEN),
    K(2.5, SB, 16, STRETCH, LISTEN),
    K(2.8, SB, 6, STRETCH, LAUGH_B, mood="laugh"),
    K(3.7, SB, 6, STRETCH, LAUGH_B, mood="laugh"),
    K(4.1, SB, 8, STRETCH, SHOW_R, ("", PHONE)),
    K(5.0, SB, 8, STRETCH, SHOW_R, ("", PHONE)),
    K(5.3, SB, 5, STRETCH, LAUGH_B, mood="laugh"),
    K(6.0, SB, 5, STRETCH, LAUGH_B, mood="laugh"),
    K(6.4, SB, -2, STRETCH, PHONE_L, ("", PHONE)),
    K(7.2, SB, -2, STRETCH, PHONE_L, ("", PHONE)),
    K(13.1, SB, 4, STRETCH, SELFIE, ("", PHONE), mood="laugh"),
    K(15.4, SB, 4, STRETCH, SELFIE, ("", PHONE), mood="laugh"),
    K(15.75, SB, -2, STRETCH, MEH, ("", PHONE), mood="meh"),
]
BR_K = [
    K(0.0, SR, -10, XLEG, SHOW_L, (PHONE, "")),
    K(1.1, SR, -10, XLEG, SHOW_L, (PHONE, "")),
    K(1.5, SR, -24, XLEG, WHISPER),
    K(2.5, SR, -24, XLEG, WHISPER),
    K(2.8, SR, -6, XLEG, LAUGH_R, mood="laugh"),
    K(3.7, SR, -6, XLEG, LAUGH_R, mood="laugh"),
    K(4.1, SR, -14, XLEG, LOOK_IN),
    K(5.0, SR, -14, XLEG, LOOK_IN),
    K(5.3, SR, -6, XLEG, LAUGH_R, mood="laugh"),
    K(6.0, SR, -6, XLEG, LAUGH_R, mood="laugh"),
    K(6.4, SR, 0, XLEG, PHONE_L, ("", PHONE)),
    K(7.2, SR, 0, XLEG, PHONE_L, ("", PHONE)),
    K(13.1, SR, -14, XLEG, WAVEUP, mood="laugh"),
    K(15.4, SR, -14, XLEG, WAVEUP, mood="laugh"),
    K(15.75, SR, -2, XLEG, MEH, ("", PHONE), mood="meh"),
]

def _pose_at(kfs, T):
    if T <= kfs[0]["T"]:
        a = b = kfs[0]; k = 0
    elif T >= kfs[-1]["T"]:
        a = b = kfs[-1]; k = 0
    else:
        i = max(j for j in range(len(kfs)) if kfs[j]["T"] <= T)
        a, b = kfs[i], kfs[i + 1]
        k = (T - a["T"]) / (b["T"] - a["T"]); k = k * k * (3 - 2 * k)
    d = b if k > 0.5 else a
    return dict(hip=_lerp(a["hip"], b["hip"], k), rot=_lerp(a["rot"], b["rot"], k),
                legs=[_lerp(a["legs"][i], b["legs"][i], k) for i in (0, 1)],
                arms=[_lerp(a["arms"][i], b["arms"][i], k) for i in (0, 1)],
                props=d["props"], behind=d["behind"], mood=d["mood"])

def bed_girls(T):
    out = ""
    for kfs, cfg, ph in ((BL_K, BL, 0.0), (BR_K, BR, 1.3)):
        p = _pose_at(kfs, T)
        hip, rot = list(p["hip"]), p["rot"]
        hip[1] += 2.5 * math.sin(T * 3 + ph)                       # breathing
        arms = [list(map(list, a)) for a in p["arms"]]
        if p["mood"] == "laugh":
            hip[1] -= 5 * abs(math.sin(T * 13 + ph)); rot += 2 * math.sin(T * 13 + ph)
        if p["props"][1] == PHONE:                                  # thumb-scrolling
            arms[1][1][1] += 3 * math.sin(T * 9 + ph)
        if p["props"][0] == PHONE:
            arms[0][1][1] += 3 * math.sin(T * 7 + ph)
        if p["props"][1] == CASH:                                   # fanning
            arms[1][1][0] += 8 * math.sin(T * 10 + ph)
        arms = [tuple(map(tuple, a)) + ((p["props"][i],) if p["props"][i] else ()) for i, a in enumerate(arms)]
        pose = dict(legs=p["legs"], arms=arms, behind=list(p["behind"]), mood=p["mood"])
        out += _place(PR.girl(pose=pose, **cfg), hip, rot, 0.82)
    return out

# ================= full-body Brerjak (final cast: skinny degen) =================
HOODC, HOODD, JEANS = "#7b8cff", "#5f6fe6", "#3c4a8a"
def jak_full(face_svg, legs=None, arms=None, top="", behind_top=""):
    legs = legs or [((-26, -40), (-24, 40)), ((26, -40), (24, 40))]
    arms = arms or [((-80, -196), (-80, -100)), ((80, -196), (80, -100))]
    s = behind_top
    for (kn, an), hx in zip(legs, (-24, 24)):
        s += PR.P(PR.AN.leg((hx, -120), kn, an, thigh=22, knee_w=17, calf=17, ankle_w=15), JEANS)
        s += (f'<g transform="translate({an[0]:.1f},{an[1]:.1f})"><path d="M-28 -4 C-28 -18 26 -18 26 -4 L28 18 L-30 18 Z" fill="#fff"/>'
              f'<path d="M-30 10 L28 10" stroke="#ff4fa0" stroke-width="5"/></g>')
    s += PR.P(PR.sym([(-272, 22), (-260, 70), (-236, 68), (-204, 58), (-170, 46), (-134, 46), (-110, 44)]), HOODC)
    s += ('<path d="M-30 -262 C-26 -236 26 -236 30 -262" fill="none"/>'
          '<path d="M-10 -244 L-14 -206 M10 -244 L14 -206" stroke-width="4"/>'
          '<path d="M-40 -214 C-26 -204 -8 -206 -2 -214 M40 -214 C26 -204 8 -206 2 -214" fill="none" stroke="#5563d8" stroke-width="4"/>'
          '<path d="M-30 -152 L30 -152 L27 -124 L-27 -124 Z" fill="#6676ee"/>'
          '<text x="0" y="-168" font-family="Arial Black" font-size="21" text-anchor="middle" fill="#fff" stroke="none">HODL</text>')
    for (el, wr), sx in zip(arms, (-1, 1)):
        sh = (sx * 62, -248)
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
        s += PR.P(PR.AN.limb([sh, mid, el], [19, 18, 17]), HOODC)
        s += PR.P(PR.AN.limb([el, ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2), wr], [13, 14, 10]), PR.FUR)
        s += f'<circle cx="{wr[0]:.1f}" cy="{wr[1]:.1f}" r="15" fill="{PR.FUR}"/>'
    return s + PR.jak_head(face_svg) + top

def jak_wrap(svg, x, y, sc, rot=0):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({sc:.3f})" stroke="{PR.INK}" stroke-width="6" '
            f'stroke-linejoin="round" stroke-linecap="round">{svg}</g>')

# ================= seated Brerjak (same body everywhere) =================
SEAT_LEGS = [((-44, -74), (-46, 30)), ((44, -74), (46, 30))]

def jak_head2(face_svg, ears_up=False):
    S = PR.SH
    return (f'<g transform="translate(0,-330) scale(0.56)" stroke-width="10">'
            + S.EAR_L + (S.EAR_R_UP if ears_up else S.EAR_R_BENT) + S.HEAD + face_svg + '</g>')

def jak_body(face_svg, legs, arms, top="", ears_up=False, paws_front=False, under=""):
    s = under
    for (kn, an), hx in zip(legs, (-24, 24)):
        s += PR.P(PR.AN.leg((hx, -120), kn, an, thigh=22, knee_w=17, calf=17, ankle_w=15), JEANS)
        s += (f'<g transform="translate({an[0]:.1f},{an[1]:.1f})"><path d="M-28 -4 C-28 -18 26 -18 26 -4 L28 18 L-30 18 Z" fill="#fff"/>'
              f'<path d="M-30 10 L28 10" stroke="#ff4fa0" stroke-width="5"/></g>')
    s += PR.P(PR.sym([(-272, 22), (-260, 70), (-236, 68), (-204, 58), (-170, 46), (-134, 46), (-110, 44)]), HOODC)
    s += ('<path d="M-30 -262 C-26 -236 26 -236 30 -262" fill="none"/>'
          '<path d="M-10 -244 L-14 -206 M10 -244 L14 -206" stroke-width="4"/>'
          '<path d="M-40 -214 C-26 -204 -8 -206 -2 -214 M40 -214 C26 -204 8 -206 2 -214" fill="none" stroke="#5563d8" stroke-width="4"/>'
          '<path d="M-30 -152 L30 -152 L27 -124 L-27 -124 Z" fill="#6676ee"/>'
          '<text x="0" y="-168" font-family="Arial Black" font-size="21" text-anchor="middle" fill="#fff" stroke="none">HODL</text>')
    fore = ""
    for (el, wr), sx in zip(arms, (-1, 1)):
        sh = (sx * 62, -248)
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
        s += PR.P(PR.AN.limb([sh, mid, el], [19, 18, 17]), HOODC)
        f = (PR.P(PR.AN.limb([el, ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2), wr], [13, 14, 10]), PR.FUR)
             + f'<circle cx="{wr[0]:.1f}" cy="{wr[1]:.1f}" r="15" fill="{PR.FUR}"/>')
        if paws_front:
            s += PR.P(PR.AN.limb([sh, mid, el], [19, 18, 17]), HOODC)
            fore += f
        else:
            s += f
    return s + jak_head2(face_svg, ears_up) + fore + top

def chair_svg(x, y, sc=1.05):
    k = sc
    return (f'<g stroke="{PR.INK}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M{x-20*k} {y-60*k} L{x+20*k} {y-60*k} L{x+16*k} {y+30*k} L{x-16*k} {y+30*k} Z" fill="#1d1d24"/>'
            f'<path d="M{x-120*k} {y+52*k} L{x+120*k} {y+52*k} M{x-70*k} {y+62*k} L{x+70*k} {y+42*k}" stroke-width="10"/>'
            f'<rect x="{x-118*k}" y="{y-470*k}" width="{236*k}" height="{360*k}" rx="{46*k}" fill="#26262e"/>'
            f'<path d="M{x-40*k} {y-450*k} L{x-40*k} {y-130*k} M{x+40*k} {y-450*k} L{x+40*k} {y-130*k}" stroke="#b06bff" stroke-width="12"/>'
            f'<ellipse cx="{x}" cy="{y-110*k}" rx="{124*k}" ry="{34*k}" fill="#2e2e38"/></g>')

def cash_local(x, y, rot=0, sc=1.5):
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({sc})" stroke-width="3">'
            + "".join(f'<rect x="-13" y="-56" width="28" height="52" rx="3" fill="#8fd18a" transform="rotate({r})"/>' for r in (-30, -10, 10, 30))
            + '</g>')

PHONE_J = ('<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f})"><rect x="-16" y="-30" width="32" height="56" rx="6" fill="#111"/>'
           '<rect x="-11" y="-24" width="22" height="40" fill="{c}" stroke="none"/></g>')

def jak_seated(face_svg, arms, x=742, y=866, sc=1.05, rot=0, top="", ears_up=False, paws_front=False, chair=True, legs=None):
    body = jak_body(face_svg, legs or SEAT_LEGS, arms, top=top, ears_up=ears_up, paws_front=paws_front)
    return (chair_svg(x, y, sc) if chair else "") + jak_wrap(body, x, y, sc, rot)

def sweat(n, t, hx=0, hy=-330):
    s = ""
    spots = [(-70, -380), (74, -370), (-84, -330), (86, -320), (-60, -300), (66, -296)]
    for k in range(min(n, len(spots))):
        ph = (t * 1.6 + k * 0.37) % 1.0
        x, y = spots[k]
        s += (f'<path d="M{hx + x:.0f} {hy - (-330 - y) + 40 * ph:.0f} c-7 12 -7 20 0 21 c7 -1 7 -9 0 -21 Z" '
              f'fill="#9fe0ff" stroke-width="3" opacity="{1 - 0.6 * ph:.2f}"/>')
    return s


# ================= girls standing after the celebration =================
STAND_PHONE = [((-58, -215), (-14, -252)), ((58, -215), (14, -252))]
STAND_MEH = [((-64, -206), (-60, -148)), ((60, -230), (8, -214))]     # one hand on hip, arm across
def standing(x, y, blonde, T, mode, lean=0):
    ph = 0.0 if blonde else 1.3
    if mode == "phone":
        arms = [STAND_PHONE[0], STAND_PHONE[1] + (PHONE,)]
        arms = [arms[0], ((58, -215), (14, -252 + 3 * math.sin(T * 9 + ph)), PHONE)]
        mood = "happy"
    else:
        arms = STAND_MEH
        mood = "meh"
    sway = 2 * math.sin(T * 2.2 + ph)
    pose = dict(arms=arms, mood=mood)
    return wrap(PR.girl(pose=pose, **(BL if blonde else BR)), x, y - 74 + 1.5 * math.sin(T * 3 + ph), 0.7, rot=lean + sway)

# ================= Brerjak from behind, checking the monitor =================
def jak_back(T, p, x=742, y=866, sc=1.05, bang=None):
    """p: panic level 0..1 while he watches the chart"""
    S = PR.SH
    jit = (1 + 5 * p) * math.sin(T * 47)
    arms = ""
    ARMS = (((-62, -248), (-128, -214), (-156, -262)), ((62, -248), (40, -232), (-58, -280)))
    if bang is not None:                       # fists up ... SLAM on the desk
        if bang < 0.6:
            u = math.sin(bang / 0.6 * math.pi / 2)
        elif bang < 0.74:
            u = 1 - (bang - 0.6) / 0.14
        else:
            u = 0.0
        lw = (-176 + 26 * u, -312 - 160 * u); rw = (-96 + 30 * u, -326 - 160 * u)
        ARMS = (((-62, -248), (-150 + 20 * u, -270 - 90 * u), lw), ((62, -248), (-10 + 20 * u, -300 - 90 * u), rw))
    for (sh, el, wr) in ARMS:
        mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
        arms += PR.P(PR.AN.limb([sh, mid, el], [19, 18, 17]), HOODC)
        arms += PR.P(PR.AN.limb([el, ((el[0] + wr[0]) / 2, (el[1] + wr[1]) / 2), wr], [13, 14, 10]), PR.FUR)
        arms += f'<circle cx="{wr[0]:.1f}" cy="{wr[1] + (0 if bang is not None else 2 * math.sin(T * 20)):.1f}" r="{19 if bang is not None else 15}" fill="{PR.FUR}"/>'
    torso = PR.P(PR.sym([(-272, 22), (-260, 70), (-236, 68), (-204, 58), (-170, 46), (-134, 46), (-110, 44)]), HOODC)
    hood = '<path d="M-52 -262 C-50 -226 50 -226 52 -262 C30 -250 -30 -250 -52 -262 Z" fill="#6676ee"/>'
    ears = S.EAR_L + (S.EAR_R_UP if p < 0.5 else S.EAR_R_BENT)
    head = (f'<g transform="translate(0,-330) scale(0.56)" stroke-width="10">{ears}{S.HEAD}'
            '<path d="M-60 40 C-30 70 30 70 60 40" fill="none" stroke="#d5ccbc" stroke-width="10"/></g>')
    marks = ""
    if p > 0.55:
        marks = '<path d="M-110 -470 L-130 -500 M110 -470 L130 -500 M0 -520 L0 -555" stroke="#ff3b5c" stroke-width="9"/>'
    body = torso + hood + arms + head + sweat(int(6 * p), T) + marks
    k = sc
    chair = (f'<g stroke="{PR.INK}" stroke-width="6" stroke-linejoin="round">'
             f'<path d="M{x-20*k} {y-60*k} L{x+20*k} {y-60*k} L{x+16*k} {y+30*k} L{x-16*k} {y+30*k} Z" fill="#1d1d24"/>'
             f'<path d="M{x-120*k} {y+52*k} L{x+120*k} {y+52*k} M{x-70*k} {y+62*k} L{x+70*k} {y+42*k}" stroke-width="10"/>'
             f'<ellipse cx="{x}" cy="{y-110*k}" rx="{124*k}" ry="{34*k}" fill="#2e2e38"/>'
             f'<rect x="{x-118*k}" y="{y-300*k}" width="{236*k}" height="{210*k}" rx="{40*k}" fill="#26262e"/>'
             f'<path d="M{x-40*k} {y-282*k} L{x-40*k} {y-110*k} M{x+40*k} {y-282*k} L{x+40*k} {y-110*k}" stroke="#b06bff" stroke-width="12"/></g>')
    return jak_wrap(body, x + jit, y, sc, rot=-8) + chair


def bang_fx(cyc, seed, x=596, y=548):
    """impact burst + flying keycaps on the desk when the fists land"""
    if not (0.72 <= cyc < 1.0):
        return ""
    a = (cyc - 0.72) / 0.28
    s = f'<g stroke="{PR.INK}" stroke-width="5" stroke-linecap="round">'
    for k in range(8):
        ang = math.radians(k * 45 + 10)
        r0, r1 = 30 + 40 * a, 60 + 70 * a
        s += (f'<path d="M{x + r0 * math.cos(ang):.0f} {y + r0 * math.sin(ang) * 0.7:.0f} L{x + r1 * math.cos(ang):.0f} {y + r1 * math.sin(ang) * 0.7:.0f}" '
              f'stroke="#ffe14d" stroke-width="9" opacity="{1 - a:.2f}"/>')
    for k in range(4):
        dx = (-1 if k % 2 else 1) * (30 + 25 * k) * a + 7 * seed % 11
        dy = -120 * a + 160 * a * a - 10 * k
        s += (f'<rect x="{x + dx - 9:.0f}" y="{y + dy - 9:.0f}" width="18" height="18" rx="3" fill="#e8ecff" '
              f'transform="rotate({(k * 70 + 400 * a):.0f} {x + dx:.0f} {y + dy:.0f})" stroke-width="3"/>')
    s += (f'<text x="{x - 150}" y="{y - 70 - 20 * a:.0f}" font-family="Arial Black, Arial" font-weight="900" font-size="{54 + 16 * a:.0f}" '
          f'fill="#ffe14d" stroke-width="5" paint-order="stroke" opacity="{1 - a * 0.7:.2f}" transform="rotate(-12 {x - 150} {y - 70})">BANG!</text>')
    return s + "</g>"

# ================= props: tequila bottle, girl hitting the bong =================
def tequila(x, y, sc=1.0, rot=0, level=0.7):
    lv = -8 - 92 * level
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({sc})" stroke="#111" stroke-width="4" stroke-linejoin="round">'
            '<path d="M-30 0 L-30 -88 C-30 -100 -20 -104 -12 -106 L-12 -122 L12 -122 L12 -106 C20 -104 30 -100 30 -88 L30 0 Z" fill="#fdf3e0" fill-opacity="0.6"/>'
            f'<path d="M-28 -2 L-28 {lv:.0f} L28 {lv:.0f} L28 -2 Z" fill="#e8a33c" stroke="none"/>'
            '<path d="M-30 0 L-30 -88 C-30 -100 -20 -104 -12 -106 L-12 -122 L12 -122 L12 -106 C20 -104 30 -100 30 -88 L30 0 Z" fill="none"/>'
            '<rect x="-17" y="-148" width="34" height="28" rx="6" fill="#8a5a2b"/>'
            '<rect x="-22" y="-70" width="44" height="40" rx="4" fill="#f6eed8"/>'
            '<text x="0" y="-52" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="11" fill="#7a5a2a" stroke="none">TEQUILA</text>'
            '<text x="0" y="-38" text-anchor="middle" font-family="Georgia, serif" font-size="10" fill="#7a5a2a" stroke="none">AÑEJO</text>'
            '<path d="M-22 -96 L-22 -10" stroke="#ffffff" stroke-width="5" opacity="0.6"/></g>')

BED_BOTTLE = _iso(560, 250, 100)
_old_bed_girls = bed_girls
def bed_girls(T):
    bx, by = BED_BOTTLE
    return tequila(bx, by, 0.8, 0, 0.55) + _old_bed_girls(T)

def bong_girl(x, y, t, blonde, bong_fn, phase):
    """phase 'hit' (bong at her lips, bubbling) or 'exhale' (bong lowered, laughing)"""
    if phase == "hit":
        arms = [((-50, -258), (-16, -282)), ((52, -236), (18, -250))]
        top = bong_fn(2, -206, 1.0, 0, True, t)
        mood = "meh"
    else:
        arms = [((-64, -206), (-60, -148)), ((70, -220), (84, -170))]
        top = bong_fn(86, -110, 0.9, 8, False, t)
        mood = "laugh"
    pose = dict(arms=arms, mood=mood, top=top)
    return wrap(PR.girl(pose=pose, **(BL if blonde else BR)), x, y - 74, 0.7, rot=2 * math.sin(t * 3))
