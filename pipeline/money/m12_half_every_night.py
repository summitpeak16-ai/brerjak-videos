"""Money Short #12 — 'Half your money disappears every night'. python3 m12_half_every_night.py [stills]
MATH: start with $1,000,000,000; after n nights you have 1e9 / 2**n.
  day 1 $500,000,000   day 5 $31,250,000   day 10 $976,562.50   day 15 $30,517.58   day 20 $953.67
  day 25 $29.80   day 27 $7.45   day 28 $3.73   day 36 $0.0146 (still above a cent)   day 37 $0.0073 (less than 1 cent)
Checked 2026-12-21: new private jets ~$5M-$30M+ (so $31M buys one); cheapest new 2026 car starts ~$20,550 (so $30.5K buys one);
café latte ~$4.50-$6 (avg ~$5.54) -> $7.45 buys one, $3.73 does not."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

def d(n): return 1e9 / 2 ** n
assert d(1) == 5e8 and d(5) == 31250000 and d(10) == 976562.5 and round(d(15), 2) == 30517.58 and round(d(20), 2) == 953.67
assert round(d(25), 2) == 29.80 and round(d(27), 2) == 7.45 and round(d(28), 2) == 3.73 and d(36) > 0.01 > d(37)
assert d(15) > 20550 and d(27) > 6 and d(28) < 4.5

TITLE = "Half your money vanishes every night"
def S(n, **k): return dict(label=f"DAY {n}", icon="", amount=d(n), **k)
SC = [S(0, show="$1 BILLION", item=None, caption="Half of it vanishes every night",
        line="You start with one billion dollars, but every night, half of your money disappears. How long until you can't even buy a coffee?"),
      S(1, show="$500 MILLION", item=island, place=(640, 820, 1.0), caption="Day 1: still a private island.", line="Day one, five hundred million. Still a private island."),
      S(5, item=jet, place=(600, 600, 1.0), caption="Day 5: a private jet.", line="Day five, thirty one million. A private jet."),
      S(10, cents=True, item=house, place=(680, 860, 1.0), caption="Day 10: not a millionaire anymore", line="Day ten, you are not even a millionaire anymore."),
      S(15, cents=True, item=car, place=(640, 880, 1.15), caption="Day 15: one new car.", line="Day fifteen, thirty thousand. One new car."),
      S(20, cents=True, item=pc, place=(480, 660, 1.0), caption="Day 20: a gaming PC.", line="Day twenty, under a thousand. A gaming PC."),
      S(25, cents=True, item=pizza, place=(450, 680, 1.4), caption="Day 25: pizza night.", line="Day twenty five, thirty bucks. Pizza night."),
      S(27, cents=True, item=coffee, place=(630, 800, 1.35), caption="Day 27: one fancy latte.", line="Day twenty seven, one fancy latte."),
      S(28, cents=True, item=empty_wallet, place=(650, 820, 1.2), caption="Day 28: can't afford the latte!", line="Day twenty eight, three dollars seventy three. You can't afford the latte anymore."),
      S(37, show="UNDER 1¢", item=penny, place=(600, 700, 1.2), caption="Day 37: less than a penny.",
        line="And by day thirty seven, your billion dollars is worth less than a single penny. You start with one billion dollars, but every")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m12", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m12-half-every-night.mp4", "/home/claude/short/money/work_m12")
