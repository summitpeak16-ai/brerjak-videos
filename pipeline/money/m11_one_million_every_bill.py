"""Money Short #11 — 'What does $1 million look like?' (every US bill, then coins). python3 m11_one_million_every_bill.py [stills]
MATH: every US bill is 6.14 x 2.61 x 0.0043 in = 0.068909 in3 = 1.1292 cm3 and ~1 g. Bills = 1,000,000 / face value.
  $100    10,000 bills   11.3 L (about half a 16-25 L school-size backpack)   $50   20,000   22.6 L (the whole backpack)
  $20     50,000 bills   56.5 L (a medium suitcase, 60-80 L)    $10  100,000  29.8 gal (a 32 gal trash can)
  $5     200,000 bills   59.7 gal (a bathtub, 40-70 gal)        $2   500,000  19.9 cu ft (a full-size fridge, 18-25 cu ft)
  $1   1,000,000 bills   298 gal (a small hot tub, 150-300 gal)
  quarters 4,000,000 x 5.67 g = 50,001 lb; one semi truck carries at most ~45,000 lb of cargo -> too heavy for one
  pennies 100,000,000 x 2.5 g = 551,156 lb / 45,000 = 12.2 -> 13 semi trucks
Checked 2026-12-20 (bill size, coin weights, container sizes, truck payload)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

M = 10**6
def cuin(face): return M / face * 6.14 * 2.61 * 0.0043
def litres(face): return cuin(face) * 0.016387064
def gal(face): return cuin(face) / 231
def lb(face, g): return M / face * g / 453.59237
assert 11 < litres(100) < 12.5 and 22 < litres(50) < 25 and 55 < litres(20) < 60
assert 29 < gal(10) < 32 and 59 < gal(5) < 60 and 19.5 < cuin(2) / 1728 < 20 and 298 < gal(1) < 300
assert round(lb(.25, 5.67)) == 50001 and round(lb(.01, 2.5)) == 551156 and math.ceil(lb(.01, 2.5) / 45000) == 13

TITLE = "What $1 million looks like"
SC = [dict(label="IN $100 BILLS", amount=10000, unit="BILLS", item=backpack_half, place=(690, 850, 1.05), caption="$1 million = half a backpack.",
           line="What does one million dollars look like? In hundred dollar bills, it only fills half a backpack."),
      dict(label="IN $50 BILLS", amount=20000, unit="BILLS", item=backpack_full, place=(690, 850, 1.05), caption="$50s: the whole backpack.", line="In fifties, the whole backpack."),
      dict(label="IN $20 BILLS", amount=50000, unit="BILLS", item=cash_suitcase, place=(710, 900, 1.15), caption="$20s: a packed suitcase.", line="In twenties, a packed suitcase."),
      dict(label="IN $10 BILLS", amount=100000, unit="BILLS", item=cash_trashcan, place=(700, 850, 1.1), caption="$10s: a giant trash can.", line="In tens, a giant trash can."),
      dict(label="IN $5 BILLS", amount=200000, unit="BILLS", item=cash_bathtub, place=(715, 880, 1.1), caption="$5s: a bathtub full of cash.", line="In fives, a bathtub full of cash."),
      dict(label="IN $2 BILLS", amount=500000, unit="BILLS", item=cash_fridge, place=(690, 810, 1.05), caption="$2s: a stuffed refrigerator.", line="In two dollar bills, an entire refrigerator."),
      dict(label="IN $1 BILLS", amount=M, unit="BILLS", item=cash_hottub, place=(715, 890, 1.1), caption="$1s: a whole hot tub.", line="In one dollar bills, a whole hot tub."),
      dict(label="IN QUARTERS", amount=4 * M, unit="QUARTERS", item=semi_quarters, place=(715, 930, 1.1), caption="Too heavy for one semi truck!", line="In quarters, it is too heavy for one semi truck."),
      dict(label="IN PENNIES", amount=100 * M, unit="PENNIES", item=convoy13, place=(715, 1050, 1.0), caption="Pennies: 13 semi trucks.",
           line="And in pennies, you would need thirteen semi trucks to move it. So, what does one million dollars")]
for s_ in SC:
    s_["icon"] = ""

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m11", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m11-one-million-every-bill.mp4", "/home/claude/short/money/work_m11")
