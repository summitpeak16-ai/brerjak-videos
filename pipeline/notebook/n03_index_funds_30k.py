"""Notebook Short #03 — 'From $30K to $100K With Index Funds (no stock picking)'. Point mode.
python3 n03_index_funds_30k.py [stills]
FACTS (checked 2026-12-28):
  Index fund: "a type of mutual fund or exchange-traded fund that seeks to track the returns of a market index";
    "generally followed a passive, rather than active, style of investing"; passive style "may be able to save costs"
    (Investor.gov / SEC, "Index Funds": investor.gov/introduction-investing/basics/investment-products/index-funds).
    S&P 500 = index of 500 large U.S. companies.
  SPIVA U.S. Mid-Year 2026 (S&P Dow Jones Indices, data to 2026-06-30), Report 1a, all large-cap funds vs S&P 500:
    underperformed 78.69% (1 yr), 83.33% (10 yr), 90.49% (15 yr), 92.61% (20 yr)  -> "90% over 15 years".
  ICI news release "Mutual Fund and ETF Fees Remained Near Historic Lows in 2025": average expense ratio of index equity
    ETFs unchanged at 0.14% in 2025.
MATH (hypothetical 7%/yr, NOT guaranteed):
  $30,000 alone, compounded yearly: 17 yrs = $94,764 (< $100K), 18 yrs = $101,398 -> "about 18 years".
  $30,000 + $500/month, 7%/12 monthly: passes $100K in month 82 (6.8 yrs) -> "under 7 years".
  Fees on $100,000: 1% = $1,000/yr; 0.14% = $140/yr.
Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert 30000 * 1.07 ** 17 < 100000 < 30000 * 1.07 ** 18 and round(30000 * 1.07 ** 18) == 101398
_m, _b, _k = 0.07 / 12, 30000.0, 0
while _b < 100000:
    _b, _k = _b * (1 + _m) + 500, _k + 1
assert _k == 82 and _k < 84
assert round(100000 * 0.01) == 1000 and round(100000 * 0.0014) == 140

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "$30K to $100K\n(With Index Funds)"
title = T("$30K to $100K", 0, 300, 112, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("with index funds, no stock picking", 0, 360, 42, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Here's how thirty thousand dollars can grow to a hundred thousand with index funds. No stock picking.",
         items=[title, sub, BULB(150, 230), BULB(930, 230, 1.0, PINK)]),
    dict(line="Number one. What's an index fund? It's a fund that tracks a market index, like the S and P five hundred, "
              "which is five hundred big U.S. companies. So you own a little slice of all of them at once.",
         items=[SEC(1, "What's An Index Fund?", 455, GREYH), B("A fund that tracks a market index", 505),
                B("S&P 500 = 500 big U.S. companies", 547, hl="S&P 500", hlc="blue"),
                B("You own a slice of ALL of them", 589), NOTE("no picking!", 700, 589, RED, 28)]),
    dict(line="Number two. Why not just pick stocks? Over the last fifteen years, about ninety percent of large company "
              "fund managers did worse than the S and P five hundred. The pros mostly can't beat it, so just own it.",
         items=[SEC(2, "Why Not Pick Stocks?", 680, BLUEH), B("Over 15 years, pro fund managers", 730, BLUEH),
                B("lost to the S&P 500:", 778, BLUEH), BIG("90%", 530, 800),
                NOTE("SPIVA, June 2026", 700, 790, GREYH, 24, arrow=False),
                B("So don't beat it... own it", 845, BLUEH, hl="own it", hlc="green")]),
    dict(line="Number three. Keep your fees tiny. The average index stock E T F charged just zero point one four percent in "
              "twenty twenty five. On a hundred thousand dollars, a one percent fee costs you a thousand dollars a year. "
              "Zero point one four percent is a hundred and forty.",
         items=[SEC(3, "Keep Fees Tiny", 915, GREENH), B("Avg index stock ETF: 0.14%/yr", 965, GREENH, hl="0.14%"),
                B("$100K x 1% fee = $1,000 a year", 1007, GREENH),
                B("$100K x 0.14% = $140 a year", 1049, GREENH), CHART(850, 1050, 0.8)]),
    dict(line="Number four. The math. Say your thirty thousand earns a hypothetical seven percent a year. That's not guaranteed. "
              "Left alone, it passes a hundred thousand in about eighteen years. "
              "But add five hundred dollars a month, and you get there in under seven years.",
         items=[SEC(4, "The $30K Math*", 1140, ORANGE), B("$30K alone at 7%/yr: ~18 years", 1190, ORANGE),
                B("$30K + $500/month:", 1240, ORANGE, hl="$500/month", hlc="orange"), BIG("< 7 years", 530, 1248),
                T("*hypothetical 7%, not guaranteed", 170, 1295, 24, GREY)]),
    dict(line="Number five. Then do this. Invest every month, automatically. Don't sell when the market drops. "
              "And use your four oh one k or I R A when you can. If this helped, follow for more.",
         items=[SEC(5, "Then Do This", 1380, PURPLE), B("Invest every month, automatically", 1430, PURPLE),
                B("Don't sell when it drops", 1472, PURPLE, hl="Don't sell", hlc="yellow"),
                B("Use your 401(k) or IRA", 1514, PURPLE), HEART(820, 1480, 0.8),
                T("Educational, not financial advice. *Hypothetical, not guaranteed.", 120, 1612, 21, GREY)]),
]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n03")
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n03-index-funds-30k.mp4", "/home/claude/short/notebook/work_n03")
