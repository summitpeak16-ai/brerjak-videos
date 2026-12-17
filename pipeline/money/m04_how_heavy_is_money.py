"""Money Short #04 — 'How heavy is $1 billion?' (all in $100 bills). python3 m04_how_heavy_is_money.py [stills]
MATH: every US bill weighs ~1 g (uscurrency.gov), so grams = dollars / 100; 1 lb = 453.59237 g; 1 US ton = 2,000 lb.
  $10K 100 g = 3.5 oz (bar of soap ~100 g)        $100K 1 kg = 2.2 lb (a pineapple)
  $1M 10 kg = 22 lb (average watermelon 20-25 lb)  $10M 100 kg = 220 lb (adult giant panda 220-254 lb)
  $100M 1,000 kg = 2,205 lb (a small car)          $1B 10 tonnes = 22,046 lb (two ~5 t elephants; range 2-8 tons each)
  $1T 10,000 tonnes = 11,023 tons (Eiffel Tower 10,100 tonnes in total)
  $40T 400,000 tonnes = 440,925 tons (Empire State Building ~365,000 tons): 1.2x
Checked 2026-12-16: US national debt passed $40T in Aug 2026 (so "over 40 trillion"); weights from the sites above."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

def lb(d): return d / 100 / 453.59237
assert round(lb(1e4) * 16, 1) == 3.5 and round(lb(1e5), 1) == 2.2 and round(lb(1e6)) == 22 and round(lb(1e7)) == 220
assert round(lb(1e8)) == 2205 and round(lb(1e9)) == 22046 and round(lb(1e12) / 2000) == 11023 and round(lb(40e12) / 2000) == 440925
assert lb(40e12) / 2000 > 365000 * 1.2

TITLE = "How heavy is $1 billion?"
SC = [dict(label="3.5 OUNCES", amount=10**4, item=soap, place=(680, 800, 1.2), caption="$10K in $100s: a bar of soap.",
           line="How heavy is one billion dollars? In hundred dollar bills, ten thousand weighs as much as a bar of soap."),
      dict(label="2.2 POUNDS", amount=10**5, item=pineapple, place=(680, 830, 1.3), caption="$100K: a pineapple.", line="One hundred thousand, a pineapple."),
      dict(label="22 POUNDS", amount=10**6, item=watermelon, place=(690, 840, 1.25), caption="$1 million: a big watermelon.", line="One million dollars, a big watermelon."),
      dict(label="220 POUNDS", amount=10**7, item=panda, place=(710, 810, 1.15), caption="$10 million: a giant panda.", line="Ten million, a giant panda."),
      dict(label="2,205 POUNDS", amount=10**8, item=smallcar, place=(700, 900, 1.35), caption="$100 million: a whole car.", line="One hundred million, a small car."),
      dict(label="22,046 POUNDS", amount=10**9, item=elephants2, place=(700, 830, 1.05), caption="$1 billion: TWO elephants.", line="One billion, two full grown elephants."),
      dict(label="11,023 TONS", amount=10**12, item=irontower, place=(710, 1080, 1.0), caption="$1 trillion: the Eiffel Tower.", line="One trillion dollars weighs as much as the entire Eiffel Tower."),
      dict(label="440,925 TONS", amount=40 * 10**12, show="$40 TRILLION", item=debt_scale, place=(720, 1080, 1.0), caption="US debt outweighs a skyscraper.",
           line="And the US national debt, over forty trillion, is heavier than the Empire State Building. So, how heavy is one billion")]
for s_ in SC:
    s_["icon"] = "⚖"  # weights, not times

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m04", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m04-how-heavy-is-money.mp4", "/home/claude/short/money/work_m04")
