"""Money Short #07 — 'Paid $1 for every step you take'. python3 m07_dollar_per_step.py [stills]
FACTS (checked 2026-12-18): US adults average about 5,000 steps a day (Bassett et al. 2010: 5,117/day;
"about 4,000 to 5,000" in health press). Brisk walking is roughly 100 steps a minute. We use 5,000 steps/day, 365-day years.
MATH ($1 per step):
  1 step $1    1 minute (100 steps) $100    1 day 5,000 = $5,000
  1 week 7 x 5,000 = $35,000    1 month 30 x 5,000 = $150,000    1 year 365 x 5,000 = $1,825,000
  10 years $18,250,000    80 years (a lifetime) $146,000,000
  $1 billion = 1,000,000,000 / 5,000 = 200,000 days = 547.9 years -> about 548 years of walking"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

D = 5000
assert [7 * D, 30 * D, 365 * D, 3650 * D, 80 * 365 * D] == [35000, 150000, 1825000, 18250000, 146000000]
assert round(10**9 / D / 365) == 548

TITLE = "Paid $1 for every step"
SC = [dict(label="1 STEP", amount=1, item=gumball, place=(640, 800, 1.35), caption="$1 for every step you take...",
           line="If you got paid one dollar for every step you take, one step buys a gumball."),
      dict(label="1 MINUTE", amount=100, item=sneakers, place=(680, 850, 1.3), caption="1 minute: new sneakers.",
           line="Walk for one minute, and that's a hundred dollars. New sneakers."),
      dict(label="1 DAY", amount=5000, item=pc, place=(660, 820, 1.0), caption="1 day: a gaming PC.",
           line="The average person walks about five thousand steps a day. A gaming PC."),
      dict(label="1 WEEK", amount=35000, item=beater, place=(700, 900, 1.15), caption="1 week: a used car.",
           line="After one week, thirty five thousand. A used car."),
      dict(label="1 MONTH", amount=150000, item=car, place=(660, 860, 1.1), caption="1 month: $150,000.",
           line="After one month, a hundred and fifty thousand dollars."),
      dict(label="1 YEAR", amount=1825000, item=house, place=(680, 880, 0.95), caption="1 year: MILLIONAIRE.",
           line="After one year, one point eight million. You're a millionaire, just from walking."),
      dict(label="10 YEARS", amount=18250000, item=jet, place=(600, 560, 1.0), caption="10 years: a private jet.",
           line="After ten years, eighteen million. A private jet."),
      dict(label="80 YEARS", amount=146000000, item=island, place=(620, 820, 1.0), caption="a lifetime: $146 million.",
           line="In a whole lifetime, a hundred and forty six million. Your own island."),
      dict(label="548 YEARS", amount=1000000000, item=None, caption="$1 billion = 548 YEARS of walking.",
           line="But one billion dollars? You'd have to walk for five hundred forty eight years. If you got paid one dollar for every")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m07", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m07-dollar-per-step.mp4", "/home/claude/short/money/work_m07")
