"""Notebook Short #04 — 'How to Know When to Invest in the Stock Market'. Point mode.
python3 n04_when_to_invest.py [stills]
FACTS (checked 2026-12-29):
  Credit cards: "The average U.S. credit card interest rate was unchanged in December, remaining at 24.00%" (new-card offers,
    LendingTree, updated Dec 09, 2026: lendingtree.com/credit-cards/study/average-credit-card-interest-rate-in-america/).
    Fed figure for all existing accounts: 21.19% (Q3 2026) -> narration says "around twenty-four percent" for new cards.
  FINRA "Financial Foundations" (finra.org/investors/personal-finance/start-emergency-fund):
    "Financial planners often recommend the equivalent of three to six months of living expenses"; keep it "in a liquid
    (easily accessible), interest-bearing account" such as a savings account; "The money you save by paying off
    high-interest debt might exceed the average returns available from most investments."
  "Money you won't need for 5+ years" = common rule of thumb for stock money (said as a rule of thumb, not a law).
  Motley Fool, Oct 17 2026 (author's math on an S&P 500 index fund's dividend-adjusted closes, Oct 12 2006 -> Oct 12 2026):
    $10,000 fully invested -> about $82,300 (~11%/yr); missing the 10 best days -> about $35,700 (under 7%/yr), i.e. ~57% less;
    "seven of the fund's 10 best days came within two weeks of one of its 10 worst."
MATH:
  Emergency fund on $3,000/month of expenses: 3 x 3,000 = $9,000 to 6 x 3,000 = $18,000.
  1 - 35,700/82,300 = 56.6% -> "more than half"; (82,300/10,000)^(1/20) = 1.111 -> ~11%; (35,700/10,000)^(1/20) = 1.066 -> under 7%.
Past performance doesn't guarantee future results. Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert 3 * 3000 == 9000 and 6 * 3000 == 18000
assert 0.5 < 1 - 35700 / 82300 < 0.58
assert 0.105 < (82300 / 10000) ** (1 / 20) - 1 < 0.115 and (35700 / 10000) ** (1 / 20) - 1 < 0.07

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "When Should You Invest?\n(4 Checks First)"
title = T("When To Invest", 0, 300, 112, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("4 checks before the stock market", 0, 360, 42, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="How do you know when you're ready to invest in the stock market? Here are four checks, explained simply.",
         items=[title, sub, BULB(150, 230), BULB(930, 230, 1.0, PINK)]),
    dict(line="Number one. Pay off high interest debt first. New credit cards charge around twenty four percent a year. "
              "No investment reliably beats that, so paying off the card is like a guaranteed return.",
         items=[SEC(1, "Kill Card Debt First", 455, GREYH), B("Avg new card APR: 24% (Dec 2026)", 505, hl="24%", hlc="pink"),
                B("Stocks don't reliably beat that", 547),
                B("Paying it off = a sure \"return\"", 589), NOTE("do this first!", 645, 589, RED, 28)]),
    dict(line="Number two. Have an emergency fund. Planners often say three to six months of living expenses, "
              "in a savings account you can get to anytime. If you spend three thousand a month, that's nine to eighteen thousand.",
         items=[SEC(2, "Emergency Fund", 700, BLUEH), B("3 to 6 months of expenses", 750, BLUEH, hl="3 to 6 months", hlc="blue"),
                B("In savings you can reach anytime", 792, BLUEH),
                B("$3K/month spending =", 840, BLUEH), BIG("$9K-$18K", 530, 850, size=58)]),
    dict(line="Number three. Only invest money you won't need soon. A common rule of thumb is five years or more. "
              "Stocks can drop a lot in a single year, so rent money and next year's tuition stay in savings.",
         items=[SEC(3, "Money For 5+ Years", 945, GREENH), B("Stocks can drop a lot in a year", 995, GREENH),
                B("Won't need it for 5+ years? Invest", 1037, GREENH, hl="5+ years"),
                B("Rent & tuition money stays in savings", 1079, GREENH), CHART(860, 1000, 0.7)]),
    dict(line="Number four. Then stop waiting for the perfect time. Ten thousand dollars in an S and P five hundred fund for twenty years "
              "grew to about eighty two thousand. Missing just the ten best days left about thirty six thousand. "
              "And most of those best days came within two weeks of the worst ones.",
         items=[SEC(4, "Don't Time It", 1170, ORANGE), B("$10K in an S&P 500 fund, 2006-2026:", 1220, ORANGE),
                BIG("$82,300", 230, 1300), NOTE("missed 10 best days: $35,700", 520, 1290, RED, 26),
                B("Best days came near the worst days", 1350, ORANGE, hl="near the worst", hlc="orange")]),
    dict(line="Ready? Invest a set amount every month, automatically, and grab your four oh one k match first. "
              "If this helped, follow for more.",
         items=[SEC(5, "Ready? Start", 1440, PURPLE), B("Same amount every month, on autopilot", 1490, PURPLE),
                B("Get your 401(k) match first", 1532, PURPLE, hl="401(k) match", hlc="green"), HEART(800, 1520, 0.8),
                T("Educational, not financial advice. Past returns aren't guaranteed.", 120, 1612, 21, GREY)]),
]

if __name__ == "__main__":
    for sc in PAGE:
        for it in sc["items"]:
            if "w" in it and "x" in it and it["k"] in ("b", "sec", "note", "big", "t"):
                assert it["x"] + it["w"] + (70 if it["k"] == "sec" else 0) <= 990, (it.get("text"), it["x"] + it["w"])
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n04", times=(1.0, 8.0, 20.0, 30.0))
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n04-when-to-invest.mp4", "/home/claude/short/notebook/work_n04")
