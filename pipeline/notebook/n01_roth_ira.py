"""Notebook Short #01 — 'Roth IRA (Explained In Simple Steps)'. python3 n01_roth_ira.py [stills]
FACTS (checked 2026-12-27):
  IRA = Individual Retirement Account: a retirement account you invest inside, with tax perks.
  Traditional IRA: deduct now (if eligible), pay tax on withdrawals. Roth IRA: no deduction now (after-tax money),
  qualified withdrawals (age 59 1/2 AND account open 5+ years) are 100% tax-free, growth included.
  Contributions (not earnings) can come out any time tax- and penalty-free. Need earned income; income limits apply.
  2027 IRA contribution limit $7,500; catch-up for 50+ $1,100 -> $8,600 (IRS IR-2026-136, Nov 12 2026).
MATH (hypothetical 7%/yr, compounded monthly, not guaranteed): $500/month x 360 months = $180,000 contributed;
  future value = 500 * ((1 + 0.07/12)^360 - 1) / (0.07/12) = $609,985 -> ~$610K; growth = $429,985 -> ~$430K, tax-free in a Roth.
  $500 x 12 = $6,000/yr, under the $7,500 limit. Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

r = 0.07 / 12
FV = 500 * ((1 + r) ** 360 - 1) / r
assert round(FV) == 609985 and round(FV - 180000) == 429985 and 500 * 12 <= 7500 and 7500 + 1100 == 8600

TITLE = "Roth IRA\n(Explained In Simple Steps)"
t1 = T("Roth IRA", 0, 258, 92, RED, "Caveat"); t1["x"] = 545 - t1["w"] / 2
t2 = T("(Explained In Simple Steps)", 0, 316, 50, RED, "Caveat"); t2["x"] = 545 - t2["w"] / 2
HS, BS = 46, 33  # heading / bullet sizes
PAGE = [
    dict(line="Here's the Roth IRA, explained simply, because it might be the best money account most people never open.",
         items=[t1, t2, U(t2["x"], t2["x"] + t2["w"], 334)]),
    dict(line="So first, what is it? I R A stands for Individual Retirement Account. "
              "It's an account you invest inside of, for your retirement, and the government gives it special tax perks.",
         items=[H(1, "What Is It?", 425, size=HS), C("Individual Retirement Account", 478, size=BS),
                C("You INVEST inside it → for retirement", 522, size=BS), C("Comes with tax perks", 566, GREEN, BS, hl="tax perks", hlc="green")]),
    dict(line="Now here's the Roth part. You put in money you've already paid tax on. That's it. "
              "Every dollar it grows into after that, you take out completely tax free in retirement.",
         items=[H(2, "Roth = Pay Tax NOW, Not Later", 650, size=HS), C("Put in money you already paid tax on", 703, size=BS),
                C("It grows... and you never pay tax again", 747, size=BS), C("Withdraw 100% TAX-FREE at 59½", 791, GREEN, BS, hl="TAX-FREE", hlc="green")]),
    dict(line="Why does that matter? Say you invest five hundred dollars a month for thirty years. "
              "You put in a hundred eighty thousand. At seven percent a year, that could grow to about six hundred ten thousand. "
              "That's four hundred thirty thousand dollars of growth, and in a Roth, you pay zero tax on it.",
         items=[H(3, "Why It's So Powerful", 1120, size=HS), C("$500/month for 30 years (7%/yr*)", 1173, size=BS),
                C("You put in $180K → grows to ~$610K", 1217, size=BS, hl="~$610K"),
                C("~$430K of growth = $0 tax", 1261, GREEN, BS, hl="$0 tax", hlc="green"), HEART(880, 1085, 0.8)]),
    dict(line="The rules. For 2027 you can add up to seven thousand five hundred a year, or eighty six hundred if you're over fifty. "
              "You need income from a job. And the money you put in can come back out any time.",
         items=[H(4, "The Rules", 1330, size=HS), C("2027 limit: $7,500/yr ($8,600 if 50+)", 1383, size=BS, hl="$7,500/yr"),
                C("Need job income · put-in $ out anytime", 1427, size=BS)]),
    dict(line="How to start. Open one at any online brokerage, pick a low cost index fund, and set it to invest automatically every month. "
              "Send this to someone who needs to start.",
         items=[H(5, "How To Start", 1497, size=HS), C("Open at a brokerage → index fund", 1550, size=BS),
                C("Automate it monthly", 1594, size=BS, hl="Automate", hlc="orange"),
                T("*hypothetical, not guaranteed. Educational, not advice.", 150, 1636, 22, GREY)]),
]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills(PAGE, TITLE, "/home/claude/short/notebook/stills_n01")
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build(PAGE, TITLE, "/home/claude/short/notebook/n01-roth-ira.mp4", "/home/claude/short/notebook/work_n01")
