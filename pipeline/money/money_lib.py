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
            '<text x="0" y="42" text-anchor="middle" font-family="Arial Black" font-size="118" fill="#7a3d18" stroke="none">1¢</text>')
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
# ---- m04: how heavy is money (all in $100 bills) ----
def soap():
    b = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e4f5ff" stroke-width="6"/><path d="M{x-r*.5:.0f} {y-r*.2:.0f} A{r*.6:.0f} {r*.6:.0f} 0 0 1 {x} {y-r*.6:.0f}" fill="none" stroke="#fff" stroke-width="7"/>'
                for x, y, r in ((-120, -150, 34), (-40, -200, 48), (70, -165, 30), (140, -215, 24), (190, -130, 36)))
    return ('<g stroke="#111" stroke-width="8" stroke-linecap="round">' + b + '<rect x="-200" y="-60" width="400" height="170" rx="75" fill="#e56aa0"/><rect x="-200" y="-95" width="400" height="165" rx="75" fill="#ff9cc6"/>'
            '<rect x="-150" y="-66" width="300" height="106" rx="48" fill="#ffb9d7" stroke="#e56aa0" stroke-width="6"/></g>'
            '<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="68" fill="#d04a86">SOAP</text>')
def pineapple():
    leaf = "".join(f'<path d="M-26 -110 Q{x*.4-30:.0f} {y*.6-60:.0f} {x} {y} Q{x*.4+50:.0f} {y*.6-40:.0f} 26 -110 Z" fill="{c}"/>' for x, y, c in
                   ((-130, -230, "#2f9a4a"), (130, -230, "#2f9a4a"), (-75, -290, "#4cb85a"), (75, -290, "#4cb85a"), (0, -330, "#5fd35a")))
    grid = "".join(f'<path d="M{x} -130 L{x+230} 190 M{x} -130 L{x-230} 190"/>' for x in range(-260, 300, 58))
    return ('<defs><clipPath id="pa"><ellipse cx="0" cy="30" rx="112" ry="150"/></clipPath></defs><g stroke="#111" stroke-width="8" stroke-linejoin="round">' + leaf
            + '<ellipse cx="0" cy="30" rx="112" ry="150" fill="#ffc22e"/><g clip-path="url(#pa)" stroke="#c9811a" stroke-width="7" fill="none">' + grid + '</g><ellipse cx="0" cy="30" rx="112" ry="150" fill="none"/></g>')
def watermelon():
    st = "".join(f'<path d="M-215 0 Q0 {y} 215 0" fill="none" stroke="#1f6b33" stroke-width="20" stroke-dasharray="46 8"/>' for y in (-230, -120, 0, 120, 230))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><ellipse rx="220" ry="150" fill="#5fc25a"/>' + st + '<ellipse rx="220" ry="150" fill="none"/>'
            '<path d="M214 -20 C250 -30 250 -70 280 -74" fill="none" stroke-width="22"/><path d="M214 -20 C250 -30 250 -70 280 -74" fill="none" stroke="#8fbf4a" stroke-width="9"/>'
            '<path d="M-130 -70 Q-90 -108 -30 -118" fill="none" stroke="#d6f3cf" stroke-width="14" stroke-linecap="round"/></g>')
def panda():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><ellipse cx="0" cy="60" rx="170" ry="170" fill="#fff"/>'
            '<path d="M-150 -30 C-60 20 60 20 150 -30 C185 40 170 90 130 96 C90 90 96 40 60 30 L-60 30 C-96 40 -90 90 -130 96 C-170 90 -185 40 -150 -30 Z" fill="#2b2b35"/>'
            '<ellipse cx="-110" cy="200" rx="74" ry="50" fill="#2b2b35"/><ellipse cx="110" cy="200" rx="74" ry="50" fill="#2b2b35"/><ellipse cx="-118" cy="202" rx="32" ry="22" fill="#8a8a98" stroke-width="4"/><ellipse cx="118" cy="202" rx="32" ry="22" fill="#8a8a98" stroke-width="4"/>'
            '<circle cx="-112" cy="-240" r="46" fill="#2b2b35"/><circle cx="112" cy="-240" r="46" fill="#2b2b35"/><ellipse cx="0" cy="-130" rx="160" ry="132" fill="#fff"/>'
            '<ellipse cx="-64" cy="-140" rx="36" ry="46" fill="#2b2b35" transform="rotate(24 -64 -140)"/><ellipse cx="64" cy="-140" rx="36" ry="46" fill="#2b2b35" transform="rotate(-24 64 -140)"/>'
            '<circle cx="-58" cy="-144" r="12" fill="#fff" stroke="none"/><circle cx="58" cy="-144" r="12" fill="#fff" stroke="none"/><ellipse cx="0" cy="-88" rx="22" ry="14" fill="#2b2b35"/><path d="M-36 -62 Q-16 -40 0 -66 Q16 -40 36 -62" fill="none" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M60 130 L190 -20" stroke-width="32"/><path d="M60 130 L190 -20" stroke="#6fc24a" stroke-width="18"/><path d="M190 -20 Q230 -70 262 -50 Q236 -10 190 -20 Z" fill="#4cb85a" stroke-width="6"/></g>')
def smallcar():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-190 50 L-196 -50 C-190 -140 -130 -170 -60 -170 L40 -170 C90 -170 110 -90 130 -64 L190 -44 C204 -30 204 20 200 50 Z" fill="#3fb6d8"/>'
            '<path d="M-166 -64 C-160 -126 -120 -146 -66 -146 L-46 -146 L-46 -64 Z M-22 -146 L36 -146 C66 -140 80 -90 96 -64 L-22 -64 Z" fill="#dff4ff"/><path d="M-34 -50 L-34 46 M-14 -26 L16 -26" stroke-width="6"/>'
            '<circle cx="178" cy="-14" r="15" fill="#ffe27a" stroke-width="6"/><circle cx="-112" cy="52" r="46" fill="#2b2b35"/><circle cx="-112" cy="52" r="19" fill="#ccc"/><circle cx="118" cy="52" r="46" fill="#2b2b35"/><circle cx="118" cy="52" r="19" fill="#ccc"/></g>')
def _elephant(c="#a9b4c4", d="#8793a6"):
    return (f'<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-206 -60 Q-250 0 -232 70" fill="none" stroke-width="12"/><rect x="-120" y="60" width="62" height="140" rx="16" fill="{d}"/><rect x="40" y="60" width="62" height="140" rx="16" fill="{d}"/>'
            f'<path d="M-210 10 C-210 -130 -90 -160 10 -150 L120 -120 L120 90 L-190 100 C-206 80 -210 50 -210 10 Z" fill="{c}"/><rect x="-188" y="60" width="66" height="144" rx="16" fill="{c}"/><rect x="-30" y="60" width="66" height="144" rx="16" fill="{c}"/>'
            f'<path d="M66 -150 C130 -200 230 -160 236 -70 C240 0 236 70 262 130 C272 160 232 172 218 144 C190 90 196 50 180 24 C130 40 70 10 66 -60 Z" fill="{c}"/>'
            f'<path d="M184 22 C210 44 250 46 276 18 C262 8 230 6 206 -8 Z" fill="#fff" stroke-width="6"/><path d="M100 -140 C40 -190 -30 -150 -24 -70 C-20 -10 30 40 60 20 C96 0 120 -60 100 -140 Z" fill="{d}"/><circle cx="164" cy="-76" r="10" fill="#111"/></g>')
def elephants2():
    return f'<g transform="translate(40,-250) scale(.92)">{_elephant("#c3b8a8", "#a39786")}</g><g transform="translate(-20,60)">{_elephant()}</g>'
def irontower():
    f, l = "#b98350", "#6d4526"
    def x(yb, yt, wb, wt, n):
        s = ""
        for side in (-1, 1):
            for k in range(n):
                a, b = k / n, (k + 1) / n
                y1, y2 = yb + (yt - yb) * a, yb + (yt - yb) * b
                o1, o2 = wb[0] + (wt[0] - wb[0]) * a, wb[0] + (wt[0] - wb[0]) * b
                i1, i2 = wb[1] + (wt[1] - wb[1]) * a, wb[1] + (wt[1] - wb[1]) * b
                s += f'<path d="M{side*o1:.0f} {y1:.0f} L{side*i2:.0f} {y2:.0f} M{side*i1:.0f} {y1:.0f} L{side*o2:.0f} {y2:.0f}" stroke="{l}" stroke-width="5"/>'
        return s
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M0 -690 L0 -760" stroke-width="10"/>'
            f'<path d="M-190 0 L-110 -190 L-60 -340 L-14 -650 L14 -650 L60 -340 L110 -190 L190 0 L110 0 C96 -110 -96 -110 -110 0 Z" fill="{f}"/>'
            + x(0, -180, (186, 114), (114, 46), 3) + x(-200, -330, (104, 30), (64, 6), 3) + x(-350, -640, (56, 0), (13, 0), 8)
            + f'<path d="M-26 -240 L26 -240 L16 -320 L-16 -320 Z" fill="{BG}" stroke-width="5"/><rect x="-130" y="-206" width="260" height="30" fill="{f}"/><rect x="-78" y="-354" width="156" height="26" fill="{f}"/><rect x="-28" y="-690" width="56" height="44" rx="8" fill="{f}"/></g>')
def debt_scale():
    """balance: a pallet of cash (heavy, low) against a skyscraper (light, high)"""
    sky = '<path d="M0 -300 L0 -350" stroke="#111" stroke-width="8"/>' + _block(0, 34, 300, 1, 12, "#c9bfae") + _block(0, 78, 235, 3, 11, "#b8ad9a") + _block(0, 130, 105, 5, 5, "#a89c88")
    cash = "".join(_stack(x, 64, 190, True, 12) for x in (-68, 0, 68)) + "".join(_stack(x, 64, 130, True, 12).replace('<rect ', '<rect transform="translate(0,-190)" ').replace('<path ', '<path transform="translate(0,-190)" ') for x in (-34, 34))
    def pan(x, y0, y, inner):
        return (f'<path d="M{x} {y0} L{x-120} {y} M{x} {y0} L{x+120} {y}" stroke="#111" stroke-width="6"/><g transform="translate({x},{y})">{inner}'
                '<path d="M-130 0 L130 0 Q110 46 0 46 Q-110 46 -130 0 Z" fill="#f2c230" stroke="#111" stroke-width="8"/></g>')
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><rect x="-14" y="-560" width="28" height="560" fill="#d9a52a"/><path d="M-100 0 L100 0 L70 -44 L-70 -44 Z" fill="#d9a52a"/></g>'
            + pan(-165, -480, -60, cash) + pan(165, -620, -200, sky)
            + '<path d="M-175 -476 L175 -624" stroke="#111" stroke-width="34" stroke-linecap="round"/><path d="M-175 -476 L175 -624" stroke="#f2c230" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="-550" r="24" fill="#e8463a" stroke="#111" stroke-width="8"/>')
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
    if s_.get("unit"):  # counts things (bills, coins) instead of dollars
        s += txt(f"{cnt:,.0f} {s_['unit']}", 540, 1260, min(130, int(1500 / len(f"{s_['amount']:,.0f} {s_['unit']}"))), "#4cd83a", 12)
        s_ = dict(s_, show=" ")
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
# ---- m05: spending $1,000 a day ----
def shopbag():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-60 -110 C-60 -200 60 -200 60 -110" fill="none" stroke-width="16"/>'
            '<path d="M-60 -110 C-60 -200 60 -200 60 -110" fill="none" stroke="#ff8fbf" stroke-width="6"/>'
            '<path d="M-130 -120 L130 -120 L150 150 L-150 150 Z" fill="#ff5fa0"/><path d="M-130 -120 L130 -120 L132 -90 L-132 -90 Z" fill="#e8408a"/></g>'
            '<text x="0" y="70" text-anchor="middle" font-family="Arial Black" font-size="140" fill="#fff" stroke="#111" stroke-width="8" paint-order="stroke">$</text>')
def calendar(n="10"):
    rings = "".join(f'<rect x="{x}" y="-170" width="22" height="56" rx="10" fill="#d5d5d5"/>' for x in (-90, 68))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><rect x="-150" y="-140" width="300" height="290" rx="22" fill="#fff"/>'
            '<path d="M-150 -60 L-150 -118 Q-150 -140 -128 -140 L128 -140 Q150 -140 150 -118 L150 -60 Z" fill="#e8463a"/>' + rings + '</g>'
            f'<text x="0" y="110" text-anchor="middle" font-family="Arial Black" font-size="{150 if len(n) < 3 else 110}" fill="#111">{n}</text>')
def calendar100(): return calendar("100")
def calendar10(): return calendar("10")
def hourglass():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-90 -150 L90 -150 C90 -60 20 -20 20 0 C20 20 90 60 90 150 L-90 150 C-90 60 -20 20 -20 0 C-20 -20 -90 -60 -90 -150 Z" fill="#e4f5ff"/>'
            '<path d="M-60 -90 L60 -90 C50 -50 10 -30 0 -10 C-10 -30 -50 -50 -60 -90 Z" fill="#f2c25a" stroke-width="5"/>'
            '<path d="M0 0 L0 120" stroke="#f2c25a" stroke-width="8"/><path d="M-80 140 C-60 90 60 90 80 140 Z" fill="#f2c25a" stroke-width="5"/>'
            '<rect x="-130" y="-190" width="260" height="40" rx="12" fill="#a8683c"/><rect x="-130" y="150" width="260" height="40" rx="12" fill="#a8683c"/></g>')
def oldship():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-260 40 L260 40 L200 140 L-210 140 Z" fill="#a8683c"/>'
            '<path d="M-250 60 L250 60" stroke-width="5"/>' + "".join(f'<circle cx="{x}" cy="95" r="12" fill="#2b2b35" stroke-width="5"/>' for x in (-130, -50, 30, 110)) +
            '<path d="M-60 40 L-60 -300 M90 40 L90 -240" stroke-width="12"/>'
            '<path d="M-60 -280 C-10 -240 -10 -130 -60 -90 L-180 -90 C-140 -130 -140 -240 -180 -280 Z" fill="#f7f2e8"/>'
            '<path d="M90 -220 C130 -190 130 -100 90 -70 L-10 -70 C20 -100 20 -190 -10 -220 Z" fill="#f7f2e8"/>'
            '<path d="M-60 -300 L10 -320 L-60 -340 Z" fill="#e8463a"/><path d="M-300 160 C-250 140 -200 180 -150 160 C-100 140 -50 180 0 160 C50 140 100 180 150 160 C200 140 250 180 300 160" fill="none" stroke="#4fb3e8" stroke-width="14"/></g>')
def temple():
    cols = "".join(f'<rect x="{x}" y="-170" width="40" height="230" fill="#f4efe2"/><path d="M{x+13} -160 L{x+13} 50 M{x+27} -160 L{x+27} 50" stroke-width="3"/>' for x in (-200, -110, -20, 70, 160))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-250 -170 L0 -290 L250 -170 Z" fill="#f4efe2"/><rect x="-250" y="-190" width="500" height="26" fill="#e3dbc6"/>'
            + cols + '<rect x="-250" y="60" width="500" height="30" fill="#e3dbc6"/><rect x="-280" y="90" width="560" height="34" fill="#d3c9ae"/></g>')
# ---- m06: save $1 more every day ----
def piggy():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><ellipse cx="0" cy="0" rx="170" ry="130" fill="#ff9fc6"/>'
            '<path d="M-80 -110 L-60 -170 L-20 -124 Z" fill="#ff7fb0"/><ellipse cx="170" cy="10" rx="44" ry="54" fill="#ff7fb0"/>'
            '<circle cx="160" cy="-4" r="8" fill="#111" stroke-width="0"/><circle cx="182" cy="24" r="8" fill="#111" stroke-width="0"/>'
            '<circle cx="90" cy="-50" r="12" fill="#111" stroke-width="0"/><rect x="-60" y="-132" width="90" height="16" rx="8" fill="#7a3d5a"/>'
            '<path d="M-110 110 L-110 160 L-70 160 L-70 116 M70 116 L70 160 L110 160 L110 110" fill="#ff7fb0"/>'
            '<path d="M-170 -10 C-210 -30 -220 20 -190 20" fill="none"/></g>'
            '<g transform="translate(-15,-200)" stroke="#111" stroke-width="7"><circle r="46" fill="#f2c230"/>'
            '<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="64" fill="#7a5a10" stroke-width="0">$</text></g>')
# ---- m08: $1 bills laid end to end ----
def bill():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><rect x="-200" y="-86" width="400" height="172" rx="10" fill="#9fd28a"/>'
            '<rect x="-176" y="-64" width="352" height="128" rx="6" fill="none" stroke="#4f9a55" stroke-width="6"/>'
            '<ellipse cx="0" cy="0" rx="50" ry="58" fill="#cfe9c2" stroke-width="6"/></g>'
            '<text x="0" y="26" text-anchor="middle" font-family="Arial Black" font-size="74" fill="#2f8a3c">$</text>'
            '<text x="-140" y="-22" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#2f8a3c">1</text>'
            '<text x="140" y="52" text-anchor="middle" font-family="Arial Black" font-size="44" fill="#2f8a3c">1</text>')
def bus():
    win = "".join(f'<rect x="{x}" y="-92" width="58" height="50" rx="6" fill="#bfe3ff" stroke-width="6"/>' for x in range(-196, 120, 74))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-230 40 L-230 -110 Q-230 -124 -214 -124 L150 -124 Q180 -124 196 -90 L232 -20 L232 40 Z" fill="#ffc52e"/>'
            + win + '<path d="M150 -92 L178 -92 L210 -30 L150 -30 Z" fill="#bfe3ff" stroke-width="6"/><path d="M-230 -14 L232 -14" stroke-width="10"/>'
            '<circle cx="-140" cy="44" r="38" fill="#2b2b35"/><circle cx="-140" cy="44" r="15" fill="#8d8d8d"/><circle cx="150" cy="44" r="38" fill="#2b2b35"/><circle cx="150" cy="44" r="15" fill="#8d8d8d"/></g>')
def pyramid():
    rows = "".join(f'<path d="M{-220 + 220*k/6:.0f} {-40*k:.0f} L{220 - 220*k/6:.0f} {-40*k:.0f}" stroke="#b98a3e" stroke-width="5"/>' for k in range(1, 6))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-220 0 L0 -240 L220 0 Z" fill="#f0c66e"/>' + rows
            + '<path d="M0 -240 L220 0 L80 0 Z" fill="#d9a84f"/><path d="M-220 0 L0 -240 L220 0 Z" fill="none"/></g>')
# ---- m09: counting to a billion ----
def alarmclock():
    tick = "".join(f'<path d="M{110*math.sin(a):.0f} {-110*math.cos(a):.0f} L{92*math.sin(a):.0f} {-92*math.cos(a):.0f}" stroke-width="8"/>' for a in [k * math.pi / 6 for k in range(12)])
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"><path d="M-100 110 L-130 160 M100 110 L130 160" stroke-width="16"/>'
            '<circle cx="-100" cy="-120" r="52" fill="#f2c230"/><circle cx="100" cy="-120" r="52" fill="#f2c230"/><rect x="-14" y="-190" width="28" height="30" fill="#2b2b35"/>'
            '<circle r="140" fill="#e8463a"/><circle r="118" fill="#fff"/>' + tick +
            '<path d="M0 0 L0 -80" stroke-width="12"/><path d="M0 0 L58 22" stroke-width="10"/><circle r="12" fill="#111"/></g>')
def nobed():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><rect x="-230" y="-150" width="40" height="250" rx="10" fill="#a8683c"/><rect x="190" y="-60" width="40" height="160" rx="10" fill="#a8683c"/>'
            '<rect x="-200" y="-10" width="410" height="80" rx="14" fill="#8a5a3a"/><rect x="-200" y="-50" width="410" height="50" rx="16" fill="#fff"/>'
            '<rect x="-180" y="-100" width="110" height="56" rx="24" fill="#f4f4f4"/><path d="M-50 -48 C-40 -90 200 -90 210 -48 Z" fill="#4f8fe8"/></g>'
            '<text x="80" y="-160" text-anchor="middle" font-family="Arial Black" font-size="80" fill="#4f8fe8" stroke="#111" stroke-width="7" paint-order="stroke">Zzz</text>'
            '<path d="M-180 -230 L190 110 M190 -230 L-180 110" stroke="#111" stroke-width="44" stroke-linecap="round"/><path d="M-180 -230 L190 110 M190 -230 L-180 110" stroke="#e8463a" stroke-width="28" stroke-linecap="round"/>')
def calendar116(): return calendar("116")
def cake():
    candles = "".join(f'<rect x="{x-10}" y="-200" width="20" height="70" fill="{c}"/><path d="M{x} -212 C{x-16} -232 {x} -252 {x} -262 C{x+10} -248 {x+16} -230 {x} -212 Z" fill="#ffb02e" stroke-width="5"/>'
                      for x, c in ((-110, "#4fc3ff"), (-55, "#ff5fa0"), (0, "#5fd35a"), (55, "#ffcf3a"), (110, "#b06be0")))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round">' + candles +
            '<rect x="-200" y="-130" width="400" height="130" rx="18" fill="#ffc2dc"/><path d="M-200 -90 C-170 -50 -150 -50 -120 -90 C-90 -50 -70 -50 -40 -90 C-10 -50 10 -50 40 -90 C70 -50 90 -50 120 -90 C150 -50 170 -50 200 -90 L200 -112 Q200 -130 182 -130 L-182 -130 Q-200 -130 -200 -112 Z" fill="#fff"/>'
            '<rect x="-240" y="0" width="480" height="150" rx="20" fill="#a8683c"/><path d="M-240 50 C-200 100 -170 100 -130 50 C-90 100 -60 100 -20 50 C20 100 50 100 90 50 C130 100 160 100 200 50 C220 70 230 70 240 60 L240 20 Q240 0 220 0 L-220 0 Q-240 0 -240 20 Z" fill="#fff"/>'
            '<rect x="-270" y="150" width="540" height="26" rx="12" fill="#d5d5d5"/></g>')
# ---- m10: $100 a month from 20 vs 30 ----
def moneytree():
    leaves = "".join(f'<g transform="translate({x},{y}) rotate({r})"><rect x="-46" y="-24" width="92" height="48" rx="6" fill="#9fd28a" stroke="#111" stroke-width="6"/>'
                     f'<text x="0" y="16" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#2f8a3c">$</text></g>'
                     for x, y, r in ((-150, -250, -20), (-60, -330, 10), (50, -340, -12), (150, -260, 18), (-110, -170, 8), (110, -180, -8), (0, -240, 4)))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M-130 60 L130 60 L100 170 L-100 170 Z" fill="#c9733a"/><rect x="-150" y="30" width="300" height="40" rx="10" fill="#e2955a"/>'
            '<path d="M-22 30 L-16 -120 C-60 -160 -110 -180 -140 -200 M-16 -120 L-10 -200 M16 -130 C60 -170 110 -190 140 -210 M22 30 L16 -130" fill="none" stroke="#8a5a3a" stroke-width="30" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="-250" rx="230" ry="150" fill="#4cb85a"/></g>' + leaves)
# ---- m11: what $1 million looks like in every bill ----
def _wad(x, y, r=0, sc=1.0):
    """one banded bundle of bills"""
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({sc})" stroke="#111" stroke-width="5" stroke-linejoin="round"><rect x="-46" y="-22" width="92" height="44" rx="5" fill="#8fd08a"/>'
            '<path d="M-42 -8 L42 -8 M-42 7 L42 7" stroke="#4f9a55" stroke-width="3"/><rect x="-14" y="-22" width="28" height="44" fill="#f2d98a" stroke-width="4"/></g>')
def _wads(x0, x1, y_bot, rows, cols, sc):
    """neat rows of bundles filling x0..x1 upward from y_bot"""
    w = (x1 - x0) / cols
    return "".join(_wad(x0 + w * (c + .5), y_bot - 44 * sc * (r + .5), 0, sc) for r in range(rows) for c in range(cols))
def _heap(x0, x1, y, h, n=9, sc=1.0):
    """a messy mound of bundles sticking out of a container"""
    s = ""
    for row in range(3):
        m = n - row * 2
        for k in range(m):
            t = (k + .5) / m * 2 - 1
            s += _wad(round((x0 + x1) / 2 + t * (x1 - x0) / 2 * (1 - row * .2)), round(y - h * row / 2.4 - h * .25 * (1 - t * t)), (k * 37 + row * 53) % 50 - 25, sc)
    return s
def _backpack(rows):
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-60 -230 C-60 -300 60 -300 60 -230" fill="none" stroke-width="26"/><path d="M-60 -230 C-60 -300 60 -300 60 -230" fill="none" stroke="#2456c8" stroke-width="10"/>'
            '<rect x="-215" y="-20" width="60" height="190" rx="24" fill="#2456c8"/><rect x="155" y="-20" width="60" height="190" rx="24" fill="#2456c8"/>'
            '<path d="M-180 220 L-180 -100 C-180 -270 180 -270 180 -100 L180 220 Q180 240 160 240 L-160 240 Q-180 240 -180 220 Z" fill="#3f7cf0"/>'
            '<path d="M-150 -96 C-150 -232 150 -232 150 -96 L150 210 L-150 210 Z" fill="#1d2c55"/></g>'
            + _wads(-146, 146, 208, rows, 3, 1.0)
            + '<path d="M-150 -96 C-150 -232 150 -232 150 -96 L150 210 L-150 210 Z" fill="none" stroke="#111" stroke-width="9"/><path d="M-165 -96 C-165 -248 165 -248 165 -96" fill="none" stroke="#ffcf3a" stroke-width="7" stroke-dasharray="10 6"/>')
def backpack_half(): return _backpack(4)
def backpack_full(): return _backpack(8)
def cash_suitcase():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-230 0 L-200 -250 Q-196 -270 -176 -270 L176 -270 Q196 -270 200 -250 L230 0 Z" fill="#e8463a"/><path d="M-196 -20 L-172 -240 L172 -240 L196 -20 Z" fill="#8a2a22"/>'
            '<path d="M-100 -240 L100 -20 M100 -240 L-100 -20" stroke="#d9a860" stroke-width="12"/></g>' + _wads(-222, 222, 20, 2, 5, .95)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-240" y="0" width="480" height="150" rx="24" fill="#e8463a"/><path d="M-240 44 L240 44" stroke-width="6"/><path d="M-50 70 L-50 104 Q-50 116 -38 116 L38 116 Q50 116 50 104 L50 70" fill="none" stroke-width="18"/>'
            '<rect x="-170" y="28" width="50" height="34" rx="6" fill="#f2c230" stroke-width="6"/><rect x="120" y="28" width="50" height="34" rx="6" fill="#f2c230" stroke-width="6"/></g>')
def cash_trashcan():
    rib = "".join(f'<path d="M{x} -100 L{x*.8:.0f} 210" stroke="#5f6b7a" stroke-width="12"/>' for x in (-110, -55, 0, 55, 110))
    return (_heap(-150, 150, -130, 110, 7) + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-172 -110 L172 -110 L136 230 L-136 230 Z" fill="#8995a6"/>' + rib
            + '<rect x="-190" y="-140" width="380" height="44" rx="16" fill="#a9b4c4"/><path d="M-176 -40 C-226 -40 -226 30 -168 30 M176 -40 C226 -40 226 30 168 30" fill="none" stroke-width="16"/></g>')
def cash_bathtub():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M196 -60 L196 -230 Q196 -270 156 -270 Q120 -270 120 -230" fill="none" stroke-width="34"/><path d="M196 -60 L196 -230 Q196 -270 156 -270 Q120 -270 120 -230" fill="none" stroke="#cfd6de" stroke-width="18"/></g>'
            + _heap(-220, 170, -70, 90, 8)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-190 130 L-216 190 L-150 190 L-130 140 M190 130 L216 190 L150 190 L130 140" fill="#f2c230"/>'
            '<path d="M-250 -50 L250 -50 C250 90 200 150 130 150 L-130 150 C-200 150 -250 90 -250 -50 Z" fill="#fff"/><rect x="-276" y="-80" width="552" height="42" rx="21" fill="#f4f4f4"/><path d="M-210 10 C-200 70 -170 104 -130 112" fill="none" stroke="#c9dbe6" stroke-width="14" stroke-linecap="round"/></g>')
def cash_fridge():
    sh = "".join(f'<path d="M-130 {y} L130 {y}" stroke="#111" stroke-width="8"/>' for y in (-30, 100))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-155" y="-310" width="310" height="570" rx="22" fill="#e6ebf0"/><rect x="-130" y="-286" width="260" height="104" fill="#bfe3ff"/><rect x="-130" y="-160" width="260" height="396" fill="#bfe3ff"/></g>'
            + _wads(-126, 126, -184, 2, 3, .88) + _wads(-126, 126, -34, 3, 3, .88) + _wads(-126, 126, 96, 3, 3, .88) + _wads(-126, 126, 234, 3, 3, .88) + sh
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M155 -310 L250 -350 L250 -200 L155 -176 Z" fill="#cfd6de"/><path d="M155 -160 L250 -184 L250 300 L155 260 Z" fill="#cfd6de"/><path d="M234 -290 L234 -230 M234 -130 L234 -10" stroke-width="12"/><rect x="-140" y="260" width="50" height="22" fill="#2b2b35"/><rect x="90" y="260" width="50" height="22" fill="#2b2b35"/></g>')
def cash_hottub():
    pl = "".join(f'<path d="M{x} {-14+56*(1-(x/270)**2)**.5:.0f} L{x} {126+34*(1-(x/270)**2)**.5:.0f}" stroke-width="6"/>' for x in range(-225, 270, 50))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><ellipse cx="0" cy="-50" rx="280" ry="76" fill="#cfe9ff"/></g>' + _heap(-215, 215, -50, 110, 10)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-270 -40 C-250 50 250 50 270 -40 L270 126 C250 184 -250 184 -270 126 Z" fill="#a8683c"/>' + pl
            + '<path d="M-286 -50 C-270 50 270 50 286 -50 L286 -24 C270 78 -270 78 -286 -24 Z" fill="#f4f4f4"/></g>')
def _semi(load="#c9733a", cab="#e8463a", mark=""):
    w = "".join(f'<circle cx="{x}" cy="62" r="30" fill="#2b2b35"/><circle cx="{x}" cy="62" r="11" fill="#ccc"/>' for x in (-210, -142, 92, 214))
    return (f'<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-260" y="38" width="500" height="20" fill="#555"/><rect x="-270" y="-130" width="370" height="170" rx="8" fill="#f4f4f4"/>{mark}'
            f'<path d="M116 40 L116 -100 L190 -100 L222 -30 L260 -18 L260 40 Z" fill="{cab}"/><path d="M146 -80 L180 -80 L202 -30 L146 -30 Z" fill="#bfe3ff" stroke-width="6"/>{w}</g>')
def quarter():
    return ('<g stroke="#111" stroke-width="8"><circle r="60" fill="#c3cad3"/><circle r="46" fill="#dfe4ea" stroke-width="4"/></g>'
            '<text x="0" y="15" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#5f6b7a" stroke="none">25¢</text>')
def semi_quarters():
    q = '<g transform="translate(-85,-45) scale(1.05)">' + quarter() + '</g>'
    pile = "".join(f'<g transform="translate({x},{y}) scale(.62)">{quarter()}</g>' for x, y in ((-225, -160), (-150, -164), (-75, -158), (0, -164), (62, -158), (-190, -218), (-112, -222), (-36, -218), (28, -214), (-150, -276), (-74, -280), (-8, -272), (-112, -334), (-40, -332)))
    crack = '<path d="M-300 96 L-240 96 L-222 116 L-190 98 L-150 118 L-120 96 L70 96 L92 118 L124 98 L300 96" fill="none" stroke="#111" stroke-width="9" stroke-linejoin="round"/>'
    return pile + _semi(mark=q) + crack
def convoy13():
    """13 trucks: rows of 3, 3, 3, 3 and the 13th in front"""
    pn = '<g transform="translate(-85,-45) scale(.5)">' + penny() + '</g>'
    cs = ("#e8463a", "#2f6bff", "#f2c230", "#4cb85a", "#b06be0")
    s = ""
    for k in range(13):
        r, c = divmod(k, 3)
        x = (c - 1) * 200 + (0 if k < 12 else 200)
        s += f'<g transform="translate({x},{-440 + r * 112}) scale(.335)">{_semi(cab=cs[k % 5], mark=pn)}</g>'
    return s
# ---- m12: half your money disappears every night ----
def empty_wallet():
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round"><rect x="-170" y="-110" width="340" height="230" rx="26" fill="#8a5a34"/>'
            '<path d="M-170 -60 L170 -60" stroke-width="6"/><rect x="-150" y="-150" width="300" height="80" rx="14" fill="#a8703f"/>'
            '<rect x="60" y="-10" width="130" height="70" rx="20" fill="#6e4426"/><circle cx="150" cy="25" r="12" fill="#e2c24a"/>'
            '<path d="M-150 90 L150 90" stroke="#6e4426" stroke-width="6" stroke-dasharray="14 10"/></g>'
            '<g stroke="#111" stroke-width="6" stroke-linejoin="round" transform="translate(-40,-230)"><ellipse rx="16" ry="30" fill="#b9b2a4"/>'
            '<path d="M-10 -10 C-70 -60 -90 10 -12 12 Z M10 -10 C70 -60 90 10 12 12 Z" fill="#d8d1c2"/></g>'
            '<g fill="none" stroke="#111" stroke-width="5" stroke-linecap="round"><path d="M-120 -200 q12 -14 24 0 q12 14 24 0"/><path d="M40 -250 q12 -14 24 0 q12 14 24 0"/></g>')
# ---- m13: how much space your money takes up ----
def pocket_cash():
    """jeans pocket with a banded wad of $100s sticking out"""
    return (_wad(-10, -150, -12, 2.0) + _wad(30, -120, 8, 2.0)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-190 -120 L190 -120 L190 150 Q190 200 140 200 L-140 200 Q-190 200 -190 150 Z" fill="#3b6fc4"/>'
            '<path d="M-150 -120 C-150 0 150 0 150 -120" fill="#2c579e"/><path d="M-160 -100 C-150 20 150 20 160 -100" fill="none" stroke="#f2b84a" stroke-width="6" stroke-dasharray="14 8"/>'
            '<path d="M-176 170 L176 170" stroke="#f2b84a" stroke-width="6" stroke-dasharray="14 8"/><circle cx="150" cy="-80" r="14" fill="#d9a52a"/></g>')
def cash_lunchbox():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-70 -150 L-70 -200 Q-70 -230 -40 -230 L40 -230 Q70 -230 70 -200 L70 -150" fill="none" stroke-width="26"/>'
            '<path d="M-70 -150 L-70 -200 Q-70 -230 -40 -230 L40 -230 Q70 -230 70 -200 L70 -150" fill="none" stroke="#f2c230" stroke-width="10"/>'
            '<rect x="-200" y="-150" width="400" height="80" rx="20" fill="#e8463a"/></g>' + _wads(-180, 180, 140, 4, 3, 1.1)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-200 -70 L200 -70 L200 140 Q200 170 170 170 L-170 170 Q-200 170 -200 140 Z" fill="none"/>'
            '<path d="M-200 -70 L-200 140 Q-200 170 -170 170 L170 170 Q200 170 200 140 L200 -70" fill="none" stroke="#e8463a" stroke-width="0"/>'
            '<rect x="-30" y="-90" width="60" height="40" rx="8" fill="#f2c230"/></g>'
            '<path d="M-205 -70 L-205 145 Q-205 175 -170 175 L170 175 Q205 175 205 145 L205 -70" fill="none" stroke="#e8463a" stroke-width="18"/>'
            '<path d="M-214 -70 L-214 150 Q-214 184 -170 184 L170 184 Q214 184 214 150 L214 -70" fill="none" stroke="#111" stroke-width="5"/>')
def cash_cooler():
    return (_heap(-190, 190, -110, 100, 8)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-240 -120 L240 -120 L220 200 Q218 220 198 220 L-198 220 Q-218 220 -220 200 Z" fill="#2f9be0"/>'
            '<rect x="-260" y="-150" width="520" height="50" rx="14" fill="#f4f4f4"/><path d="M-200 -20 L200 -20" stroke="#1d6fa8" stroke-width="10"/>'
            '<rect x="-120" y="40" width="240" height="90" rx="16" fill="#f4f4f4"/><path d="M-250 -60 C-300 -60 -300 20 -232 20 M250 -60 C300 -60 300 20 232 20" fill="none" stroke-width="16"/></g>'
            '<text x="0" y="104" text-anchor="middle" font-family="Arial Black" font-size="56" fill="#2f9be0">$$$</text>')
def cash_minifridge():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-190" y="-260" width="380" height="460" rx="24" fill="#e6ebf0"/>'
            '<rect x="-160" y="-230" width="320" height="400" fill="#bfe3ff"/></g>'
            + _wads(-156, 156, -100, 3, 3, 1.05) + _wads(-156, 156, 166, 3, 3, 1.05)
            + '<path d="M-160 -100 L160 -100" stroke="#111" stroke-width="9"/>'
            '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M190 -260 L290 -300 L290 230 L190 200 Z" fill="#cfd6de"/><path d="M270 -200 L270 -60" stroke-width="12"/>'
            '<rect x="-170" y="200" width="50" height="26" fill="#2b2b35"/><rect x="120" y="200" width="50" height="26" fill="#2b2b35"/></g>')
def cash_pallet():
    """one wooden pallet stacked waist-high with bundles (front + top + side faces)"""
    rows = "".join(f'<path d="M-250 {y} L170 {y}" stroke="#4f9a55" stroke-width="4"/>' for y in range(-300, 0, 30))
    cols = "".join(f'<path d="M{x} -330 L{x} 0" stroke="#4f9a55" stroke-width="4"/>' for x in range(-180, 170, 70))
    return ('<g stroke="#111" stroke-width="8" stroke-linejoin="round">'
            '<path d="M-270 0 L190 0 L190 60 L-270 60 Z" fill="#c9924f"/><path d="M190 0 L280 -70 L280 -10 L190 60 Z" fill="#a8743a"/>'
            '<rect x="-250" y="20" width="60" height="40" fill="#7a5226" stroke-width="5"/><rect x="-60" y="20" width="60" height="40" fill="#7a5226" stroke-width="5"/><rect x="120" y="20" width="60" height="40" fill="#7a5226" stroke-width="5"/>'
            '<path d="M-250 -330 L-160 -400 L260 -400 L170 -330 Z" fill="#b6e6ad"/><path d="M170 -330 L260 -400 L260 -70 L170 0 Z" fill="#5faa62"/>'
            '<rect x="-250" y="-330" width="420" height="330" fill="#8fd08a"/></g>' + rows + cols
            + '<rect x="-250" y="-330" width="420" height="330" fill="none" stroke="#111" stroke-width="8"/>'
            '<rect x="-60" y="-330" width="40" height="330" fill="#f2d98a" stroke="#111" stroke-width="5"/>')
def cash_truck():
    """small box moving truck, back open, packed with cash"""
    w = "".join(f'<circle cx="{x}" cy="150" r="46" fill="#2b2b35" stroke="#111" stroke-width="9"/><circle cx="{x}" cy="150" r="17" fill="#ccc" stroke="#111" stroke-width="5"/>' for x in (-200, 180))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-300" y="110" width="580" height="24" fill="#555"/>'
            '<path d="M150 120 L150 -60 L240 -60 L290 30 L300 120 Z" fill="#f2c230"/><path d="M172 -40 L230 -40 L266 30 L172 30 Z" fill="#bfe3ff" stroke-width="6"/>'
            '<rect x="-310" y="-250" width="460" height="370" rx="10" fill="#f4f4f4"/><rect x="-286" y="-226" width="412" height="322" fill="#3a3f4b"/></g>'
            + _wads(-282, 122, 94, 7, 4, 1.0) + w
            + '<rect x="-286" y="-226" width="412" height="322" fill="none" stroke="#111" stroke-width="8"/>')
def cash_studio():
    """cutaway of a small apartment room crammed floor to ceiling with cash"""
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-300 -230 L0 -400 L300 -230 Z" fill="#e8463a"/>'
            '<rect x="-270" y="-230" width="540" height="430" fill="#f2e2c4"/><rect x="-240" y="-200" width="480" height="380" fill="#3a3f4b"/></g>'
            + _wads(-236, 236, 176, 8, 5, 1.0)
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-240" y="-200" width="480" height="380" fill="none"/>'
            '<rect x="150" y="-170" width="70" height="80" fill="#bfe3ff" stroke-width="6"/><rect x="-300" y="190" width="600" height="26" fill="#8a5a34"/></g>')
def cash_pool():
    """swimming pool (lane ropes) heaped with cash instead of water"""
    lanes = "".join(f'<path d="M{-300+k*24} {-40+k*0} L{-300+k*24} -40" />' for k in range(0))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-330 -60 L330 -60 L380 150 L-380 150 Z" fill="#7fd0f0"/>'
            '<path d="M-310 -40 L310 -40 L352 130 L-352 130 Z" fill="#3a8fd0"/></g>'
            + _heap(-330, 330, 110, 150, 11, 1.1)
            + "".join(f'<path d="M{-352+70*k} 132 L{-310+62*k} -40" stroke="#f2c230" stroke-width="7" stroke-dasharray="16 10" opacity="0.9"/>' for k in range(1, 10, 2))
            + '<g stroke="#111" stroke-width="8"><path d="M300 -60 L300 -210 Q300 -240 270 -240 M360 -60 L360 -210 Q360 -240 330 -240" fill="none" stroke-width="14"/>'
            '<path d="M300 -170 L360 -170 M300 -120 L360 -120" stroke-width="10"/></g>' + lanes)
def cash_field():
    """a football field buried in a cash pile taller than the little person standing next to it"""
    yard = "".join(f'<path d="M{-380+76*k} 150 L{-300+60*k} 20" stroke="#fff" stroke-width="6"/>' for k in range(11))
    person = ('<g transform="translate(330,40) scale(0.42)" fill="none" stroke-linecap="round"><path d="M0 -330 L0 -150 M0 -300 L-70 -200 M0 -300 L70 -200 M0 -150 L-40 0 M0 -150 L40 0" stroke="#111" stroke-width="40"/>'
              '<path d="M0 -330 L0 -150 M0 -300 L-70 -200 M0 -300 L70 -200 M0 -150 L-40 0 M0 -150 L40 0" stroke="#efefef" stroke-width="24"/><circle cx="0" cy="-390" r="62" fill="#efefef" stroke="#111" stroke-width="10"/></g>')
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-300 20 L300 20 L400 150 L-400 150 Z" fill="#4cb85a"/></g>' + yard
            + _heap(-330, 280, 60, 190, 12, 1.05) + _heap(-260, 200, -40, 160, 9, 1.0)
            + '<path d="M370 -150 L370 -20 M390 -150 L390 -20" stroke="#f2c230" stroke-width="12"/><path d="M370 -150 L370 -20 M390 -150 L390 -20" stroke="#111" stroke-width="3" fill="none"/>'
            + person + '<path d="M300 -150 L300 40" stroke="#e8463a" stroke-width="8" stroke-dasharray="14 8"/>')
# ---- m15: $1 for every heartbeat ----
def heart():
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round">'
            '<path d="M0 150 C-60 100 -190 20 -190 -70 C-190 -140 -130 -180 -80 -180 C-40 -180 -10 -155 0 -120 '
            'C10 -155 40 -180 80 -180 C130 -180 190 -140 190 -70 C190 20 60 100 0 150 Z" fill="#ff3b5c"/>'
            '<path d="M-130 -90 C-130 -125 -105 -145 -80 -145" fill="none" stroke="#ffb3c1" stroke-width="18" stroke-linecap="round"/>'
            '<path d="M-230 -20 L-110 -20 L-80 -80 L-40 60 L0 -60 L30 10 L230 10" fill="none" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>'
            '</g>')
# ---- m16: $1 million in pennies ----
def _pc(x, y, s=0.32):
    return f'<g transform="translate({x},{y}) scale({s})">{penny()}</g>'
def penny_pile():
    """a little heap of pennies (100 of them = $1)"""
    pts = [(-150, 90), (-75, 96), (0, 92), (75, 96), (150, 90), (-112, 36), (-38, 40), (38, 38), (112, 36), (-75, -18), (0, -16), (75, -18), (-36, -70), (36, -68), (0, -120)]
    return "".join(_pc(x, y, 0.34) for x, y in pts)
def penny_jar():
    """a big glass jar stuffed with pennies"""
    coins = "".join(_pc(-110 + 55 * c + (27 if r % 2 else 0), 170 - 50 * r, 0.24) for r in range(7) for c in range(4 if r % 2 else 5))
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-150 -170 L150 -170 L170 -120 L170 200 Q170 230 140 230 L-140 230 Q-170 230 -170 200 L-170 -120 Z" fill="#e4f5ff"/></g>'
            + coins +
            '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M-150 -170 L150 -170 L170 -120 L170 200 Q170 230 140 230 L-140 230 Q-170 230 -170 200 L-170 -120 Z" fill="none"/>'
            '<rect x="-130" y="-230" width="260" height="62" rx="12" fill="#e8463a"/><path d="M-130 -204 L130 -204" stroke-width="5"/>'
            '<path d="M-140 -100 L-140 150" stroke="#ffffff" stroke-width="16" stroke-linecap="round" opacity="0.8"/></g>')
def pandas2():
    return f'<g transform="translate(-130,0) scale(.62)">{panda()}</g><g transform="translate(150,30) scale(.62)">{panda()}</g>'
def whale():
    """a flat cartoon blue whale with a water spout"""
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round">'
            '<path d="M-40 -200 C-60 -250 -20 -270 -40 -310 M0 -200 C0 -250 0 -270 0 -320 M40 -200 C60 -250 20 -270 40 -310" fill="none" stroke="#7fd0f0" stroke-width="14" stroke-linecap="round"/>'
            '<path d="M-330 -20 C-330 -140 -200 -190 -40 -190 C120 -190 220 -120 260 -40 L330 -110 C350 -70 350 -10 320 20 C350 50 350 100 330 130 L250 60 C200 120 100 150 -60 150 C-230 150 -330 100 -330 -20 Z" fill="#3a7bd5"/>'
            '<path d="M-320 30 C-260 110 -120 130 40 110 C140 100 200 70 240 40 C200 110 100 150 -60 150 C-230 150 -320 100 -320 30 Z" fill="#bfe0ff"/>'
            + "".join(f'<path d="M{x} {y0} L{x+30} {y0+50}" stroke-width="5"/>' for x, y0 in ((-250, 70), (-190, 84), (-130, 92), (-70, 96), (-10, 96), (50, 90)))
            + '<path d="M-60 60 C-40 120 30 130 40 90 C0 90 -30 80 -60 60 Z" fill="#2c5fa8"/>'
            '<circle cx="-220" cy="-40" r="18" fill="#111"/><circle cx="-226" cy="-46" r="6" fill="#fff" stroke="none"/>'
            '<path d="M-330 20 C-300 30 -270 30 -250 20" fill="none" stroke-width="7" stroke-linecap="round"/></g>')
# ---- m17: carpet the world in $1 bills ----
_CLIP = [0]
def _tiles(x, y, w, h, bw=56, bh=24, clip=None):
    """a floor of little flat $1 bills (brick pattern) filling x,y,w,h, clipped to `clip` path (or the rect)"""
    _CLIP[0] += 1; cid = f"tc{_CLIP[0]}"
    cp = clip or f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>'
    s = f'<defs><clipPath id="{cid}">{cp}</clipPath></defs><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7fbf6e"/>'
    r = 0
    for yy in range(int(y), int(y + h) + bh, bh):
        off = (bw // 2) if r % 2 else 0
        for xx in range(int(x) - off, int(x + w) + bw, bw):
            s += (f'<rect x="{xx+1.5}" y="{yy+1.5}" width="{bw-3}" height="{bh-3}" rx="2" fill="#a9db92" stroke="#4f9a55" stroke-width="2.5"/>'
                  f'<ellipse cx="{xx+bw/2}" cy="{yy+bh/2}" rx="{bh*0.28}" ry="{bh*0.3}" fill="#d4efc6"/>')
        r += 1
    return s + '</g>'
def cash_rug():
    """a 1-square-meter mat made of $1 bills, with a little shoe on it for scale"""
    return ('<rect x="-230" y="-230" width="460" height="460" rx="8" fill="#111"/>' + _tiles(-222, -222, 444, 444, 74, 32)
            + '<rect x="-222" y="-222" width="444" height="444" fill="none" stroke="#111" stroke-width="9"/>'
            '<g stroke="#111" stroke-width="8" stroke-linejoin="round" transform="translate(40,60)"><path d="M-110 40 L-110 -20 Q-110 -50 -80 -50 L-20 -50 Q10 -10 80 0 Q120 6 120 40 Z" fill="#e8463a"/>'
            '<path d="M-118 40 L128 40 L128 60 L-118 60 Z" fill="#f4f4f4"/><path d="M-60 -30 L-40 -10 M-40 -40 L-20 -18" stroke-width="6"/></g>')
def cash_bedroom():
    """a small bedroom whose floor is carpeted in bills: bed + lamp"""
    return ('<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-290" y="-300" width="580" height="250" fill="#f2e2c4"/>'
            '<rect x="130" y="-250" width="110" height="110" fill="#bfe3ff" stroke-width="7"/><path d="M185 -250 L185 -140 M130 -195 L240 -195" stroke-width="5"/></g>'
            + _tiles(-290, -50, 580, 260, 60, 26, '<path d="M-290 -50 L290 -50 L290 210 L-290 210 Z"/>')
            + '<g stroke="#111" stroke-width="9" stroke-linejoin="round"><rect x="-290" y="-300" width="580" height="510" fill="none"/>'
            '<rect x="-250" y="-170" width="40" height="230" rx="8" fill="#8a5a34"/><rect x="-250" y="-40" width="330" height="90" rx="14" fill="#4a6fb0"/>'
            '<rect x="-210" y="-80" width="90" height="50" rx="16" fill="#f4f4f4"/><rect x="-120" y="-58" width="200" height="40" rx="10" fill="#6f8ed0"/>'
            '<rect x="-240" y="50" width="20" height="40" fill="#8a5a34"/><rect x="60" y="50" width="20" height="40" fill="#8a5a34"/>'
            '<rect x="150" y="-20" width="80" height="70" fill="#c9924f"/><path d="M190 -20 L190 -70" stroke-width="7"/><path d="M160 -70 L220 -70 L205 -120 L175 -120 Z" fill="#f2c230"/></g>')
def cash_apartment():
    """top-down floor plan of an apartment, every room carpeted in bills"""
    walls = '<path d="M-300 -260 L300 -260 L300 240 L-300 240 Z M-300 -10 L-60 -10 M60 -260 L60 70 M60 70 L300 70 M-120 -10 L-120 240" fill="none" stroke="#111" stroke-width="18" stroke-linejoin="round"/>'
    gaps = '<path d="M-60 -10 L0 -10 M60 -40 L60 20 M-120 120 L-120 180" stroke="#a9db92" stroke-width="22"/>'
    return (_tiles(-300, -260, 600, 500, 58, 25) + walls + gaps
            + '<g stroke="#111" stroke-width="7" stroke-linejoin="round"><rect x="-270" y="-230" width="180" height="120" rx="14" fill="#4a6fb0"/><rect x="-262" y="-222" width="60" height="40" rx="10" fill="#f4f4f4"/>'
            '<rect x="100" y="-220" width="170" height="70" rx="16" fill="#e8463a"/><rect x="140" y="-130" width="90" height="60" rx="8" fill="#c9924f"/>'
            '<rect x="90" y="110" width="80" height="100" rx="10" fill="#f4f4f4"/><circle cx="240" cy="160" r="40" fill="#bfe3ff"/></g>')
def _court(x, y, sc=1.0):
    return (f'<g transform="translate({x},{y}) scale({sc})">' + _tiles(-250, -135, 500, 270, 50, 22)
            + '<g fill="none" stroke="#ffffff" stroke-width="8"><rect x="-235" y="-120" width="470" height="240"/><path d="M0 -120 L0 120"/><circle r="40"/>'
            '<rect x="-235" y="-45" width="90" height="90"/><rect x="145" y="-45" width="90" height="90"/>'
            '<path d="M-235 -105 A110 110 0 0 1 -235 105 M235 -105 A110 110 0 0 0 235 105"/></g>'
            '<rect x="-250" y="-135" width="500" height="270" fill="none" stroke="#111" stroke-width="9"/>'
            '<circle cx="-222" cy="0" r="12" fill="#e8742a" stroke="#111" stroke-width="5"/><circle cx="222" cy="0" r="12" fill="#e8742a" stroke="#111" stroke-width="5"/></g>')
def cash_courts():
    """two basketball courts, every inch covered in bills"""
    return _court(-20, -160, 0.95) + _court(20, 140, 0.95)
def cash_soccer():
    """a soccer pitch whose 'grass' is all $1 bills"""
    return (_tiles(-330, -210, 660, 420, 52, 22)
            + '<g fill="none" stroke="#ffffff" stroke-width="9"><rect x="-310" y="-190" width="620" height="380"/><path d="M0 -190 L0 190"/><circle r="66"/>'
            '<rect x="-310" y="-100" width="100" height="200"/><rect x="210" y="-100" width="100" height="200"/>'
            '<rect x="-310" y="-46" width="40" height="92"/><rect x="270" y="-46" width="40" height="92"/></g>'
            '<rect x="-330" y="-210" width="660" height="420" fill="none" stroke="#111" stroke-width="9"/>'
            '<g stroke="#111" stroke-width="6"><rect x="-346" y="-34" width="16" height="68" fill="#f4f4f4"/><rect x="330" y="-34" width="16" height="68" fill="#f4f4f4"/></g>'
            '<g transform="translate(90,70)" stroke="#111" stroke-width="6"><circle r="30" fill="#f4f4f4"/><path d="M0 -12 L11 -4 L7 10 L-7 10 L-11 -4 Z" fill="#111"/></g>')
def _tree(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="#111" stroke-width="7"><rect x="-10" y="0" width="20" height="44" fill="#8a5a34"/>'
            '<circle cx="0" cy="-20" r="44" fill="#2f9a4a"/><circle cx="-16" cy="-34" r="12" fill="#5cc26e" stroke="none"/></g>')
def _park(tag):
    blob = '<path d="M-320 -170 L300 -230 L330 150 L-300 210 Z"/>'
    trees = "".join(_tree(x, y, 0.8) for x, y in ((-220, -110), (-60, -150), (150, -160), (240, -40), (-250, 90), (-100, 20), (60, -10), (200, 110), (-20, 150)))
    pond = '<ellipse cx="60" cy="90" rx="90" ry="40" fill="#4fb3e8" stroke="#111" stroke-width="7"/>'
    return (_tiles(-330, -240, 670, 460, 52, 22, blob)
            + '<path d="M-320 -170 L300 -230 L330 150 L-300 210 Z" fill="none" stroke="#111" stroke-width="10" stroke-linejoin="round"/>'
            + '<path d="M-300 40 C-120 -40 120 60 320 -60" fill="none" stroke="#f2d98a" stroke-width="16"/>' + pond + trees
            + f'<g transform="translate(250,-250)"><circle r="78" fill="#e8463a" stroke="#111" stroke-width="8"/>'
              f'<text x="0" y="22" text-anchor="middle" font-family="Arial Black" font-size="{64 if len(tag) < 3 else 52}" fill="#fff">{tag}</text></g>')
def cash_park3(): return _park("x3")
def cash_park30(): return _park("x30")
def cash_state():
    """a small, generic coastal state shape carpeted in bills, with a 'x1.6' badge"""
    shape = '<path d="M-90 -300 L60 -300 L70 -200 L140 -120 L200 -20 L260 60 L250 160 L280 260 L-120 260 L-110 120 L-150 0 L-130 -150 Z"/>'
    return ('<rect x="-330" y="-320" width="660" height="600" rx="30" fill="#4fb3e8" stroke="#111" stroke-width="8"/>'
            '<path d="M-330 -320 L-60 -320 L-130 -150 L-150 0 L-110 120 L-120 280 L-330 280 Z" fill="#e9dcb8" stroke="#111" stroke-width="6"/>'
            + _tiles(-160, -310, 450, 580, 48, 21, shape)
            + '<path d="M-90 -300 L60 -300 L70 -200 L140 -120 L200 -20 L260 60 L250 160 L280 260 L-120 260 L-110 120 L-150 0 L-130 -150 Z" fill="none" stroke="#111" stroke-width="10" stroke-linejoin="round"/>'
            '<g transform="translate(-210,-200)"><circle r="82" fill="#e8463a" stroke="#111" stroke-width="8"/>'
            '<text x="0" y="20" text-anchor="middle" font-family="Arial Black" font-size="54" fill="#fff">x1.6</text></g>')
