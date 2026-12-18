"""Money Short #06 — 'Save $1 more every day' (day 1 $1, day 2 $2, ...). python3 m06_one_more_dollar.py [stills]
MATH: after n days you have 1+2+...+n = n(n+1)/2.
  1 day $1   7 days $28   30 days $465   100 days $5,050   365 days $66,795
  1,414 days $1,000,405 (day 1,413 only $998,991) = 3.87 years -> a millionaire in under 4 years
  3,650 days (10 years) $6,663,075
  44,721 days $1,000,006,281 (day 44,720 $999,961,560) = 122.4 years for $1 billion
Checked 2026-12-18: average new car price in the US is just over $51,000 (Cox/KBB, Nov 2026), so $66,795 buys one."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

T = lambda n: n * (n + 1) // 2
assert [T(n) for n in (1, 7, 30, 100, 365, 1414, 3650, 44721)] == [1, 28, 465, 5050, 66795, 1000405, 6663075, 1000006281]
assert T(1413) < 10**6 and T(44720) < 10**9 and round(1414 / 365.25, 1) == 3.9 and round(44721 / 365.25) == 122

TITLE = "Save $1 more every day"
SC = [dict(label="DAY 1", amount=1, item=piggy, place=(680, 820, 1.1), caption="day 1: save $1. day 2: $2...",
           line="If you saved one dollar more every day, one dollar today, two tomorrow, how rich would you get?"),
      dict(label="1 WEEK", amount=28, item=pizza, place=(660, 800, 1.2), caption="1 week: $28. a pizza.", line="After one week, twenty eight dollars. A pizza."),
      dict(label="1 MONTH", amount=465, item=sneakers, place=(690, 820, 1.0), caption="1 month: new sneakers.", line="After one month, four hundred sixty five. New sneakers."),
      dict(label="100 DAYS", amount=5050, item=pc, place=(660, 820, 1.0), caption="100 days: a gaming PC.", line="After one hundred days, over five thousand. A gaming PC."),
      dict(label="1 YEAR", amount=66795, item=car, place=(660, 860, 1.1), caption="1 year: a brand new car.", line="After one year, sixty six thousand dollars. A brand new car."),
      dict(label="3.9 YEARS", amount=1000405, item=house, place=(680, 880, 0.95), caption="under 4 years: MILLIONAIRE.", line="And in under four years, you'd be a millionaire."),
      dict(label="10 YEARS", amount=6663075, item=supercar, place=(660, 860, 1.05), caption="10 years: $6.6 million.", line="After ten years, six point six million."),
      dict(label="122 YEARS", amount=1000006281, item=None, caption="$1 billion takes 122 YEARS.",
           line="But a billion? That takes one hundred twenty two years. If you saved one dollar more every")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m06", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m06-one-more-dollar.mp4", "/home/claude/short/money/work_m06")
