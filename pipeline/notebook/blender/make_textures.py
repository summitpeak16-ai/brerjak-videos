"""Textures for the Blender desk scene: walnut desk (full frame) and the grid paper page (with spiral holes)."""
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nb_lib import W, HGT, PAGE_X0, PAGE_Y0, PAGE_X1, PAGE_Y1
out = sys.argv[1]
rng = np.random.default_rng(7)
y, x = np.mgrid[0:HGT, 0:W].astype(np.float32)
warp = np.sin(y / 140.0 + np.sin(x / 90.0) * 1.3) * 9 + np.sin(y / 37.0) * 2
grain = np.sin((x + warp) / 5.5) * 0.5 + np.sin((x + warp * 1.7) / 2.3) * 0.25
noise = np.array(Image.fromarray(rng.normal(0, 1, (HGT // 4, W // 4)).astype(np.float32)).resize((W, HGT), Image.BICUBIC))
t = 0.55 + 0.10 * grain + 0.05 * noise - ((x // 270) % 2) * 0.05
img = np.array([118, 70, 40], np.float32)[None, None, :] * t[..., None] * 1.25
img[(np.abs((x % 270)) < 2)] *= 0.55
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(f"{out}/desk.png")
pw, ph = PAGE_X1 - PAGE_X0, PAGE_Y1 - PAGE_Y0
paper = np.full((ph, pw, 3), [251, 250, 245], np.float32) + rng.normal(0, 2.0, (ph, pw))[..., None]
py, px = np.mgrid[0:ph, 0:pw]
grid = (((px + 6) % 30) < 2) | (((py + 10) % 30) < 2)
paper[grid] = paper[grid] * 0.80 + np.array([150, 185, 220]) * 0.20
im = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(im)
for yy in range(30, ph - 20, 44):
    d.ellipse([16, yy - 8, 32, yy + 8], fill=(70, 62, 55))
im.save(f"{out}/paper.png")
print("ok")
