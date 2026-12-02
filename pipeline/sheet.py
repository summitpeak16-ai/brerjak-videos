FUR, FUR_SH, INNER, SUIT, SUIT_SH = "#ece7de", "#c9c1b2", "#e9a3a8", "#26262e", "#17171c"

EAR_L = '<path d="M-62 -80 C-100 -180 -92 -310 -58 -338 C-28 -356 -12 -260 -22 -80 Z" fill="%s"/><path d="M-52 -115 C-76 -190 -72 -275 -54 -302 C-40 -288 -36 -200 -38 -115 Z" fill="%s" stroke="none"/>' % (FUR, INNER)
EAR_R_BENT = '<path d="M20 -80 C14 -175 30 -260 62 -290 C92 -315 142 -310 152 -278 C122 -274 92 -260 77 -228 C62 -188 57 -135 60 -80 Z" fill="%s"/><path d="M36 -115 C36 -178 52 -238 77 -264 C97 -279 120 -284 132 -278 C102 -264 72 -230 62 -190 C54 -158 50 -135 50 -115 Z" fill="%s" stroke="none"/>' % (FUR, INNER)
EAR_R_UP = '<path d="M62 -80 C100 -180 92 -310 58 -338 C28 -356 12 -260 22 -80 Z" fill="%s"/><path d="M52 -115 C76 -190 72 -275 54 -302 C40 -288 36 -200 38 -115 Z" fill="%s" stroke="none"/>' % (FUR, INNER)

BODY = ('<path d="M-160 230 C-150 165 -110 125 -55 112 L55 112 C110 125 150 165 160 230 Z" fill="%s"/>'
        '<path d="M100 135 C130 160 150 195 160 230 L105 230 C110 200 110 165 100 135 Z" fill="%s" stroke="none"/>'
        '<path d="M-48 113 L0 200 L48 113 Z" fill="#fff"/>'
        '<path d="M-55 112 L-8 205 L-52 170 L-92 132 Z" fill="#3a3a46"/><path d="M55 112 L8 205 L52 170 L92 132 Z" fill="#3a3a46"/>'
        '<path d="M-40 118 C-28 180 28 180 40 118" fill="none" stroke="#111" stroke-width="12"/>'
        '<path d="M-40 118 C-28 180 28 180 40 118" fill="none" stroke="#f2c230" stroke-width="6" stroke-dasharray="9 5"/>') % (SUIT, SUIT_SH)

HEAD = ('<ellipse cx="0" cy="0" rx="102" ry="112" fill="%s"/>'
        '<path d="M40 -105 C85 -85 102 -45 102 0 C102 60 70 105 20 112 C60 75 72 35 70 -5 C68 -50 60 -85 40 -105 Z" fill="%s" stroke="none"/>'
        '<ellipse cx="0" cy="0" rx="102" ry="112" fill="none"/>'
        '<path d="M-70 -65 C-62 -85 -45 -95 -30 -99" fill="none" stroke="#fff" stroke-width="8"/>') % (FUR, FUR_SH)

def cheeks(): return '<circle cx="-26" cy="48" r="32" fill="#fff" stroke-width="4"/><circle cx="26" cy="48" r="32" fill="#fff" stroke-width="4"/><path d="M-15 24 L15 24 L0 40 Z" fill="#e57f8a" stroke-width="4"/><path d="M-60 36 L-110 26 M-60 48 L-112 50 M60 36 L110 26 M60 48 L112 50" stroke-width="3"/>'
TEETH = '<rect x="-13" y="76" width="26" height="22" rx="3" fill="#fff" stroke-width="4"/><path d="M0 76 L0 98" stroke-width="3"/>'
def shades(y=-30, flash=False):
    s = '<path d="M-92 %d L92 %d" stroke-width="7"/><rect x="-86" y="%d" width="74" height="44" rx="14" fill="#141414"/><rect x="12" y="%d" width="74" height="44" rx="14" fill="#141414"/>' % (y, y, y-9, y-9)
    s += '<path d="M-70 %d L-50 %d M28 %d L48 %d" stroke="#fff" stroke-width="4" opacity="0.85"/>' % (y+3, y+3, y+3, y+3)
    if flash: s += '<path d="M60 %d L66 %d L80 %d L66 %d L60 %d L54 %d L40 %d L54 %d Z" fill="#fff" stroke-width="2"/>' % (y-30, y-16, y-10, y-4, y+10, y-4, y-10, y-16)
    return s
CARROT = '<path d="M42 72 L120 48 C132 46 136 66 126 72 Z" fill="#f69a22"/><path d="M70 66 L74 74 M92 58 L96 67" stroke-width="3"/><path d="M128 58 C140 44 150 44 158 48 M130 62 C146 58 156 62 160 68 M127 66 C138 72 144 80 146 88" fill="none" stroke="#3f9a3f" stroke-width="7"/>'

def face(kind):
    s = ""
    if kind == "smirk":
        s += cheeks() + '<path d="M-48 68 C-25 84 25 82 55 58" fill="none" stroke-width="4"/>' + TEETH + shades() + CARROT
    elif kind == "adjust":
        s += cheeks() + '<path d="M-48 68 C-25 84 25 82 55 58" fill="none" stroke-width="4"/>' + TEETH + shades(flash=True)
        s += '<path d="M60 -40 C80 -60 120 -52 125 -25 C128 -5 108 5 90 0 C75 -5 62 -20 60 -40 Z" fill="%s"/><path d="M75 -35 L100 -45 M80 -22 L108 -30" stroke-width="3"/>' % FUR
    elif kind == "alert":
        s += cheeks() + '<ellipse cx="0" cy="84" rx="14" ry="17" fill="#6b1f1f"/>' + shades()
        s += '<path d="M-118 -60 C-128 -40 -124 -26 -112 -26 C-100 -26 -100 -42 -118 -60 Z" fill="#6ec3f0" stroke-width="3"/>'
        s += '<path d="M-150 -120 L-130 -105 M-160 -80 L-135 -78 M150 -120 L130 -105 M160 -80 L135 -78" stroke-width="5"/>'
    elif kind == "panic":
        s += '<path d="M-72 -62 L-22 -82 M72 -62 L22 -82" stroke-width="6"/>'
        s += '<ellipse cx="-40" cy="-40" rx="24" ry="15" fill="#fff" stroke="#c0392b" stroke-width="5"/><ellipse cx="40" cy="-40" rx="24" ry="15" fill="#fff" stroke="#c0392b" stroke-width="5"/>'
        s += '<circle cx="-38" cy="-38" r="6" fill="#111" stroke="none"/><circle cx="38" cy="-38" r="6" fill="#111" stroke="none"/>'
        s += '<path d="M-48 -24 C-56 5 -46 30 -62 75 M48 -24 C56 5 46 30 62 75" fill="none" stroke="#6ec3f0" stroke-width="11"/>'
        s += shades(y=8)
        s += '<path d="M-15 38 L15 38 L0 52 Z" fill="#e57f8a" stroke-width="4"/>'
        s += '<path d="M-40 92 C-25 60 25 60 40 92 C28 114 -28 114 -40 92 Z" fill="#6b1f1f"/><path d="M-30 78 C-15 68 15 68 30 78" fill="none" stroke="#fff" stroke-width="7"/>'
        s += '<path d="M60 112 L95 102 L98 114 L64 124 Z" fill="#f69a22" transform="rotate(25 80 112)"/><path d="M108 130 L135 122 C146 120 148 136 138 140 L112 142 Z" fill="#f69a22" transform="rotate(-20 125 132)"/>'
    elif kind == "win":
        s += cheeks().replace('cy="48"', 'cy="40"') + '<path d="M-58 62 C-30 120 30 120 58 62 Z" fill="#fff" stroke-width="5"/><path d="M-50 75 L50 75 M-30 64 L-30 104 M0 64 L0 112 M30 64 L30 104" stroke-width="3"/>' + shades(flash=True)
        s += '<path d="M-140 -140 L-130 -115 M-165 -95 L-138 -95 M140 -140 L130 -115 M165 -95 L138 -95" stroke="#f2c230" stroke-width="7"/>'
    elif kind == "deadpan":
        s += cheeks() + '<path d="M-30 74 L30 74" stroke-width="5"/>' + TEETH.replace('y="76"', 'y="78"') + shades()
    return s

def rabbit(kind, x, y, sc, ears_up=False):
    ear_r = EAR_R_UP if ears_up else EAR_R_BENT
    return ('<g transform="translate(%d,%d) scale(%.2f)" stroke="#111" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
            % (x, y, sc)) + EAR_L + ear_r + BODY + HEAD + face(kind) + '</g>'

cells = [("smirk", "1 · THE SMIRK"), ("adjust", "2 · SHADES ADJUST"), ("alert", "3 · EAR ALERT"),
         ("panic", "4 · WOJAK PANIC"), ("win", "5 · CHAD WIN"), ("deadpan", "6 · DEADPAN STARE")]

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="1600" height="1000">',
       '<rect width="1600" height="1000" fill="#f7f3ea"/>',
       '<g font-family="Arial Black, Arial, sans-serif" font-weight="900" fill="#111">',
       '<text x="40" y="70" font-size="44">BRERJAK</text>',
       '<text x="42" y="104" font-size="17" fill="#555">CHARACTER SHEET · MAIN POSE + EXPRESSIONS</text></g>',
       '<line x1="590" y1="40" x2="590" y2="960" stroke="#111" stroke-width="3" stroke-dasharray="8 8"/>',
       # main pose panel
       '<circle cx="295" cy="560" r="230" fill="#111"/>',
       rabbit("smirk", 295, 560, 1.0)]
# palette
pal = [("#ECE7DE", "FUR"), ("#C9C1B2", "SHADOW"), ("#E9A3A8", "EAR"), ("#26262E", "SUIT"), ("#F2C230", "GOLD"), ("#F69A22", "CARROT")]
for i, (c, n) in enumerate(pal):
    x = 40 + i * 88
    out.append('<rect x="%d" y="860" width="70" height="50" rx="8" fill="%s" stroke="#111" stroke-width="4"/>' % (x, c))
    out.append('<text x="%d" y="935" font-family="Arial, sans-serif" font-weight="bold" font-size="13" text-anchor="middle" fill="#111">%s</text>' % (x + 35, n))
    out.append('<text x="%d" y="952" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#555">%s</text>' % (x + 35, c))
xs = [790, 1105, 1420]
for i, (k, label) in enumerate(cells):
    cx, cy = xs[i % 3], (370 if i < 3 else 800)
    out.append('<rect x="%d" y="%d" width="290" height="420" rx="18" fill="#fff" stroke="#111" stroke-width="3"/>' % (cx - 145, cy - 245))
    out.append(rabbit(k, cx, cy, 0.62, ears_up=(k == "alert")))
    out.append('<text x="%d" y="%d" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="20" text-anchor="middle" fill="#111">%s</text>' % (cx, cy + 162, label))
out.append('</svg>')
open('/home/claude/don_brer_sheet.svg', 'w').write("\n".join(out))
