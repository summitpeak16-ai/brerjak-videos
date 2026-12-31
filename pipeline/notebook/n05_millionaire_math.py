"""Notebook Short #05 — 'Can the Stock Market Make You a Millionaire? (The Real Math)'. Point mode.
python3 n05_millionaire_math.py [stills]
FACTS (checked 2026-12-30):
  IRS IR-2026-136 (Nov. 12, 2026), irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500:
    2027 401(k)/403(b)/gov 457/TSP employee deferral "increased to $25,500, up from $24,500 for 2026";
    age-50+ catch-up $8,500 -> "up to $34,000 each year, starting in 2027"; IRA limit "remains $7,500" (catch-up $1,100).
  SEC Investor.gov bulletin on fees (updated July 23, 2025): "$100,000 ... grows 4% annually over 20 years":
    0.25% fee ~ $208,000, 0.50% ~ $198,000, 1.00% ~ $179,000; "Over time, even small ongoing fees have a big impact".
  Returns below are HYPOTHETICAL (7%/yr, compounded monthly), not guaranteed; a 1% yearly fee is modelled as 7% - 1% = 6%.
MATH (FV of $P/month for n months at annual rate a: P*((1+a/12)^n - 1)/(a/12)):
  $500/mo x 40 yrs @7%  = $1,312,407 (~$1.31M); money put in 500*480 = $240,000.
  $500/mo x 30 yrs @7%  = $609,985 (~$610K)  -> starting 10 years earlier roughly doubles it (2.15x).
  Monthly needed for $1,000,000 @7%: 40 yrs $380.98 (~$381); 30 yrs $819.69 (~$820).
  $500/mo x 40 yrs @6% (1% fee) = $995,745 (~$996K) -> fee costs $316,661 (~$317K).
Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

def fv(p, a, n):
    r = a / 12
    return p * ((1 + r) ** n - 1) / r
assert round(fv(500, .07, 480)) == 1312407 and round(fv(500, .07, 360)) == 609985 and 500 * 480 == 240000
assert round(1e6 / fv(1, .07, 480)) == 381 and round(1e6 / fv(1, .07, 360)) == 820
assert round(fv(500, .06, 480)) == 995745 and round(fv(500, .07, 480) - fv(500, .06, 480)) == 316661
assert 2.1 < fv(500, .07, 480) / fv(500, .07, 360) < 2.2 and 25500 + 8500 == 34000

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "Stock Market Millionaire?\n(The Real Math)"
title = T("Million $ Math", 0, 300, 112, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("can stocks really make you rich?", 0, 360, 42, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Can the stock market really make you a millionaire? Let's do the real math, explained simply.",
         items=[title, sub, BULB(150, 230), BULB(930, 230, 1.0, PINK)]),
    dict(line="Number one. Time is the biggest lever. Say you invest five hundred dollars a month for forty years. "
              "At seven percent a year, that could grow to about one point three million. "
              "Do the same thing for only thirty years, and it's about six hundred ten thousand. Ten extra years roughly doubles it.",
         items=[SEC(1, "Time Is Everything", 455, GREYH), B("$500/month for 40 years at 7%*", 505),
                BIG("~$1.31M", 230, 590), NOTE("30 years: ~$610K", 520, 580, RED, 28),
                B("10 more years = about DOUBLE", 640, hl="DOUBLE", hlc="pink")]),
    dict(line="Number two. How much do you need each month? To reach one million at seven percent, "
              "it's about three hundred eighty one dollars a month over forty years, "
              "or about eight hundred twenty a month if you only have thirty.",
         items=[SEC(2, "How Much A Month?", 740, BLUEH), B("Goal: $1,000,000 at 7%*", 790, BLUEH),
                B("40 years: ~$381 a month", 832, BLUEH, hl="~$381", hlc="blue"),
                B("30 years: ~$820 a month", 874, BLUEH), CHART(800, 880, 0.75)]),
    dict(line="Number three. Watch the fees. That same five hundred a month for forty years, with a one percent yearly fee, "
              "ends up around nine hundred ninety six thousand instead of one point three million. "
              "That fee quietly ate about three hundred seventeen thousand dollars. So pick low cost index funds.",
         items=[SEC(3, "Watch The Fees", 975, GREENH), B("Same plan + a 1% yearly fee:", 1025, GREENH),
                B("~$996K instead of ~$1.31M", 1067, GREENH),
                NOTE("the fee ate ~$317K!", 560, 1115, RED, 30),
                B("Pick low-cost index funds", 1163, GREENH, hl="low-cost", hlc="green")]),
    dict(line="Number four. Use tax advantaged accounts. For 2027 you can put up to twenty five thousand five hundred dollars into a four oh one k, "
              "or thirty four thousand if you're fifty or older, and seven thousand five hundred into an I R A. "
              "And always grab your employer match first. That's free money.",
         items=[SEC(4, "Use Tax Breaks", 1260, ORANGE), B("2027 401(k): $25,500", 1310, ORANGE, hl="$25,500"),
                NOTE("$34,000 if 50+", 560, 1310, ORANGE, 28), B("2027 IRA: $7,500", 1352, ORANGE),
                B("Get the employer match first", 1394, ORANGE, hl="match", hlc="orange")]),
    dict(line="Number five. Stay the course. Automate it every month, and don't sell when the market drops. "
              "Slow and boring is how most millionaires get there. If this helped, follow for more.",
         items=[SEC(5, "Stay The Course", 1480, PURPLE), B("Automate it every month", 1530, PURPLE),
                B("Don't panic-sell in a drop", 1572, PURPLE, hl="Don't panic-sell", hlc="pink"), HEART(800, 1550, 0.8),
                T("*hypothetical, not guaranteed. Educational, not financial advice.", 120, 1622, 21, GREY)]),
]

if __name__ == "__main__":
    for sc in PAGE:
        for it in sc["items"]:
            if "w" in it and "x" in it and it["k"] in ("b", "sec", "note", "big", "t"):
                assert it["x"] + it["w"] + (70 if it["k"] == "sec" else 0) <= 990, (it.get("text"), it["x"] + it["w"])
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n05", times=(1.0, 8.0, 20.0, 30.0))
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n05-millionaire-math.mp4", "/home/claude/short/notebook/work_n05")
