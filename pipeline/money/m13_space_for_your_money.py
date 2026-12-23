"""Money Short #13 — 'How much space does your money take up?' (all in $100 bills). python3 m13_space_for_your_money.py [stills]
MATH: a US bill is 6.14 x 2.61 x 0.0043 in = 0.068909 in3 = 1.12922 cm3. Amount / 100 = number of $100 bills.
  $10K     100 bills  =    0.113 L (a 0.43 in wad: fits in a pocket)
  $100K  1,000 bills  =    1.13 L  (fits in a lunch box)
  $1M   10,000 bills  =   11.29 L  (a 12-quart cooler holds 11.36 L)
  $10M      100,000   =  112.9 L = 3.99 cu ft (compact/mini fridges go up to 4.4 cu ft)
  $100M   1,000,000   =  39.88 cu ft; on a 48 x 40 in pallet (13.33 sq ft) that is 2.99 ft tall = waist-high
  $1B    10,000,000   =  398.8 cu ft (10-12 ft moving trucks: ~380-450 cu ft)
  $10B  100,000,000   =  3,988 cu ft > average US studio 457 sq ft x 8 ft ceiling = 3,656 cu ft (floor to ceiling, overflowing)
  $221B               =  2,500 m3 = an Olympic pool (50 x 25 x 2 m)
  $1T  10,000,000,000 =  398,780 cu ft over a football field incl. end zones (360 x 160 ft = 57,600 sq ft) = 6.92 ft deep
Checked 2026-12-22: 10-12 ft moving truck ~380-450 cu ft (Extra Space guide); avg US studio 457 sq ft (RentCafe/Yardi);
4.4 cu ft compact fridges are a common top size. Volumes assume bills stacked perfectly tight."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

BILL_M3 = 6.14 * 2.61 * 0.0043 * 16.387064e-6
def m3(v): return v / 100 * BILL_M3
CUFT = 0.0283168466
assert m3(1e4) * 1000 < 0.12 and 1.1 < m3(1e5) * 1000 < 1.2 and m3(1e6) * 1000 < 12 * 0.946353
assert 3.9 < m3(1e7) / CUFT < 4.4 and 2.9 < m3(1e8) / CUFT / (48 * 40 / 144) < 3.1 and 380 < m3(1e9) / CUFT < 450
assert m3(1e10) / CUFT > 457 * 8 and round(2500 / m3(1e9)) == 221 and 6.9 < m3(1e12) / CUFT / 57600 < 7

TITLE = "How big is your money?"
def S(**k): return dict(icon="", **k)
SC = [S(label="IN $100 BILLS", amount=1e4, item=pocket_cash, place=(660, 820, 1.1), caption="$10K fits in your pocket.",
        line="How much space does your money take up? Ten thousand dollars in hundreds fits right in your pocket."),
      S(label="IN $100 BILLS", amount=1e5, item=cash_lunchbox, place=(660, 830, 1.1), caption="$100K: a lunch box.", line="A hundred thousand fits in a lunch box."),
      S(label="IN $100 BILLS", amount=1e6, item=cash_cooler, place=(670, 860, 1.05), caption="$1 million: a small cooler.", line="One million, a small cooler."),
      S(label="IN $100 BILLS", amount=1e7, item=cash_minifridge, place=(650, 830, 1.05), caption="$10 million: a mini fridge.", line="Ten million, a whole mini fridge."),
      S(label="IN $100 BILLS", amount=1e8, item=cash_pallet, place=(615, 960, 0.98), caption="$100M: waist-high on a pallet.", line="A hundred million, stacked waist high on a pallet."),
      S(label="IN $100 BILLS", amount=1e9, show="$1 BILLION", item=cash_truck, place=(670, 880, 1.0), caption="$1 billion: a moving truck.", line="One billion, you need a moving truck."),
      S(label="IN $100 BILLS", amount=1e10, show="$10 BILLION", item=cash_studio, place=(660, 820, 0.95), caption="$10B: a studio apartment, full.", line="Ten billion fills an entire apartment, floor to ceiling."),
      S(label="IN $100 BILLS", amount=221e9, show="$221 BILLION", item=cash_pool, place=(620, 880, 0.95), caption="$221B: an Olympic pool.", line="Two hundred twenty one billion, an Olympic swimming pool."),
      S(label="IN $100 BILLS", amount=1e12, show="$1 TRILLION", item=cash_field, place=(640, 860, 0.95), caption="$1T buries a football field!",
        line="And one trillion dollars would bury an entire football field, almost seven feet deep. So, how much space does your money")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m13", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m13-space-for-your-money.mp4", "/home/claude/short/money/work_m13")
