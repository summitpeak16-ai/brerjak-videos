"""Notebook Short #07 — '4 Baby Steps to Financial Freedom'. Point mode.
python3 n07_baby_steps.py [stills]
FACTS (checked 2027-01-01):
  Fed, "Economic Well-Being of U.S. Households in 2025" (May 2026), federalreserve.gov/publications/
    2026-economic-well-being-of-us-households-in-2025-executive-summary.htm: "Sixty-three percent of adults said they would
    cover a hypothetical $400 emergency expense exclusively using cash, savings, or a credit card paid off at the next
    statement." Savings page: "In 2025, 55 percent of adults said they had set aside money for three months of expenses".
  Fed G.19 Consumer Credit (released Dec. 7, 2026), federalreserve.gov/releases/g19/Current/: commercial bank interest
    rate on credit card plans, accounts assessed interest, 2026 Q3: 22.36% (all accounts 21.19%).
  IRS IR-2026-136 (Nov. 12, 2026): 2027 401(k) employee deferral limit $25,500 (the 6% example is far below it).
  3-6 months of expenses for a full emergency fund and ~15% of income for retirement are common planning guidelines,
    presented as guidelines, not rules. No brands. No return is assumed.
MATH: 401(k) example: $60,000 salary x 6% = $3,600; a 50% match on that = $1,800 free.
  Card example: $5,000 x 22.36% = $1,118 a year in interest (simple annual approximation, "about $1,100").
  Emergency fund: $3,000/month expenses x 3 = $9,000; x 6 = $18,000.
Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert 60000 * 6 // 100 == 3600 and 3600 // 2 == 1800 and 3600 < 25500
assert round(5000 * 0.2236) == 1118
assert 3000 * 3 == 9000 and 3000 * 6 == 18000

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "4 Baby Steps To\nFinancial Freedom"
title = T("4 Baby Steps", 0, 300, 96, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("to financial freedom (in order!)", 0, 362, 44, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Here are the four baby steps to financial freedom. And the order really matters.",
         items=[title, sub, BULB(140, 230), BULB(950, 230, 1.0, PINK)]),
    dict(line="Step one. A starter emergency fund. Put your first thousand dollars in a separate savings account, "
              "just for surprises. According to the Federal Reserve, only sixty three percent of adults "
              "could cover a four hundred dollar emergency with cash.",
         items=[SEC(1, "Starter Emergency Fund", 455, GREYH), B("First $1,000 in savings", 505),
                B("Only for real surprises", 547),
                NOTE("only 63% can cover $400 (Fed)", 560, 590, GREYH, 26, False)]),
    dict(line="Step two. Grab your four oh one k match. Say you make sixty thousand dollars and put in six percent. "
              "That's thirty six hundred. If your job matches fifty percent, they add eighteen hundred dollars. "
              "That's free money. Don't leave it on the table.",
         items=[SEC(2, "Get The 401(k) Match", 680, BLUEH), B("$60K salary x 6% = $3,600", 730, BLUEH),
                B("50% match = +$1,800 FREE", 772, BLUEH, hl="+$1,800 FREE", hlc="blue"),
                NOTE("free money!", 700, 820, BLUEH, 30)]),
    dict(line="Step three. Kill high interest debt. The average credit card rate is about twenty two percent. "
              "On a five thousand dollar balance, that's about eleven hundred dollars a year, just in interest. "
              "Pay the minimums on everything, and throw every extra dollar at one card until it's gone.",
         items=[SEC(3, "Kill High-Interest Debt", 920, GREENH), B("Avg card APR: 22.36%", 970, GREENH, hl="22.36%", hlc="pink"),
                B("$5,000 balance = ~$1,100/yr", 1012, GREENH), B("Extra $ at one card at a time", 1054, GREENH),
                NOTE("(Fed, Q3 2026)", 640, 970, GREENH, 26, False)]),
    dict(line="Step four. Build the full emergency fund, three to six months of expenses. "
              "If you spend three thousand a month, that's nine to eighteen thousand dollars. "
              "Then invest about fifteen percent of your income for retirement, every single month. "
              "If this helped, follow for more.",
         items=[SEC(4, "Full Fund, Then Invest", 1160, ORANGE), B("3-6 months of expenses", 1210, ORANGE),
                B("$3K/mo = $9K to $18K", 1252, ORANGE, hl="$9K to $18K", hlc="orange"),
                B("Then invest ~15% of income", 1294, ORANGE),
                BIG("15%", 560, 1390), CHART(820, 1420, 0.7), HEART(300, 1480, 0.8),
                T("Educational, not financial advice. Guidelines, not rules.", 120, 1610, 22, GREY)]),
]

if __name__ == "__main__":
    for sc in PAGE:
        for it in sc["items"]:
            if "w" in it and "x" in it and it["k"] in ("b", "sec", "note", "big", "t"):
                assert it["x"] + it["w"] + (70 if it["k"] == "sec" else 0) <= 990, (it.get("text"), it["x"] + it["w"])
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n07", times=(1.0, 8.0, 20.0, 30.0))
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n07-baby-steps.mp4", "/home/claude/short/notebook/work_n07")
