"""Money Shorts (Mr Yenom-style) shared library.
Look: mint background, white sticker stick figure (black outline + white glow) on the left holding one flat
emoji-like item, big green outlined amount, a white timer/label pill, white outlined caption, title only in the first ~2.5 s.
Voice: Kokoro TTS (free, local; NOT ElevenLabs), no music. Each scene lasts as long as its narration line + 0.45 s.
Add new item drawings here (functions returning SVG drawn around (0,0))."""
import os, math, json, wave, subprocess, shutil
BG = "#cfe3df"
def fig(x=230, y=900, sc=1.0):
    p = ("M0 -330 L0 -150 M0 -300 L-70 -230 L-110 -150 M0 -300 L80 -240 L140 -190 "
         "M0 -150 L-40 -20 L-50 90 M0 -150 L40 -20 L60 90 M-50 90 L-90 100 M60 90 L100 100")
    g = f'<g transform="translate({x},{y}) scale({sc})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    g += f'<path d="{p}" stroke="#ffffff" stroke-width="70" opacity="0.85"/><circle cx="0" cy="-390" r="80" fill="#fff" stroke="#fff" stroke-width="40"/>'
    g += f'<path d="{p}" stroke="#f4f4f4" stroke-width="40"/><path d="{p}" stroke="#111" stroke-width="40" opacity="0"/>'
    # outlined limbs: black outer, light inner
    g += f'<path d="{p}" stroke="#111" stroke-width="34"/><path d="{p}" stroke="#efefef" stroke-width="22"/>'
    g += '<circle cx="0" cy="-390" r="62" fill="#efefef" stroke="#111" stroke-width="9"/></g>'
    return g
def txt(s, x, y, size, fill, sw=10):
    return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial Black" font-size="{size}" fill="{fill}" '
            f'stroke="#111" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke">{s}</text>')
# ---- items (flat, emoji-like) drawn around (0,0) ----
def lolly():
    return ('<g stroke="#111" stroke-width="6"><path d="M0 40 L0 170" stroke="#f4f1ea" stroke-width="14"/><path d="M0 40 L0 170" stroke="#111" stroke-width="3"/>'
            '<circle r="70" fill="#ff5fa0"/><path d="M-50 -10 C-30 -60 40 -50 30 0 C20 40 -30 30 -20 0" fill="none" stroke="#ffd0e4" stroke-width="12"/></g>')
def pizza():
    return ('<g stroke="#111" stroke-width="6"><path d="M-90 -70 L90 -70 L0 120 Z" fill="#f2c25a"/><path d="M-100 -80 L100 -80 L92 -56 L-92 -56 Z" fill="#c98a3a"/>'
            '<circle cx="-30" cy="-30" r="16" fill="#d8402a"/><circle cx="25" cy="-20" r="16" fill="#d8402a"/><circle cx="0" cy="30" r="14" fill="#d8402a"/></g>')
def pc():
    return ('<g stroke="#111" stroke-width="7"><rect x="-150" y="-120" width="230" height="160" rx="10" fill="#2b2b35"/><rect x="-136" y="-106" width="202" height="132" fill="#4fc3ff"/>'
            '<path d="M-60 40 L-30 40 L-24 80 L-66 80 Z" fill="#555"/><rect x="100" y="-140" width="80" height="220" rx="8" fill="#2b2b35"/>'
            '<circle cx="140" cy="-90" r="18" fill="#ff4fa0"/><circle cx="140" cy="-30" r="18" fill="#39ff88"/><circle cx="140" cy="30" r="18" fill="#4fc3ff"/></g>')
def car():
    return ('<g stroke="#111" stroke-width="8"><path d="M-200 40 L-190 -10 L-110 -30 L-60 -90 L80 -90 L140 -30 L200 -16 L210 40 Z" fill="#e8463a"/>'
            '<path d="M-50 -76 L60 -76 L110 -34 L-90 -34 Z" fill="#bfe3ff"/><path d="M10 -76 L10 -34" stroke-width="6"/>'
            '<circle cx="-110" cy="44" r="40" fill="#2b2b35"/><circle cx="-110" cy="44" r="16" fill="#bbb"/><circle cx="120" cy="44" r="40" fill="#2b2b35"/><circle cx="120" cy="44" r="16" fill="#bbb"/></g>')
def supercar():
    return ('<g stroke="#111" stroke-width="8"><path d="M-230 40 L-220 0 L-120 -20 L-40 -70 L90 -70 L170 -20 L230 -6 L236 40 Z" fill="#f2c230"/>'
            '<path d="M-30 -60 L80 -60 L130 -24 L-90 -24 Z" fill="#2b3a66"/><path d="M200 -20 L250 -40" stroke-width="10"/>'
            '<circle cx="-130" cy="44" r="38" fill="#2b2b35"/><circle cx="-130" cy="44" r="16" fill="#ccc"/><circle cx="140" cy="44" r="38" fill="#2b2b35"/><circle cx="140" cy="44" r="16" fill="#ccc"/></g>')
def house():
    return ('<g stroke="#111" stroke-width="8"><rect x="-200" y="-120" width="400" height="260" fill="#f4e9d4"/><path d="M-240 -110 L0 -300 L240 -110 Z" fill="#4a6fb0"/>'
            '<rect x="-40" y="20" width="80" height="120" fill="#8a5a3a"/><rect x="-160" y="-70" width="80" height="70" fill="#bfe3ff"/><rect x="80" y="-70" width="80" height="70" fill="#bfe3ff"/>'
            '<rect x="110" y="-280" width="44" height="90" fill="#b0503a"/></g>')
def jet():
    return ('<g stroke="#111" stroke-width="8"><path d="M-280 0 C-280 -40 200 -50 260 -20 C290 -6 290 10 260 20 C200 40 -280 40 -280 0 Z" fill="#f4f4f4"/>'
            '<path d="M-20 10 L-120 120 L-60 120 L60 14 Z" fill="#d9d9d9"/><path d="M-20 -24 L-90 -110 L-40 -110 L50 -26 Z" fill="#d9d9d9"/>'
            '<path d="M-260 -10 L-300 -110 L-240 -110 L-200 -16 Z" fill="#2f6bff"/>' + "".join(f'<circle cx="{x}" cy="-4" r="10" fill="#4fc3ff"/>' for x in range(-160, 200, 50)) + '</g>')
def island():
    return ('<g stroke="#111" stroke-width="8"><ellipse cx="0" cy="60" rx="300" ry="60" fill="#4fb3e8"/><ellipse cx="0" cy="40" rx="200" ry="50" fill="#f2d98a"/>'
            '<path d="M-20 40 C-30 -60 -10 -160 30 -220" fill="none" stroke="#8a5a3a" stroke-width="22"/>'
            '<path d="M30 -220 C-60 -260 -140 -220 -160 -170 M30 -220 C100 -280 180 -250 200 -200 M30 -220 C40 -300 -20 -330 -60 -330 M30 -220 C120 -220 160 -160 150 -120" fill="none" stroke="#2f9a4a" stroke-width="26"/></g>')
# ---- m02: stacks of $100 bills ----
def _stack(x, w, h, band=True, step=16):
    """a stack of bills standing on y=0, h px tall, centred on x"""
    s = f'<rect x="{x-w/2}" y="{-h}" width="{w}" height="{h}" fill="#8fd08a" stroke="#111" stroke-width="7"/>'
    s += "".join(f'<path d="M{x-w/2+4} {-y} L{x+w/2-4} {-y}" stroke="#4f9a55" stroke-width="3"/>' for y in range(step, int(h), step))
    if band:
        s += f'<rect x="{x-w*0.14}" y="{-h}" width="{w*0.28}" height="{h}" fill="#f2d98a" stroke="#111" stroke-width="5"/>'
    return s
def bundle():
    return ('<g stroke="#111" stroke-width="7" stroke-linejoin="round"><path d="M-200 0 L-130 -110 L230 -110 L170 0 Z" fill="#a9e0a0"/>'
            '<path d="M-200 0 L170 0 L170 54 L-200 54 Z" fill="#8fd08a"/><path d="M170 0 L230 -110 L230 -56 L170 54 Z" fill="#5faa62"/>'
            '<path d="M-196 18 L168 18 M-196 36 L168 36" stroke="#4f9a55" stroke-width="3"/><ellipse cx="18" cy="-55" rx="62" ry="36" fill="#d6f3cf" stroke-width="5"/></g>'
            '<text x="18" y="-38" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#1f6b33">100</text>')
def mug_stack():
    return (_stack(-100, 190, 230) + '<g stroke="#111" stroke-width="8"><path d="M190 -160 C270 -170 270 -50 186 -60" fill="none" stroke-width="40"/><path d="M190 -160 C270 -170 270 -50 186 -60" fill="none" stroke="#ff7a4a" stroke-width="24"/>'
            '<path d="M40 -205 L200 -205 L190 0 L50 0 Z" fill="#ff7a4a"/><ellipse cx="120" cy="-205" rx="80" ry="20" fill="#5a3524"/></g>')
def kid_stack():
    return (_stack(-90, 130, 480, step=12) + '<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M85 -150 L80 -10 L130 -10 L140 -110 L150 -10 L200 -10 L195 -150 Z" fill="#3f6fd8"/>'
            '<path d="M80 -300 L200 -300 L240 -190 L206 -178 L198 -220 L198 -145 L82 -145 L82 -220 L74 -178 L40 -190 Z" fill="#ffcf3a"/>'
            '<circle cx="140" cy="-385" r="86" fill="#f3c9a0"/><path d="M54 -390 C50 -500 230 -500 226 -390 C190 -440 110 -440 54 -390 Z" fill="#5a3524"/>'
            '<circle cx="112" cy="-375" r="7" fill="#111"/><circle cx="168" cy="-375" r="7" fill="#111"/><path d="M112 -345 Q140 -318 168 -345" fill="none"/>'
            '<rect x="66" y="-18" width="66" height="26" rx="12" fill="#e8463a"/><rect x="148" y="-18" width="66" height="26" rx="12" fill="#e8463a"/></g>')
def _block(x, w, h, cols, rows, fill, win="#bfe3ff"):
    s = f'<rect x="{x-w/2}" y="{-h}" width="{w}" height="{h}" fill="{fill}" stroke="#111" stroke-width="8"/>'
    cw, rh = w / cols, h / rows
    for r in range(rows):
        for c in range(cols):
            s += f'<rect x="{x-w/2+cw*(c+.22):.1f}" y="{-h+rh*(r+.22):.1f}" width="{cw*.56:.1f}" height="{rh*.56:.1f}" fill="{win}" stroke="#111" stroke-width="3"/>'
    return s
def floors3_stack():
    return _stack(-130, 60, 480, False, 10) + _block(90, 300, 450, 3, 3, "#e9a06a")
def tower_stack():
    return _stack(-130, 46, 600, False, 9) + _block(80, 220, 570, 5, 30, "#7f93b8", "#ffe27a")
def skyscraper_stack():
    return (_stack(-110, 40, 740, False, 8) + '<path d="M70 -520 L70 -570" stroke="#111" stroke-width="10"/>' + _block(70, 60, 520, 2, 22, "#9db4d6")
            + _block(70, 120, 380, 4, 16, "#86a0c8") + _block(70, 190, 210, 6, 9, "#6f8ab5"))
def earth(r=110):
    return (f'<g stroke="#111" stroke-width="8"><circle r="{r}" fill="#4fb3e8"/><g transform="scale({r/110})" stroke-width="5" fill="#4cb85a"><path d="M-70 -60 C-30 -95 10 -80 0 -45 C-10 -15 -40 -30 -50 0 C-80 0 -90 -30 -70 -60 Z"/>'
            '<path d="M20 10 C60 -10 90 10 75 45 C60 80 20 80 15 50 Z"/><path d="M-50 35 C-30 25 -15 45 -25 70 C-45 75 -55 55 -50 35 Z"/></g></g>')
def space_stack():
    # stack 1,092 km vs station 400 km: 640 px vs 234 px above the ground
    return ('<path d="M-260 60 Q60 -60 380 60 Z" fill="#4cb85a" stroke="#111" stroke-width="8"/>' + _stack(-20, 46, 640, False, 8)
            + '<g transform="translate(200,-234)" stroke="#111" stroke-width="6"><path d="M-120 0 L120 0" stroke-width="12"/><rect x="-40" y="-24" width="80" height="48" rx="14" fill="#f4f4f4"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="44" height="62" fill="#3f6fd8"/>' for x in (-122, -74, 30 + 16, 94) for y in (-70, 8)) + '</g>')
def moon_stack():
    return ('<path d="M-60 -60 L235 -520 M-18 -34 L277 -494 M24 -8 L272 -394" stroke="#111" stroke-width="30"/><path d="M-60 -60 L235 -520 M-18 -34 L277 -494 M24 -8 L269 -389" stroke="#8fd08a" stroke-width="17"/>'
            '<path d="M-60 -60 L235 -520 M-18 -34 L277 -494 M24 -8 L269 -389" stroke="#4f9a55" stroke-width="17" stroke-dasharray="3 9"/>'
            + earth(130) + '<g transform="translate(290,-560)" stroke="#111" stroke-width="8"><circle r="80" fill="#e6e6e0"/><g fill="#bcbcb4" stroke-width="4"><circle cx="-26" cy="-22" r="18"/><circle cx="30" cy="8" r="13"/><circle cx="-14" cy="36" r="11"/></g></g>')
# ---- m03: a penny doubled every day ----
def penny():
    return ('<g stroke="#111" stroke-width="8"><circle r="130" fill="#c9733a"/><circle r="102" fill="#e2955a" stroke-width="5"/>'
            '<path d="M-72 -62 A95 95 0 0 1 -10 -92" fill="none" stroke="#ffd9b8" stroke-width="12" stroke-linecap="round"/></g>'
            '<text x="0" y="42" text-anchor="middle" font-family="Arial Black" font-size="118" fill="#7a3d18">1¢</text>')
def gumball():
    balls = [(-60, -40, "#ff5fa0"), (-20, -50, "#4fc3ff"), (24, -44, "#ffcf3a"), (62, -36, "#5fd35a"), (-42, -80, "#ffcf3a"), (2, -90, "#e8463a"), (44, -82, "#b06be0"), (-20, -124, "#5fd35a"), (24, -126, "#ff5fa0")]
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><circle cx="0" cy="-90" r="112" fill="#e4f5ff"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" stroke-width="5"/>' for x, y, c in balls)
            + '<path d="M-60 -196 L60 -196 L44 -226 L-44 -226 Z" fill="#e8463a"/><path d="M-90 -14 L90 -14 L112 130 L-112 130 Z" fill="#e8463a"/>'
            '<circle cx="0" cy="36" r="24" fill="#f4f4f4"/><path d="M-12 36 L12 36"/><rect x="-28" y="76" width="56" height="40" rx="8" fill="#2b2b35"/></g>')
def coffee():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-82 -120 L82 -120 L58 140 L-58 140 Z" fill="#f7f2e8"/>'
            '<path d="M-74 -40 L74 -40 L65 66 L-65 66 Z" fill="#a8683c"/><rect x="-96" y="-152" width="192" height="36" rx="10" fill="#4a2e1e"/><path d="M-76 -152 L-64 -184 L64 -184 L76 -152 Z" fill="#4a2e1e"/>'
            '<path d="M-30 -210 C-50 -240 -10 -256 -30 -290 M30 -210 C10 -240 50 -256 30 -290" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>')
def sneakers():
    one = ('<path d="M-170 30 L-160 -100 C-130 -80 -100 -80 -70 -106 L30 -24 C70 -4 160 -6 176 40 L176 62 L-170 62 Z" fill="{}"/>'
           '<path d="M-176 50 L182 50 C186 84 176 92 160 92 L-160 92 C-176 92 -180 76 -176 50 Z" fill="#fff"/>'
           '<path d="M-44 -62 L-14 -84 M-16 -40 L12 -62 M12 -16 L40 -40" stroke="#fff" stroke-width="11" stroke-linecap="round"/>')
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><g transform="translate(40,-120)">' + one.format("#2f6bff") + '</g><g transform="translate(-20,0)">' + one.format("#2f6bff") + '</g></g>')
def beater():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-210 44 L-206 -24 L-120 -36 L-80 -110 L76 -110 L124 -36 L204 -24 L210 44 Z" fill="#9db38a"/>'
            '<path d="M-68 -96 L-8 -96 L-8 -38 L-104 -38 Z M8 -96 L66 -96 L104 -38 L8 -38 Z" fill="#bfe3ff"/><path d="M36 -96 L52 -70 L40 -62 L60 -38" fill="none" stroke-width="4"/>'
            '<path d="M-190 10 C-170 -14 -150 10 -140 -4 C-130 20 -170 36 -190 10 Z M150 6 C170 -14 196 4 186 22 C170 34 150 24 150 6 Z M-30 10 C-10 -6 20 4 14 22 C0 34 -26 28 -30 10 Z" fill="#b5652f" stroke-width="4"/>'
            '<circle cx="-118" cy="48" r="40" fill="#2b2b35"/><circle cx="-118" cy="48" r="16" fill="#8d8d8d"/><circle cx="122" cy="48" r="40" fill="#2b2b35"/><circle cx="122" cy="48" r="16" fill="#8d8d8d"/>'
            '<g fill="#d5d5d5" stroke-width="5"><circle cx="-246" cy="30" r="18"/><circle cx="-280" cy="4" r="25"/><circle cx="-322" cy="-34" r="32"/></g></g>')
def moneybag():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-50 -130 C-190 -50 -220 160 -110 180 L110 180 C220 160 190 -50 50 -130 Z" fill="#d9a860"/>'
            '<path d="M-50 -140 L-86 -214 C-50 -196 -30 -226 0 -206 C30 -226 50 -196 86 -214 L50 -140 Z" fill="#d9a860"/><rect x="-64" y="-150" width="128" height="30" rx="14" fill="#e8463a"/></g>'
            '<text x="0" y="92" text-anchor="middle" font-family="Arial Black" font-size="150" fill="#2f8a3c" stroke="#111" stroke-width="8" paint-order="stroke">$</text>')
def towers3():
    def t(x, f):
        return (f'<path d="M{x} -600 L{x} -680" stroke="#111" stroke-width="10"/>' + _block(x, 44, 600, 2, 22, f[0]) + _block(x, 92, 430, 3, 16, f[1]) + _block(x, 140, 230, 4, 9, f[2]))
    return t(-190, ("#9db4d6", "#86a0c8", "#6f8ab5")) + t(0, ("#f2c9a0", "#e9a06a", "#d98850")) + t(190, ("#a9dcc0", "#80c8a0", "#5fb088"))
def rich_earth():
    c = "".join(f'<g transform="translate({230*math.cos(a):.0f},{230*math.sin(a):.0f}) scale(.42)">{penny()}</g>' for a in [k * math.pi / 5 for k in range(10)])
    return earth(150) + c
def pallets(n):
    s = ''
    for k in range(n):
        x = -260 + (k % 4) * 140 + (k // 4) * 40
        y = -(k // 4) * 60
        s += (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5"><rect x="0" y="-560" width="130" height="560" fill="#9aa486"/>'
              f'<path d="M0 -560 L30 -590 L160 -590 L130 -560 Z" fill="#b6bfa0"/><path d="M130 0 L160 -30 L160 -590 L130 -560 Z" fill="#7e876c"/>'
              + "".join(f'<path d="M0 {-y2} L130 {-y2}" stroke="#87906f" stroke-width="2"/>' for y2 in range(20, 560, 20)) + '</g>')
    return s
def coin_clock(label, icon="⏱"):
    return (f'<g transform="translate(540,1380)"><rect x="-230" y="-60" width="460" height="100" rx="50" fill="#ffffff" stroke="#111" stroke-width="7"/>'
            f'<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="{46 if len(label) < 12 else 42}" fill="#111">{icon} {label}</text></g>')

def money(v):
    return "${:,.0f}".format(v)

def frame(sc, i, k, q, title):
    """sc[i] = dict(label, amount, item (fn or None for cash pallets), place=(x,y,scale), caption)"""
    s_ = sc[i]
    prev = sc[i - 1]["amount"] if i else 0
    cnt = prev + (s_["amount"] - prev) * min(1, k * 1.6)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><rect width="1080" height="1920" fill="{BG}"/>'
    if s_.get("item") is None:
        n = 1 + int(11 * min(1, k * 1.4))
        s += f'<g transform="translate(560,1110)">{pallets(n)}</g>' + fig(200, 1110, 0.55)
    else:
        s += fig(230, 1000, 1.0)
        x, y, sc0 = s_.get("place", (440, 660, 1.0))
        pop = sc0 * (0.3 + 0.7 * min(1, k * 4)) * (1 + 0.06 * math.sin(min(1, k * 4) * math.pi))
        s += f'<g transform="translate({x},{y}) scale({pop:.3f})">{s_["item"]()}</g>'
    if s_.get("label"):
        s += coin_clock(s_["label"], s_.get("icon", "⏱"))
    shown = s_.get("show") or ("${:,.2f}".format(cnt) if s_.get("cents") else money(cnt))
    s += txt(shown, 540, 1260, min(130, int(1500 / max(4, len(shown)))), "#4cd83a", 12)
    if i == 0 and q < 2.6:
        s += txt(title, 540, 250, min(66, int(1800 / len(title))), "#ffffff", 12)
    cap = s_["caption"]
    s += txt(cap, 540, 1620, min(62, int(1700 / len(cap))), "#ffffff", 10)
    return s + "</svg>"

TTS = "/home/claude/tts"
def ensure_tts():
    os.makedirs(TTS, exist_ok=True)
    for f, u in (("kokoro-v1.0.onnx", "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx"),
                 ("voices-v1.0.bin", "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin")):
        if not os.path.exists(f"{TTS}/{f}") or os.path.getsize(f"{TTS}/{f}") < 1e6:
            subprocess.run(["curl", "-sL", "-m", "600", "-o", f"{TTS}/{f}", u], check=True)

def build(sc, title, out_mp4, work, voice="am_michael", speed=1.12):
    """renders narration (Kokoro), frames (SVG->PNG at 12 drawings/s, 24 fps) and encodes the MP4"""
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    ensure_tts()
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    kk = Kokoro(f"{TTS}/kokoro-v1.0.onnx", f"{TTS}/voices-v1.0.bin")
    FPS, sr, DUR, aud = 24, 24000, [], []
    for i, s_ in enumerate(sc):
        a, r = kk.create(s_["line"], voice=voice, speed=speed, lang="en-us")
        d = round((len(a) / r + (0.45 if i < len(sc) - 1 else 0.05)) * FPS) / FPS
        seg = np.zeros(int(round(d * r))); n = min(len(a), len(seg)); seg[:n] = a[:n]
        DUR.append(d); aud.append(seg); sr = r
    a = np.concatenate(aud); a = a / np.abs(a).max() * 0.9
    sf.write(f"{work}/vo.wav", a, sr)
    plan = []
    for i, d in enumerate(DUR):
        for f in range(int(round(d * FPS))):
            plan.append((i, math.floor(f / FPS * 12) / 12, d))
    for i, q, d in sorted(set(plan)):
        open(f"{work}/u{i}_{q:.4f}.svg", "w").write(frame(sc, i, q / d, q, title))
    subprocess.run(f"cd {work} && ls *.svg | xargs -P 4 -I{{}} sh -c 'rsvg-convert -w 1080 \"$1\" -o \"${{1%.svg}}.png\"' _ {{}}", shell=True, check=True)
    for k, (i, q, d) in enumerate(plan):
        shutil.copyfile(f"{work}/u{i}_{q:.4f}.png", f"{work}/f{k:04d}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "24", "-i", f"{work}/f%04d.png", "-i", f"{work}/vo.wav",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", out_mp4], check=True)
    print("seconds", round(sum(DUR), 2), "->", out_mp4)
    return sum(DUR)

def stills(sc, title, outdir, w=300):
    """one still per scene (at 90%) for review"""
    os.makedirs(outdir, exist_ok=True)
    for i in range(len(sc)):
        p = f"{outdir}/st{i:02d}.svg"; open(p, "w").write(frame(sc, i, 0.9, 3.0, title))
        subprocess.run(["rsvg-convert", "-w", str(w), p, "-o", p[:-4] + ".png"], check=True)
