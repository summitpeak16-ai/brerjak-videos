"""Money Short #05 — 'Spending $1,000 every day: how long does it last?' python3 m05_spend_1000_a_day.py [stills]
MATH: days = dollars / 1,000; years = days / 365.25.
  $1,000 -> 1 day      $10K -> 10 days      $100K -> 100 days (~3.3 months)
  $1M -> 1,000 days = 2.74 years           $10M -> 10,000 days = 27.4 years
  $100M -> 100,000 days = 273.8 = ~274 years -> start in 1752, before the USA (1776)
  $1B -> 1,000,000 days = 2,737.9 = ~2,738 years -> start ~712 BC, when ancient Rome (founded 753 BC by tradition) was new
  $1T -> 1,000,000,000 days = 2,737,850 years = ~2.7 million years -> longer than Homo sapiens has existed (~300,000 years)
Checked 2026-12-17: Homo sapiens ~300,000 years old (NHM, Smithsonian); Rome traditional founding 753 BC."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

Y = 365.25
assert round(1e6 / 1000 / Y, 1) == 2.7 and round(1e7 / 1000 / Y) == 27 and round(1e8 / 1000 / Y) == 274
assert round(1e9 / 1000 / Y) == 2738 and 2026 - 2738 == -712 and -712 > -753 and 2026 - 274 == 1752 < 1776
assert round(1e12 / 1000 / Y / 1e6, 1) == 2.7 and 1e12 / 1000 / Y > 300000

TITLE = "Spending $1,000 every day"
SC = [dict(label="1 DAY", amount=1000, item=shopbag, place=(680, 800, 1.2), caption="$1,000 a day: gone in 1 day.",
           line="If you spent one thousand dollars every day, how long would your money last? One thousand dollars, gone in a day."),
      dict(label="10 DAYS", amount=10**4, item=calendar10, place=(680, 800, 1.2), caption="$10K: just 10 days.", line="Ten thousand, ten days."),
      dict(label="100 DAYS", amount=10**5, item=calendar100, place=(680, 800, 1.2), caption="$100K: about 3 months.", line="One hundred thousand, about three months."),
      dict(label="2.7 YEARS", amount=10**6, item=hourglass, place=(690, 800, 1.2), caption="$1 million: only 2.7 years.", line="One million dollars? Only two point seven years."),
      dict(label="27 YEARS", amount=10**7, item=house, place=(680, 880, 0.95), caption="$10 million: 27 years.", line="Ten million, twenty seven years."),
      dict(label="274 YEARS", amount=10**8, item=oldship, place=(660, 840, 1.05), caption="$100M: start before the USA.",
           line="One hundred million lasts two hundred seventy four years. You'd have to start before America existed."),
      dict(label="2,738 YEARS", amount=10**9, item=temple, place=(670, 860, 1.05), caption="$1 billion: start in 712 BC.",
           line="One billion? Two thousand, seven hundred thirty eight years. Start back when ancient Rome was brand new."),
      dict(label="2.7M YEARS", amount=10**12, item=None, caption="$1 trillion: 2.7 MILLION years.",
           line="And one trillion dollars would last two point seven million years. Longer than humans have existed. If you spent one thousand dollars")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m05", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m05-spend-1000-a-day.mp4", "/home/claude/short/money/work_m05")
