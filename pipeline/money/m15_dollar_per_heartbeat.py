"""Money Short #15 — '$1 for every heartbeat'. python3 m15_dollar_per_heartbeat.py [stills]
MATH at 70 beats per minute (a normal adult resting rate is 60-100 bpm, Mayo Clinic, checked 2026-12-24):
  1 beat $1   1 minute $70   1 hour 70*60 = $4,200   1 day 4,200*24 = $100,800   1 week 100,800*7 = $705,600
  1 month (30 days) 100,800*30 = $3,024,000   1 year (365 d) 100,800*365 = $36,792,000
  10 years $367,920,000   80 years $2,943,360,000 (almost $3 billion)
Checked 2026-12-24: US median home price is ~$400K-$440K (NAR/Redfin 2026) -> $705,600 buys a house in cash."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

B = 70
H, D = B * 60, B * 60 * 24
assert (H, D, D * 7, D * 30, D * 365) == (4200, 100800, 705600, 3024000, 36792000)
assert D * 3650 == 367920000 and D * 365 * 80 == 2943360000

TITLE = "$1 for every heartbeat"
SC = [dict(label="1 BEAT", amount=1, item=heart, place=(640, 640, 1.0), caption="$1 for every heartbeat...",
           line="If you got paid one dollar for every heartbeat, and your heart beats about seventy times a minute."),
      dict(label="1 MINUTE", amount=B, item=pizza, place=(450, 680, 1.4), caption="1 minute: a pizza party.", line="After one minute, seventy dollars. A pizza party."),
      dict(label="1 HOUR", amount=H, item=pc, place=(480, 660, 1.0), caption="1 hour: a gaming PC.", line="After one hour, four thousand two hundred. A gaming PC."),
      dict(label="1 DAY", amount=D, item=car, place=(640, 880, 1.15), caption="1 day: a brand new car.", line="After one day, a hundred thousand. A brand new car."),
      dict(label="1 WEEK", amount=D * 7, item=house, place=(680, 860, 1.0), caption="1 week: a whole house. cash.", line="After one week, a whole house. In cash."),
      dict(label="1 MONTH", amount=D * 30, item=moneybag, place=(640, 720, 1.1), caption="1 month: $3 MILLION.", line="After one month, three million dollars."),
      dict(label="1 YEAR", amount=D * 365, item=jet, place=(600, 600, 1.0), caption="1 year: a private jet.", line="After one year, thirty six million. A private jet."),
      dict(label="10 YEARS", amount=D * 3650, item=island, place=(640, 820, 1.0), caption="10 years: a private island.", line="After ten years, your own private island."),
      dict(label="80 YEARS", amount=D * 365 * 80, item=None, caption="By 80: almost $3 BILLION.",
           line="And by age eighty, almost three billion dollars. Just for staying alive. If you got paid one dollar for every")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m15", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m15-dollar-per-heartbeat.mp4", "/home/claude/short/money/work_m15")
