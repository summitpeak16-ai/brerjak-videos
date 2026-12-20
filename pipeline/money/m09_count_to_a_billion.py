"""Money Short #09 — 'Counting $1 every second, nonstop'. python3 m09_count_to_a_billion.py [stills]
FACTS (checked 2026-12-19): the last Ice Age (last glacial period) ran from ~115,000 to ~11,700 years ago; woolly mammoths
roamed then, so 31,700 years ago was the Ice Age.
MATH (1 dollar per second, no breaks; 365-day years = 31,536,000 s):
  $100 = 100 s = 1 min 40 s     $1,000 = 1,000 s = 16 min 40 s     $10,000 = 10,000 s = 2.78 h (almost 3 hours)
  $100,000 = 27.8 h (more than a day)     $1M = 1,000,000 / 86,400 = 11.57 days     $10M = 115.7 days (~116, almost 4 months)
  $100M = 3.17 years     $1B = 31.71 years     $1T = 31,709.8 years (~31,700)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

Y = 365 * 86400
assert 1000 == 16 * 60 + 40 and round(10**4 / 3600, 2) == 2.78 and round(10**5 / 3600, 1) == 27.8
assert round(10**6 / 86400, 1) == 11.6 and round(10**7 / 86400) == 116 and round(10**8 / Y, 1) == 3.2
assert round(10**9 / Y, 1) == 31.7 and round(10**12 / Y, -2) == 31700

TITLE = "Counting $1 every second"
SC = [dict(label="1 MIN 40 SEC", amount=100, item=bill, place=(680, 720, 0.95), caption="count $1 every second...",
           line="If you counted one dollar every second, nonstop, a hundred dollars takes less than two minutes."),
      dict(label="16 MIN 40 SEC", amount=1000, item=alarmclock, place=(660, 760, 1.05), caption="$1,000: about 17 minutes.",
           line="A thousand dollars, about seventeen minutes."),
      dict(label="2.8 HOURS", amount=10000, item=coffee, place=(660, 790, 1.15), caption="$10,000: almost 3 hours.",
           line="Ten thousand, almost three hours."),
      dict(label="27.8 HOURS", amount=100000, item=nobed, place=(660, 800, 1.0), caption="$100,000: a day with NO sleep.",
           line="A hundred thousand, more than a whole day, with no sleep."),
      dict(label="11.6 DAYS", amount=10**6, item=moneybag, place=(660, 780, 1.1), caption="$1 million: 11.6 DAYS.",
           line="One million dollars? Eleven and a half days of counting."),
      dict(label="116 DAYS", amount=10**7, item=calendar116, place=(660, 780, 1.15), caption="$10 million: almost 4 months.",
           line="Ten million, almost four months."),
      dict(label="3.2 YEARS", amount=10**8, item=hourglass, place=(660, 780, 1.15), caption="$100 million: over 3 years.",
           line="A hundred million, more than three years."),
      dict(label="31.7 YEARS", amount=10**9, item=cake, place=(660, 820, 1.0), caption="$1 billion: 31.7 YEARS.",
           line="One billion? Thirty one point seven years. Start at twenty, and you finish at fifty one."),
      dict(label="31,700 YEARS", amount=10**12, item=None, caption="$1 trillion: since the ICE AGE.",
           line="And one trillion dollars? Thirty one thousand, seven hundred years. You'd have to start in the Ice Age. If you counted one dollar every")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m09", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m09-count-to-a-billion.mp4", "/home/claude/short/money/work_m09")
