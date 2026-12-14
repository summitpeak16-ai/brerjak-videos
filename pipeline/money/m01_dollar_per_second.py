"""Money Short #01 — 'Earning $1 every second' (Mr Yenom style). python3 m01_dollar_per_second.py [stills]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

TITLE = "Earning $1 every second"
SC = [dict(label="1 SECOND", amount=1, item=lolly, place=(420, 640, 0.9), caption="you earn $1 every second...",
           line="If you earned one dollar every second, after one second, you could buy a lollipop."),
      dict(label="1 MINUTE", amount=60, item=pizza, place=(420, 650, 1.0), caption="1 minute: a whole pizza.", line="After one minute, a whole pizza."),
      dict(label="1 HOUR", amount=3600, item=pc, place=(480, 660, 1.0), caption="1 hour: a gaming PC.", line="After one hour, a gaming PC."),
      dict(label="1 DAY", amount=86400, item=car, place=(640, 880, 1.15), caption="1 day: a brand new car.", line="After one day, a brand new car."),
      dict(label="1 WEEK", amount=604800, item=supercar, place=(650, 880, 1.15), caption="1 week: a supercar.", line="After one week, a supercar."),
      dict(label="1 MONTH", amount=2592000, item=house, place=(680, 860, 1.0), caption="1 month: a mansion. cash.", line="After one month, a mansion. In cash."),
      dict(label="1 YEAR", amount=31536000, item=jet, place=(600, 560, 1.0), caption="1 year: a private jet.", line="After one year, a private jet."),
      dict(label="10 YEARS", amount=315360000, item=island, place=(620, 820, 1.0), caption="10 years: a private island.", line="After ten years, your own private island."),
      dict(label="31.7 YEARS", amount=1000000000, item=None, caption="$1 billion takes 31.7 YEARS.",
           line="But to make one billion dollars, you would need thirty one point seven years. If you earned one dollar")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m01")
    else:
        build(SC, TITLE, "/home/claude/short/money/m01-dollar-per-second.mp4", "/home/claude/short/money/work_m01")
