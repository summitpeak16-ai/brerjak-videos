"""Notebook Short #06 — 'Roth IRA vs Roth 401(k): Which One Should You Use?'. Point mode.
python3 n06_roth_ira_vs_401k.py [stills]
FACTS (checked 2026-12-31):
  IRS IR-2026-136 (Nov. 12, 2026), irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500:
    2027 401(k)/403(b)/gov 457/TSP employee deferral "increased to $25,500"; age-50+ catch-up $8,500 ->
    "up to $34,000 each year, starting in 2027"; ages 60-63 catch-up $11,750; IRA limit "remains $7,500", catch-up $1,100.
    2027 Roth IRA phase-out: singles/HoH $158,000-$173,000; married filing jointly $250,000-$260,000.
  IRS IR-2024-309 (Dec. 10, 2024): designated Roth accounts in 401(k)/403(b) plans are not subject to RMDs while the
    owner is alive, from 2024 (SECURE 2.0). Roth IRAs never had lifetime RMDs.
  ThinkAdvisor (Dec. 7, 2023): "Roth 401(k)s do not have an income limit"; Kiplinger (upd. Feb. 2, 2026): employers may
    now put matching contributions into the Roth 401(k) (optional; taxed as income); many plans still match pre-tax.
  Both: after-tax money in; qualified withdrawals (59 1/2 and 5-year rule) tax-free. Roth IRA contributions (not
    earnings) can be withdrawn anytime tax- and penalty-free.
MATH: both accounts in 2027: 25,500 + 7,500 = $33,000/yr; age 50+: 34,000 + 8,600 = $42,600/yr.
No return is assumed in this Short. Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert 25500 + 7500 == 33000 and 25500 + 8500 == 34000 and 7500 + 1100 == 8600 and 34000 + 8600 == 42600

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "Roth IRA vs Roth 401(k)\n(Which One?)"
title = T("Roth IRA vs 401(k)", 0, 300, 92, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("which one should you use?", 0, 360, 44, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Roth I R A, or Roth four oh one k? Which one should you use? Here it is, explained simply.",
         items=[title, sub, BULB(140, 230), BULB(950, 230, 1.0, PINK)]),
    dict(line="Number one. What they have in common. With both, you put in money you've already paid tax on. "
              "It grows, and after fifty nine and a half you take it out tax free. Growth included.",
         items=[SEC(1, "Same Idea", 455, GREYH), B("Put in money already taxed", 505),
                B("It grows... then TAX-FREE out", 547, hl="TAX-FREE", hlc="green"),
                NOTE("at 59½ (5+ yrs open)", 650, 547, GREYH, 26, False)]),
    dict(line="Number two. The Roth four oh one k. You get it through your job, straight from your paycheck. "
              "For 2027 you can put in up to twenty five thousand five hundred dollars, or thirty four thousand if you're fifty or older. "
              "And there's no income limit.",
         items=[SEC(2, "Roth 401(k)", 680, BLUEH), B("Through your job, from your paycheck", 730, BLUEH),
                B("2027 limit: $25,500", 772, BLUEH, hl="$25,500", hlc="blue"), NOTE("$34,000 if 50+", 560, 772, BLUEH, 28),
                B("NO income limit", 814, BLUEH)]),
    dict(line="Number three. The Roth I R A. You open it yourself, at any brokerage. The limit is seven thousand five hundred, "
              "or eighty six hundred if you're over fifty. It has income limits: for singles it phases out between one fifty eight and one seventy three thousand. "
              "But you get way more investment choices, and the money you put in can come back out any time.",
         items=[SEC(3, "Roth IRA", 910, GREENH), B("You open it yourself", 960, GREENH),
                B("2027 limit: $7,500", 1002, GREENH, hl="$7,500", hlc="green"), NOTE("$8,600 if 50+", 560, 1002, GREENH, 28),
                B("Income limit: $158K-$173K single", 1044, GREENH), B("More choices + contributions out anytime", 1086, GREENH)]),
    dict(line="Number four. You don't have to pick just one. You can use both in the same year. "
              "That's up to thirty three thousand dollars a year growing tax free. "
              "And neither one forces you to take money out while you're alive.",
         items=[SEC(4, "Use Both!", 1180, ORANGE), B("$25,500 + $7,500 =", 1230, ORANGE),
                BIG("$33,000/yr", 540, 1240), B("No forced withdrawals (RMDs)", 1290, ORANGE, hl="No forced", hlc="orange"),
                CHART(820, 1320, 0.7)]),
    dict(line="Number five. The order. First, put enough in your four oh one k to get the full employer match. That's free money. "
              "Then fill up your Roth I R A. Then go back and add more to the four oh one k. If this helped, follow for more.",
         items=[SEC(5, "The Order", 1385, PURPLE), B("1) 401(k) up to the full match", 1435, PURPLE, hl="full match", hlc="pink"),
                B("2) Then max your Roth IRA", 1477, PURPLE), B("3) Then more into the 401(k)", 1519, PURPLE),
                HEART(860, 1490, 0.8), T("Educational, not financial advice. 2027 IRS limits.", 120, 1610, 22, GREY)]),
]

if __name__ == "__main__":
    for sc in PAGE:
        for it in sc["items"]:
            if "w" in it and "x" in it and it["k"] in ("b", "sec", "note", "big", "t"):
                assert it["x"] + it["w"] + (70 if it["k"] == "sec" else 0) <= 990, (it.get("text"), it["x"] + it["w"])
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n06", times=(1.0, 8.0, 20.0, 30.0))
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n06-roth-ira-vs-401k.mp4", "/home/claude/short/notebook/work_n06")
