"""Money Short #16 — '$1 million in pennies'. python3 m16_million_in_pennies.py [stills]
MATH: one penny = 2.50 g (US Mint penny spec, checked 2026-12-25); $1 = 100 pennies = 250 g; 1 lb = 453.59237 g; 1 US ton = 2,000 lb.
  $1 250 g = 8.8 oz              $100 25 kg = 55.1 lb           $1,000 250 kg = 551 lb (> two adult giant pandas, 220-254 lb each)
  $10K 2.5 t = 5,512 lb (> average car ~4,094 lb, J.D. Power/EPA)
  $100K 25 t = 55,116 lb = 27.6 tons (> a large school bus at its max loaded rating ~36,000 lb, School Bus Fleet FAQ)
  $1M 250 t = 551,156 lb = 276 tons (> heaviest blue whale ever weighed, 190 tonnes, Guinness)
  $1B 250,000 t = 275,578 tons = 2.76x a ~100,000-ton aircraft carrier (SlashGear: Ford class >100,000 t, Nimitz ~97,000 t) -> "almost 3"
Not financial advice; pennies are no longer minted for circulation (2025) but are still legal tender."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

def lb(d): return d * 100 * 2.5 / 453.59237
assert round(lb(1) * 16, 1) == 8.8 and round(lb(100)) == 55 and round(lb(1000)) == 551 and lb(1000) > 2 * 254
assert round(lb(1e4)) == 5512 and lb(1e4) > 4094 and round(lb(1e5) / 2000, 1) == 27.6 and lb(1e5) > 36000
assert round(lb(1e6) / 2000) == 276 and 1e6 * 100 * 2.5 / 1e6 > 190 and round(lb(1e9) / 2000) == 275578
assert 2.5 < lb(1e9) / 2000 / 100000 < 3

TITLE = "$1 million in pennies"
SC = [dict(label="2.5 GRAMS", amount=0.01, cents=True, item=penny, place=(640, 700, 1.0), caption="$1 million... in PENNIES?",
           line="What if you got one million dollars, but all in pennies? One penny weighs two and a half grams."),
      dict(label="8.8 OUNCES", amount=1, cents=True, item=penny_pile, place=(640, 760, 1.2), caption="$1 = 100 pennies.", line="One dollar is a hundred pennies. Half a pound."),
      dict(label="55 POUNDS", amount=100, item=penny_jar, place=(650, 700, 1.0), caption="$100: 55 pounds!", line="One hundred dollars? Fifty five pounds. Good luck carrying that."),
      dict(label="551 POUNDS", amount=1000, item=pandas2, place=(650, 760, 1.0), caption="$1,000: two giant pandas.", line="A thousand dollars outweighs two giant pandas."),
      dict(label="5,512 POUNDS", amount=10**4, item=car, place=(640, 860, 1.25), caption="$10K: heavier than a car.", line="Ten thousand? Heavier than a car."),
      dict(label="27.6 TONS", amount=10**5, item=bus, place=(700, 860, 1.1), caption="$100K: crushes a school bus.", line="A hundred thousand, heavier than a fully loaded school bus."),
      dict(label="276 TONS", amount=10**6, item=whale, place=(710, 760, 0.95), caption="$1M: beats a blue whale.", line="And one million dollars? Two hundred seventy six tons. Heavier than the biggest blue whale ever weighed."),
      dict(label="275,578 TONS", amount=10**9, item=None, caption="$1B: almost 3 aircraft carriers.",
           line="But one billion in pennies weighs almost as much as three aircraft carriers. What if you got one million dollars, but all in")]
for s_ in SC:
    s_["icon"] = "⚖"

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m16", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m16-million-in-pennies.mp4", "/home/claude/short/money/work_m16")
