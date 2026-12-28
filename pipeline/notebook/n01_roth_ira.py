"""Notebook Short #01 — 'Roth IRA (Explained In Simple Steps)'. python3 n01_roth_ira.py [stills]
FACTS (checked 2026-12-27):
  2027 IRA contribution limit $7,500 (unchanged), catch-up for 50+ $1,100 -> $8,600 (IRS IR-2026-136, Nov 12 2026).
  Roth IRA: contributions are made with after-tax money; contributions (not earnings) can be withdrawn any time
  tax- and penalty-free; earnings come out tax-free in a qualified distribution (age 59 1/2 AND the account open
  5+ years). You need earned income; high earners face income limits. Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert 7500 + 1100 == 8600

TITLE = "Roth IRA\n(Explained In Simple Steps)"
t1 = T("Roth IRA", 0, 262, 92, RED, "Caveat"); t1["x"] = 545 - t1["w"] / 2
t2 = T("(Explained In Simple Steps)", 0, 322, 50, RED, "Caveat"); t2["x"] = 545 - t2["w"] / 2
PAGE = [
    dict(line="Here's the Roth IRA, explained in simple steps. It's one of the most powerful accounts you can open.",
         items=[t1, t2, U(t2["x"], t2["x"] + t2["w"], 340), T("→ Individual Retirement Account", 470, 392, 32, BLUE)]),
    dict(line="Step one. Open an account. Most online brokerages let you do it in about ten minutes. "
              "You just need earned income from a job, and very high earners have income limits.",
         items=[H(1, "Open An Account", 470), C("Any online brokerage, ~10 mins", 530),
                C("You need earned income (a job)", 582), C("High earners: income limits apply", 634, GREY)]),
    dict(line="Step two. Add money you've already paid tax on. For 2027, you can put in up to seven thousand five hundred dollars, "
              "or eighty six hundred if you're fifty or older.",
         items=[H(2, "Add After-Tax $$", 730), C("2027 limit:  $7,500", 792, hl="$7,500"),
                C("Age 50+:  $8,600", 844, hl="$8,600")]),
    dict(line="Step three. And this is where a lot of people mess up. You have to actually invest it. "
              "Cash just sitting in the account doesn't grow. A simple low cost index fund is how most people start.",
         items=[H(3, "Invest The $$", 1140), C("Cash just sitting = no growth", 1200, RED),
                C("Low-cost index fund → simple start", 1252), HEART(880, 1100, 0.8)]),
    dict(line="Step four. Taking it out. The money you put in can come out any time. And after age fifty nine and a half, "
              "once the account is five years old, all the growth comes out tax free.",
         items=[H(4, "Withdraw The $$", 1345), C("What you put in: any time", 1405),
                C("Growth: TAX-FREE after 59½", 1457, GREEN, hl="TAX-FREE", hlc="green"), C("(account open 5+ years)", 1505, GREY, 32, 244)]),
    dict(line="You pay the tax once, and never again on the growth. That's why it's so powerful. "
              "Save this for later, and send it to someone starting their first job.",
         items=[T("Pay tax once → never again on growth", 150, 1580, 38, BLACK, bold=True), U(150, 860, 1596, RED)]),
]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(PAGE, TITLE, "/home/claude/short/notebook/stills_n01")
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build(PAGE, TITLE, "/home/claude/short/notebook/n01-roth-ira.mp4", "/home/claude/short/notebook/work_n01")
