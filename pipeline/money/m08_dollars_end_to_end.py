"""Money Short #08 — '$1 bills laid end to end'. python3 m08_dollars_end_to_end.py [stills]
FACTS (checked 2026-12-19): a US bill is 6.14 in long (2.61 x 6.14 in). School buses are at most ~45 ft long; the Great Pyramid
was built 481 ft tall. Earth's circumference 24,901 mi; Moon average distance 238,855 mi; Sun average distance ~93 million mi.
MATH (6.14 in per $1; 63,360 in per mile):
  $1 = 6.14 in    $100 = 614 in = 51.2 ft    $1,000 = 511.7 ft    $10,000 = 5,117 ft = 0.97 mi
  $1M = 96.9 mi (~90 min drive at 65 mph)    $10M = 969 mi (~2 h flight at ~500 mph)
  Around the Earth: 24,901 x 63,360 / 6.14 = $256,961,000 (~$257M)
  To the Moon: 238,855 x 63,360 / 6.14 = $2,464,826,000 (~$2.5B)
  $1 trillion = 96,906,566 mi > 93 million mi to the Sun"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

L, MI = 6.14, 63360
assert round(100 * L / 12, 1) == 51.2 and round(1000 * L / 12, 1) == 511.7 and round(10**4 * L / MI, 2) == 0.97
assert round(10**6 * L / MI, 1) == 96.9 and round(10**7 * L / MI) == 969
assert round(24901 * MI / L / 1e6) == 257 and round(238855 * MI / L / 1e9, 2) == 2.46 and 10**12 * L / MI > 93e6

TITLE = "$1 bills laid end to end"
SC = [dict(label="6 INCHES", amount=1, item=bill, place=(680, 720, 0.95), caption="lay $1 bills end to end...",
           line="If you laid one dollar bills end to end, one dollar is just six inches long."),
      dict(label="51 FEET", amount=100, item=bus, place=(660, 820, 1.0), caption="$100: longer than a bus.",
           line="A hundred dollars is longer than a school bus."),
      dict(label="512 FEET", amount=1000, item=pyramid, place=(680, 860, 1.05), caption="$1,000: taller than a pyramid.",
           line="A thousand dollars, standing up, is taller than the Great Pyramid."),
      dict(label="ALMOST 1 MILE", amount=10000, item=sneakers, place=(680, 850, 1.1), caption="$10,000: almost a mile.",
           line="Ten thousand dollars, almost a mile."),
      dict(label="97 MILES", amount=10**6, item=car, place=(660, 860, 1.1), caption="$1 million: a 90 minute drive.",
           line="One million dollars stretches ninety seven miles. A ninety minute drive."),
      dict(label="969 MILES", amount=10**7, item=jet, place=(600, 560, 1.0), caption="$10 million: a 2 hour flight.",
           line="Ten million, a two hour flight."),
      dict(label="24,901 MILES", amount=257000000, item=earth, place=(680, 760, 1.2), caption="$257M: around the WHOLE Earth.",
           line="About two hundred fifty seven million wraps all the way around the Earth."),
      dict(label="238,855 MILES", amount=2464826000, item=moon_stack, place=(650, 960, 1.0), caption="$2.5 billion: to the MOON.",
           line="About two and a half billion reaches the moon."),
      dict(label="96.9M MILES", amount=10**12, item=None, caption="$1 trillion goes past the SUN.",
           line="And one trillion dollars goes past the sun. If you laid one dollar bills end to")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m08", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m08-dollars-end-to-end.mp4", "/home/claude/short/money/work_m08")
