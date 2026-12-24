"""Money Short #14 — '$100 that grows 1% every day'. python3 m14_one_percent_a_day.py [stills]
MATH (math only, not financial advice): start with $100; after n days you have 100 * 1.01**n.
  day 1 $101.00   day 30 $134.78   day 70 $200.68 (doubled; day 69 is $198.69)   day 365 $3,778.34
  day 730 $142,758.79   day 1,000 $2,095,915.56 (a millionaire)   day 1,095 $5,393,917.41   day 1,460 $203,800,724.07
  day 1,825 $7,700,291,275.06 ($7.7 billion)
Checked 2026-12-23: average new car $51,091 paid / $53,167 sticker (Nov 2026, KBB via stockanalysis.com) -> $142K buys one;
new private jets ~$5M-$30M (stratosjets.com) -> $5.4M buys a small one; private islands ~$500K up to ~$75M
(jamesedition.com) -> $203.8M buys one."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *
from decimal import Decimal

def d(n): return float(Decimal(100) * Decimal("1.01") ** n)
assert round(d(1), 2) == 101.0 and round(d(30), 2) == 134.78 and d(69) < 200 < d(70) and round(d(365), 2) == 3778.34
assert round(d(730), 2) == 142758.79 and 2e6 < d(1000) < 2.1e6 and round(d(1095), 2) == 5393917.41
assert round(d(1460)) == 203800724 and round(d(1825)) == 7700291275
assert d(730) > 53167 and d(1095) > 5e6 and d(1460) > 75e6

TITLE = "$100 that grows 1% every day"
def S(n, lab, **k): return dict(label=lab, amount=d(n), **k)
SC = [S(0, "DAY 0", show="$100", item=piggy, place=(640, 760, 1.1), caption="it grows 1% every day...",
        line="You put one hundred dollars in a jar, and it grows just one percent every day. Sounds boring, right?"),
      S(1, "DAY 1", cents=True, item=lolly, place=(420, 640, 0.9), caption="Day 1: one extra dollar. wow.", line="Day one. One hundred and one dollars. Wow."),
      S(30, "DAY 30", cents=True, item=pizza, place=(450, 680, 1.4), caption="Day 30: a pizza party.", line="Day thirty, a hundred thirty four. A pizza party."),
      S(70, "DAY 70", cents=True, item=sneakers, place=(620, 760, 1.2), caption="Day 70: your money DOUBLED.", line="Day seventy, your money has doubled."),
      S(365, "1 YEAR", item=pc, place=(480, 660, 1.0), caption="1 year: a gaming PC.", line="After one year, three thousand seven hundred dollars. A gaming PC."),
      S(730, "2 YEARS", item=car, place=(640, 880, 1.15), caption="2 years: a new car. cash.", line="After two years, a hundred forty two thousand. A brand new car, in cash."),
      S(1000, "DAY 1,000", item=house, place=(680, 860, 1.0), caption="Day 1,000: a MILLIONAIRE.", line="Day one thousand. You are a millionaire."),
      S(1095, "3 YEARS", item=jet, place=(600, 600, 1.0), caption="3 years: a private jet.", line="After three years, five point four million. A private jet."),
      S(1460, "4 YEARS", item=island, place=(640, 820, 1.0), caption="4 years: a private island.", line="Year four, two hundred million. Your own private island."),
      S(1825, "5 YEARS", item=None, caption="5 years: $7.7 BILLION.",
        line="And after just five years, your one hundred dollars turns into seven point seven billion dollars. You put one hundred dollars in a")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m14", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m14-one-percent-a-day.mp4", "/home/claude/short/money/work_m14")
