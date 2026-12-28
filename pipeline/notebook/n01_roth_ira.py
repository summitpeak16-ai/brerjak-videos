"""Notebook Short #01 — 'Roth IRA (Explained Simply)'. Point mode: finished page, the hand points while explaining.
python3 n01_roth_ira.py [stills]
FACTS (checked 2026-12-27):
  IRA = Individual Retirement Account. Roth IRA: contributions are after-tax (no deduction now); qualified withdrawals
  (age 59 1/2 AND account open 5+ years) are tax-free, growth included. Contributions (not earnings) can come out any
  time tax- and penalty-free. Need earned income; income limits apply to high earners.
  2027 IRA limit $7,500; catch-up for 50+ $1,100 -> $8,600 (IRS IR-2026-136, Nov 12 2026).
MATH (hypothetical 7%/yr compounded monthly, not guaranteed): $500/mo x 360 = $180,000 in;
  FV = 500*((1+0.07/12)^360-1)/(0.07/12) = $609,985 (~$610K); growth $429,985 (~$430K), tax-free in a Roth.
Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

r = 0.07 / 12
FV = 500 * ((1 + r) ** 360 - 1) / r
assert round(FV) == 609985 and round(FV - 180000) == 429985 and 7500 + 1100 == 8600

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "Roth IRA\n(Explained Simply)"
title = T("ROTH IRA", 0, 300, 132, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("explained simply", 0, 360, 44, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Here's the Roth IRA, explained simply. It might be the best money account most people never open.",
         items=[title, sub, BULB(title["x"] - 60, 230), BULB(title["x"] + title["w"] + 60, 230, 1.0, PINK)]),
    dict(line="Number one. What is it? I R A stands for Individual Retirement Account. "
              "It's an account you invest inside of, for your retirement.",
         items=[SEC(1, "What Is It?", 455, GREYH), B("Individual Retirement Account", 505),
                B("An account you INVEST inside", 547), NOTE("for retirement", 640, 547)]),
    dict(line="Number two. How it works. You put in money you've already paid tax on. It grows, and you don't pay tax on that growth. "
              "Then in retirement, after fifty nine and a half, you take it all out tax free.",
         items=[SEC(2, "How It Works", 640, BLUEH), B("Put in money you already paid tax on", 690, BLUEH),
                B("It grows... no tax on the growth", 732, BLUEH), B("Take it out TAX-FREE at 59½", 774, BLUEH, hl="TAX-FREE", hlc="green"),
                NOTE("(account open 5+ yrs)", 640, 774, GREYH, 26, False)]),
    dict(line="Number three. Why it's so powerful. Say you invest five hundred dollars a month for thirty years. "
              "That's a hundred eighty thousand you put in. At seven percent a year, it could grow to about six hundred ten thousand. "
              "And that four hundred thirty thousand of growth? Zero tax.",
         items=[SEC(3, "Why It's Powerful", 870, GREENH), B("$500/month for 30 years", 920), B("= $180K you put in", 962),
                NOTE("at 7%/yr*", 560, 962, GREYH, 28, False), BIG("~$610K", 610, 1050),
                B("$430K of growth = $0 tax", 1100, GREENH, hl="$0 tax", hlc="green"), CHART(170, 1060, 0.9)]),
    dict(line="Number four. The rules. For 2027 you can put in up to seven thousand five hundred dollars, or eighty six hundred if you're over fifty. "
              "You need income from a job, there are income limits if you earn a lot, and the money you put in can come back out any time.",
         items=[SEC(4, "The Rules", 1195, ORANGE), B("2027 limit: $7,500 a year", 1245, ORANGE, hl="$7,500"),
                NOTE("$8,600 if 50+", 640, 1245, ORANGE), B("Need income from a job", 1287, ORANGE),
                B("Income limits if you earn a lot", 1329, ORANGE), B("What you put in: out anytime", 1371, ORANGE)]),
    dict(line="Number five. How to start. Open one at any online brokerage. Pick a low cost index fund. And set it to invest automatically every month. "
              "If this helped, follow for more and send it to someone who needs it.",
         items=[SEC(5, "How To Start", 1465, PURPLE), B("Open one at any online brokerage", 1515, PURPLE),
                B("Pick a low-cost index fund", 1557, PURPLE), B("Automate it every month", 1599, PURPLE, hl="Automate", hlc="orange"),
                HEART(860, 1545, 0.8), T("*hypothetical, not guaranteed. Educational, not financial advice.", 120, 1640, 21, GREY)]),
]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n01")
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n01-roth-ira.mp4", "/home/claude/short/notebook/work_n01")
