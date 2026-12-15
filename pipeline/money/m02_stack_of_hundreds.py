"""Money Short #02 — 'A stack of $100 bills' . python3 m02_stack_of_hundreds.py [stills]
MATH: one US bill is 0.0043 in = 0.10922 mm thick (checked 2026-12-15). height = dollars / 100 * 0.10922 mm
  $10K 100 bills 1.09 cm (0.43 in)   $100K 10.9 cm (mug)        $1M 1.09 m (median 5-year-old ~1.09 m)
  $10M 10.9 m (3 storeys)            $100M 109 m (30 x 3.5 m = 105 m)   $1B 1.09 km (tallest building 828 m)
  $1T 1,092 km (space station orbits ~400 km: 2.7x)   $1Q 1,092,200 km = 2.84 x 384,400 km (moon, back, 84% there again)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

def mm(d): return d / 100 * 0.0043 * 25.4
assert mm(1e4) < 12.7 and 100 < mm(1e5) < 115 and abs(mm(1e6) - 1092.2) < .1
assert mm(1e8) / 1e3 > 105 and mm(1e9) / 1e3 > 1000 and mm(1e12) / 1e6 > 2 * 420
assert 2.8 < mm(1e15) / 1e6 / 384400 < 2.9

TITLE = "Stacking $100 bills"
SC = [dict(label="0.43 INCHES", amount=10**4, item=bundle, place=(660, 780, 1.1), caption="$10K: under half an inch.",
           line="If you stacked hundred dollar bills, ten thousand dollars is less than half an inch tall."),
      dict(label="4.3 INCHES", amount=10**5, item=mug_stack, place=(680, 960, 1.25), caption="$100K: a coffee mug.", line="One hundred thousand is as tall as a coffee mug."),
      dict(label="3 FT 7 IN", amount=10**6, item=kid_stack, place=(690, 1060, 1.1), caption="$1 million: a 5 year old kid.", line="One million is as tall as a five year old."),
      dict(label="36 FEET", amount=10**7, item=floors3_stack, place=(710, 1060, 1.2), caption="$10 million: a 3 story building.", line="Ten million, a three story building."),
      dict(label="358 FEET", amount=10**8, item=tower_stack, place=(710, 1060, 1.1), caption="$100 million: 30 stories.", line="One hundred million, a thirty story tower."),
      dict(label="3,583 FEET", amount=10**9, item=skyscraper_stack, place=(710, 1080, 1.0), caption="Taller than ANY building.", line="One billion is taller than any building on Earth."),
      dict(label="679 MILES", amount=10**12, item=space_stack, place=(660, 1020, 1.0), caption="Way past the space station.", line="One trillion goes way past the space station."),
      dict(label="678,662 MILES", amount=10**15, item=moon_stack, place=(650, 960, 1.0), caption="Moon. Back. Almost there again.",
           line="And one quadrillion dollars goes to the moon, back, and most of the way there again. If you stacked hundred dollar")]
for s_ in SC:
    s_["icon"] = "↕"  # heights, not times

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m02", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m02-stack-of-hundreds.mp4", "/home/claude/short/money/work_m02")
