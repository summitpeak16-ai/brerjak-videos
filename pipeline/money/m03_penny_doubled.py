"""Money Short #03 — 'A penny doubled every day'. python3 m03_penny_doubled.py [stills]
MATH: the penny is worth 2**(day-1) cents on that day (day 1 = 1 cent; this is the balance, not a running total).
  day 5 $0.16   day 10 $5.12   day 15 $163.84   day 20 $5,242.88   day 25 $167,772.16
  day 28 $1,342,177.28 (day 27 $671,088.64, so day 28 is the first day past $1M)   day 30 $5,368,709.12
  day 40 $5,497,558,138.88 = 3.67 x the ~$1.5B the world's tallest tower cost to build
  day 55 $180,143,985,094,819.84 = 1.41 x world GDP 2026 (~$128.0T, IMF WEO Oct 2026); day 54 ($90.1T) is below it
Checked 2026-12-16: world GDP, tower cost, coffee (median drip $3.65, cold brew $5.58)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

def day(n): return 2 ** (n - 1) / 100
assert day(10) == 5.12 and day(20) == 5242.88 and day(30) == 5368709.12 and day(27) < 1e6 < day(28)
assert 3 < day(40) / 1.5e9 < 4 and day(54) < 128e12 < day(55) and int(day(55) / 1e12) == 180

TITLE = "$1 million or 1 penny?"
def S(n, **k): return dict(label=f"DAY {n}", icon="", amount=day(n), cents=True, **k)
SC = [S(1, show="$0.01", item=penny, place=(600, 680, 1.2), caption="$1M now, or a doubling penny?",
        line="Would you take one million dollars today, or a penny that doubles every day? On day one, you have one cent."),
      S(5, item=gumball, place=(640, 800, 1.35), caption="Day 5: one gumball. lol", line="Day five, you can buy a gumball."),
      S(10, item=coffee, place=(630, 800, 1.35), caption="Day 10: a cup of coffee.", line="Day ten, a cup of coffee."),
      S(15, item=sneakers, place=(680, 850, 1.3), caption="Day 15: new sneakers.", line="Day fifteen, new sneakers."),
      S(20, item=beater, place=(700, 900, 1.15), caption="Day 20: a rusty used car.", line="Day twenty, a rusty old car."),
      S(25, item=supercar, place=(690, 880, 1.2), caption="Day 25: a sports car.", line="Day twenty five, a brand new sports car."),
      S(28, item=moneybag, place=(670, 800, 1.35), caption="Day 28: you passed $1 million.", line="Day twenty eight, you just passed the million."),
      S(30, item=house, place=(700, 900, 1.15), caption="Day 30: a giant mansion.", line="Day thirty, over five million. A giant mansion."),
      S(40, item=towers3, place=(700, 1080, 1.0), show="$5.5 BILLION", caption="The tallest tower. Three times.", line="Day forty, you could build the tallest tower in the world. Three times."),
      S(55, item=rich_earth, place=(690, 720, 1.1), show="$180 TRILLION", caption="The whole world makes LESS.",
        line="And by day fifty five, your penny is more money than the entire world makes in a year. So, would you take one million dollars")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m03", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m03-penny-doubled.mp4", "/home/claude/short/money/work_m03")
