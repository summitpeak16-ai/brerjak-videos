"""Money Short #10 — '$100 a month: start at 20 vs 30'. python3 m10_start_at_20_vs_30.py [stills]
ASSUMPTION (hypothetical, not financial advice): $1,200 put in at the end of each year ($100 a month), growing 8% a year.
The US stock market's long-run average is about 10% a year before inflation (checked 2026-12-20), so 8% is a round, cautious example.
MATH: FV(n) = 1200 * (1.08^n - 1) / 0.08
  age 21 (1 yr) $1,200   age 25 (5) $7,040   age 30 (10) $17,384   age 40 (20) $54,914   age 50 (30) $135,940
  age 60 (40) $310,868   age 65 (45) $463,807 (you put in 45 x 1,200 = $54,000)
  start at 30 -> 35 years -> $206,780.   Waiting 10 years costs 463,807 - 206,780 = $257,027"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

FV = lambda n: round(1200 * (1.08 ** n - 1) / 0.08)
assert [FV(n) for n in (1, 5, 10, 20, 30, 40, 45, 35)] == [1200, 7040, 17384, 54914, 135940, 310868, 463807, 206780]
assert FV(45) - FV(35) == 257027 and 45 * 1200 == 54000

TITLE = "$100 a month: start at 20 vs 30"
SC = [dict(label="AGE 21", amount=1200, item=piggy, place=(660, 780, 1.15), caption="$100 a month from age 20...",
           line="If you put away a hundred dollars a month starting at twenty, and it grew eight percent a year, after one year, you'd have twelve hundred dollars."),
      dict(label="AGE 25", amount=7040, item=coffee, place=(660, 790, 1.15), caption="age 25: $7,040.", line="At twenty five, seven thousand."),
      dict(label="AGE 30", amount=17384, item=moneybag, place=(660, 780, 1.1), caption="age 30: $17,384.", line="At thirty, seventeen thousand."),
      dict(label="AGE 40", amount=54914, item=car, place=(660, 860, 1.1), caption="age 40: $54,914.", line="At forty, fifty five thousand."),
      dict(label="AGE 50", amount=135940, item=house, place=(680, 880, 0.95), caption="age 50: $135,940.", line="At fifty, a hundred and thirty six thousand."),
      dict(label="AGE 60", amount=310868, item=cake, place=(660, 820, 1.0), caption="age 60: $310,868.", line="At sixty, three hundred and eleven thousand."),
      dict(label="AGE 65", amount=463807, item=moneytree, place=(660, 850, 1.1), caption="age 65: $463,807!",
           line="At sixty five, almost four hundred sixty four thousand dollars. And you only put in fifty four thousand."),
      dict(label="START AT 30", amount=0, show="$206,780", item=hourglass, place=(660, 780, 1.15), caption="start at 30? only $206,780.",
           line="But start at thirty instead? Only two hundred and seven thousand."),
      dict(label="10 YEARS LATE", amount=257027, item=None, caption="waiting 10 years cost $257,027.",
           line="Waiting ten years cost you two hundred fifty seven thousand dollars. If you put away a hundred dollars a")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m10", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m10-start-at-20-vs-30.mp4", "/home/claude/short/money/work_m10")
