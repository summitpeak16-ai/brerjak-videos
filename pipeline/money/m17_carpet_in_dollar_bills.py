"""Money Short #17 — 'Carpet the world in $1 bills'. python3 m17_carpet_in_dollar_bills.py [stills]
MATH: a US bill is 6.14 x 2.61 in = 16.0254 sq in = 0.0103389 m2. Area = dollars x 0.0103389 m2 (bills laid flat, no gaps).
  $1        16 sq in (about a phone)
  $100      1.03 m2 = 11.1 sq ft (about one square meter)
  $1,000    10.3 m2 = 111 sq ft (a small ~10 x 11 ft bedroom)
  $10K      103.4 m2 = 1,113 sq ft > average US apartment 910 sq ft (RentCafe 2025, via Multifamily Executive)
  $100K     1,034 m2 = 2.37 NBA courts (94 x 50 ft = 28.65 x 15.24 m = 436.6 m2) -> "more than two"
  $1M       10,339 m2 = 1.45 pitches at 105 x 68 m (1.54 at 105 x 64 m) -> "about one and a half soccer fields"
  $1B       10.34 km2 = 2,555 acres = 3.03 Central Parks (843 acres = 3.41 km2)
  $10B      103.4 km2 = 25,548 acres = 30.3 Central Parks
  $1T       10,339 km2 = 3,992 sq mi = 1.60 x Delaware (total area 2,489 sq mi)
  Earth's land ~149 million km2 -> 149e12 / 0.0103389 = 1.44e16 = $14.4 quadrillion
Checked 2026-12-26: Central Park 843 acres (Wikipedia); Delaware 2,489 sq mi total (a-z-animals/Census); Earth land ~149M km2
(Universe Today/NASA); NBA court 94 x 50 ft (Sportskeeda); avg apartment 910 sq ft (Multifamily Executive, RentCafe data)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from money_lib import *

B = 6.14 * 2.61 * 0.00064516  # m2 per bill
SQFT, ACRE, SQMI = 0.09290304, 4046.8564224, 2589988.110336
assert round(B * 1550.0031) == 16 and round(100 * B / SQFT, 1) == 11.1 and round(1e3 * B / SQFT) == 111
assert round(1e4 * B / SQFT) == 1113 and 1e4 * B / SQFT > 910
assert 2 < 1e5 * B / (28.65 * 15.24) < 2.5 and 1.4 < 1e6 * B / (105 * 68) < 1.6 and 1.4 < 1e6 * B / (105 * 64) < 1.6
assert round(1e9 * B / ACRE) == 2555 and round(1e9 * B / ACRE / 843, 1) == 3.0 and round(1e10 * B / ACRE / 843) == 30
assert round(1e12 * B / SQMI) == 3992 and round(1e12 * B / SQMI / 2489, 1) == 1.6 and round(149e12 / B / 1e15, 1) == 14.4

TITLE = "Carpet the world in $1 bills"
def S(**k): return dict(icon="", **k)
SC = [S(label="16 SQ INCHES", amount=1, item=bill, place=(640, 700, 0.95), caption="Carpet the ground in $1 bills?",
        line="What if you covered the ground in one dollar bills? One bill is about the size of your phone."),
      S(label="11 SQ FEET", amount=100, item=cash_rug, place=(650, 720, 0.95), caption="$100: one square meter.", line="A hundred dollars covers about one square meter."),
      S(label="111 SQ FEET", amount=1000, item=cash_bedroom, place=(660, 740, 0.92), caption="$1,000: a whole bedroom floor.", line="A thousand dollars carpets a small bedroom."),
      S(label="1,113 SQ FEET", amount=1e4, item=cash_apartment, place=(660, 740, 0.9), caption="$10K: an entire apartment.", line="Ten thousand? Bigger than the average apartment."),
      S(label="11,129 SQ FEET", amount=1e5, item=cash_courts, place=(660, 740, 0.92), caption="$100K: 2+ basketball courts.", line="A hundred thousand covers more than two basketball courts."),
      S(label="2.6 ACRES", amount=1e6, item=cash_soccer, place=(650, 750, 0.85), caption="$1M: 1.5 soccer fields!", line="One million dollars, about one and a half soccer fields."),
      S(label="2,555 ACRES", amount=1e9, show="$1 BILLION", item=cash_park3, place=(650, 760, 0.85), caption="$1B: 3 Central Parks.", line="One billion covers three Central Parks."),
      S(label="40 SQ MILES", amount=1e10, show="$10 BILLION", item=cash_park30, place=(650, 760, 0.85), caption="$10B: 30 Central Parks!", line="Ten billion? Thirty of them."),
      S(label="3,992 SQ MILES", amount=1e12, show="$1 TRILLION", item=cash_state, place=(650, 740, 0.8), caption="$1T: a whole state, 1.6x!", line="And one trillion dollars covers the entire state of Delaware, one and a half times over."),
      S(label="57.5M SQ MILES", amount=1.44e16, show="$14 QUADRILLION", item=None, caption="Earth's land: $14.4 QUADRILLION",
        line="But to carpet all the land on Earth, you would need fourteen point four quadrillion dollars. What if you covered the ground in one dollar")]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(SC, TITLE, "/home/claude/short/money/stills_m17", 480)
    else:
        build(SC, TITLE, "/home/claude/short/money/m17-carpet-in-dollar-bills.mp4", "/home/claude/short/money/work_m17")
