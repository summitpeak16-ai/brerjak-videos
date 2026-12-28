"""Splits the user's real hand into rig parts for an articulated arm:
  hand_part.png  - hand (no sleeve) holding the red pen; tip + wrist pivot printed
  sleeve.png     - a long straight sweater sleeve (cuff at the top), pointing straight down
python3 make_arm_parts.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
S = 0.45
c = Image.open("hand_cutout.png").convert("RGBA"); W0, H0 = c.size
a = np.array(c); cut = 1780
xs = np.where(a[cut, :, 3] > 128)[0]; x0, x1 = xs.min(), xs.max()
wrist = np.array([(x0 + x1) / 2, cut], float)
hand = Image.fromarray(a[:cut + 60], "RGBA")
rgb = ImageEnhance.Brightness(hand.convert("RGB")).enhance(1.12); rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
hand = Image.merge("RGBA", (*rgb.split(), hand.split()[3]))
# fade the bottom 60 px so the cuff can overlap it cleanly
al = np.array(hand.split()[3]).astype(np.float32); al[cut:] *= np.linspace(1, 0, al.shape[0] - cut)[:, None]
hand.putalpha(Image.fromarray(al.astype(np.uint8)))
PAD = 400
CW, CH = W0 + 2 * PAD, cut + 60 + PAD
pinch = np.array([220 + PAD, 800 + PAD], float); u = np.array([580, -240], float); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]])
tip = pinch - u * 150
def P(t_, o): return tuple(tip + u * t_ + n * o)
pen = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(pen); R = 44
d.polygon([P(0, 0), P(95, -R * .55), P(95, R * .55)], fill=(205, 200, 190, 255))
d.polygon([P(0, -3), P(30, -12), P(30, 12), P(0, 3)], fill=(40, 40, 40, 255))
d.polygon([P(95, -R * .6), P(340, -R), P(340, R), P(95, R * .6)], fill=(32, 32, 34, 255))
for t_ in range(120, 330, 26): d.line([P(t_, -R * .8), P(t_, R * .8)], fill=(60, 60, 64, 255), width=5)
d.polygon([P(340, -R), P(1720, -R), P(1720, R), P(340, R)], fill=(206, 30, 36, 255))
d.polygon([P(340, -R * .75), P(1720, -R * .75), P(1720, -R * .25), P(340, -R * .25)], fill=(240, 90, 90, 255))
d.polygon([P(340, R * .45), P(1720, R * .45), P(1720, R), P(340, R)], fill=(150, 18, 22, 255))
d.polygon([P(1720, -R), P(1790, -R * .85), P(1790, R * .85), P(1720, R)], fill=(120, 14, 18, 255))
d.polygon([P(1300, -R - 4), P(1700, -R - 4), P(1700, -R - 30), P(1320, -R - 26)], fill=(235, 235, 238, 255))
pen = pen.filter(ImageFilter.GaussianBlur(1.2))
hc = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); hc.paste(hand, (PAD, PAD))
part = Image.alpha_composite(pen, hc)
part.resize((int(CW * S), int(CH * S)), Image.LANCZOS).save("hand_part.png")
wr = (wrist + PAD) * S
print("tip", round(float(tip[0]) * S, 1), round(float(tip[1]) * S, 1), "wrist", round(float(wr[0]), 1), round(float(wr[1]), 1),
      "wrist_width", round((x1 - x0) * S, 1))
# sleeve strip: width at the cuff = wrist width + margin, widening slightly; cuff at the top
ww = (x1 - x0) * S + 34
L, Wd = 1700, int(ww + 120)
yy, xx = np.mgrid[0:L, 0:Wd].astype(np.float32)
hw = ww / 2 + 0.05 * yy
t = (xx - Wd / 2) / hw
top = 8 * t ** 2
inside = (np.abs(t) < 1) & (yy >= top)
shade = 0.62 + 0.38 * np.sqrt(np.clip(1 - t ** 2, 0, 1))
nz = np.random.default_rng(3).normal(0, 0.03, (L, Wd)).astype(np.float32)
cuff = yy < 52
col = np.where(cuff[..., None], np.array([236, 236, 232], np.float32), np.array([34, 86, 62], np.float32)) * (shade + nz)[..., None]
col[((xx - Wd / 2) % 7 < 1.5) & cuff] *= 0.88
# a few soft fabric folds
for f0 in (260, 520, 900):
    band = np.exp(-((yy - f0 - 30 * t) / 18) ** 2) * 0.10
    col *= (1 - band)[..., None]
edge = np.clip((1 - np.abs(t)) * hw / 2.5, 0, 1) * np.clip((yy - top) / 1.5, 0, 1)
Image.fromarray(np.dstack([np.clip(col, 0, 255), np.where(inside, edge * 255, 0)]).astype(np.uint8), "RGBA").save("sleeve.png")
print("sleeve", Wd, L)
