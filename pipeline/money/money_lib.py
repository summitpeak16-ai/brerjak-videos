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
def pallets(n):
    s = ''
    for k in range(n):
        x = -260 + (k % 4) * 140 + (k // 4) * 40
        y = -(k // 4) * 60
        s += (f'<g transform="translate({x},{y})" stroke="#111" stroke-width="5"><rect x="0" y="-560" width="130" height="560" fill="#9aa486"/>'
              f'<path d="M0 -560 L30 -590 L160 -590 L130 -560 Z" fill="#b6bfa0"/><path d="M130 0 L160 -30 L160 -590 L130 -560 Z" fill="#7e876c"/>'
              + "".join(f'<path d="M0 {-y2} L130 {-y2}" stroke="#87906f" stroke-width="2"/>' for y2 in range(20, 560, 20)) + '</g>')
    return s
def coin_clock(label):
    return (f'<g transform="translate(540,1380)"><rect x="-230" y="-60" width="460" height="100" rx="50" fill="#ffffff" stroke="#111" stroke-width="7"/>'
            f'<text x="0" y="12" text-anchor="middle" font-family="Arial Black" font-size="46" fill="#111">⏱ {label}</text></g>')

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
        s += coin_clock(s_["label"])
    shown = s_.get("show") or money(cnt)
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
