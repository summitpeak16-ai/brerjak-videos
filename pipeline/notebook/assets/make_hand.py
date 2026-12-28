"""Builds hand_body.png from hand_cutout.png (the user's own hand, background removed with rembg):
adds a red pen in the grip, a green sweater sleeve, light colour correction; scaled for the 1080x1920 frame.
The shadow is NOT baked in (nb_lib draws a moving shadow). Prints the pen-tip position. python3 make_hand.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
c = Image.open("hand_cutout.png").convert("RGBA"); W0, H0 = c.size
a = np.array(c); cut = 1800
xs = np.where(a[cut, :, 3] > 128)[0]; x0, x1 = xs.min(), xs.max()
hand = Image.fromarray(a[:cut + 40], "RGBA")
rgb = ImageEnhance.Brightness(hand.convert("RGB")).enhance(1.12); rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
hand = Image.merge("RGBA", (*rgb.split(), hand.split()[3]))
PAD_L, PAD_T, PAD_R, EXT = 300, 400, 700, 2800
CW, CH = W0 + PAD_L + PAD_R, cut + PAD_T + EXT
y0 = cut - 60 + PAD_T; cx0 = (x0 + x1) / 2 + PAD_L; hw0 = (x1 - x0) / 2 + 38
yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32); dy = yy - y0
cx = cx0 + 0.33 * dy; hw = hw0 + 0.06 * np.clip(dy, 0, None); t = (xx - cx) / hw
top = y0 + 18 * t ** 2
inside = (dy >= 0) & (np.abs(t) < 1) & (yy >= top)
shade = 0.62 + 0.38 * np.sqrt(np.clip(1 - t ** 2, 0, 1))
nz = np.random.default_rng(3).normal(0, 0.035, (CH, CW)).astype(np.float32)
cuff = dy < 120
col = np.where(cuff[..., None], np.array([236, 236, 232], np.float32), np.array([34, 86, 62], np.float32)) * (shade + nz)[..., None]
col[((xx - cx) % 14 < 3) & cuff] *= 0.88
edge = np.clip((1 - np.abs(t)) * hw / 3, 0, 1) * np.clip((yy - top) / 2, 0, 1)
sleeve = Image.fromarray(np.dstack([np.clip(col, 0, 255), np.where(inside, edge * 255, 0)]).astype(np.uint8), "RGBA")
pinch = np.array([220 + PAD_L, 800 + PAD_T], float); u = np.array([580, -240], float); u /= np.linalg.norm(u); n = np.array([-u[1], u[0]])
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
handc = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); handc.paste(hand, (PAD_L, PAD_T))
body = Image.alpha_composite(Image.alpha_composite(pen, handc), sleeve)
S = 0.45
body.resize((int(CW * S), int(CH * S)), Image.LANCZOS).save("hand_body.png")
print("tip", round(float(tip[0]) * S, 1), round(float(tip[1]) * S, 1))
