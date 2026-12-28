"""Notebook Short #02 — 'How To Buy A House (Beginner Steps)'. Point mode: finished page, the hand points while explaining.
python3 n02_buy_a_house.py [stills]
FACTS (checked 2026-12-27):
  FHA: credit score 580+ -> minimum down payment 3.5%; 500-579 -> 10%; under 500 doesn't qualify; lenders may set
    higher minimums (e.g. 600 or 620). Experian "FHA Loan Down Payment Requirements" (updated 2025-04-09);
    NerdWallet "FHA Loans: What to Know in 2026".
  Conventional: as low as 3% down (Fannie Mae HomeReady, for lower/nontraditional incomes, income <= 80% of area
    median) — yourhome.fanniemae.com/buy/homeready.
  PMI: a conventional loan with less than 20% down usually needs private mortgage insurance (Chase, Experian).
    You can ask to cancel it when the balance is scheduled to hit 80% of the home's original value; the servicer must
    end it automatically at 78% (CFPB Ask CFPB #202, reviewed 2026-08-28).
  Closing costs: generally 2-5% of the loan amount (Chase "How much are closing costs").
  Pre-approval: a lender reviews income, debts and credit and says how much you can borrow (general practice).
MATH: $300,000 x 3.5% = $10,500; $300,000 loan x 2% = $6,000, x 5% = $15,000.
Educational, not personal financial advice."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_lib import *

assert round(300000 * 0.035) == 10500 and round(300000 * 0.02) == 6000 and round(300000 * 0.05) == 15000

PINK, GREYH, BLUEH, GREENH, ORANGE, PURPLE = "#e8457a", "#7a7a80", "#2f6fd0", "#1f9a5a", "#f0782c", "#8a4fd0"
TITLE = "How To Buy A House\n(Beginner Steps)"
title = T("BUY A HOUSE", 0, 300, 132, PINK, "Caveat"); title["x"] = 545 - title["w"] / 2
sub = T("beginner steps", 0, 360, 44, PINK, "Caveat"); sub["x"] = 545 - sub["w"] / 2
PAGE = [
    dict(line="Here's how to buy your first house, step by step. Save this one.",
         items=[title, sub, BULB(title["x"] - 60, 230), BULB(title["x"] + title["w"] + 60, 230, 1.0, PINK)]),
    dict(line="Step one. Check your credit. With an F H A loan, a score of five eighty or higher lets you put down "
              "just three and a half percent. From five hundred to five seventy nine, it's ten percent down. "
              "And a lot of lenders want a little more than the minimum.",
         items=[SEC(1, "Check Your Credit", 455, GREYH), B("580+ score = 3.5% down", 505, hl="3.5% down", hlc="green"),
                NOTE("FHA loan", 650, 505, GREYH, 28), B("500-579 score = 10% down", 547),
                B("Many lenders want a bit more", 589)]),
    dict(line="Step two. Save your down payment. Some conventional loans start at three percent down, F H A at three and a half. "
              "On a three hundred thousand dollar house, three and a half percent is ten thousand five hundred dollars. "
              "And if you put less than twenty percent down on a conventional loan, you'll pay mortgage insurance, P M I.",
         items=[SEC(2, "Save The Down Payment", 670, BLUEH), B("Conventional: as low as 3% down", 720, BLUEH),
                B("FHA: 3.5% down", 762, BLUEH), B("$300K house x 3.5% =", 812, BLUEH), BIG("$10,500", 600, 820),
                B("Under 20% down = PMI", 880, BLUEH, hl="PMI", hlc="pink"),
                NOTE("ends at 78% of value", 600, 880, GREYH, 26)]),
    dict(line="Step three. Budget for closing costs. They're usually two to five percent of the loan. "
              "On a three hundred thousand dollar loan, that's six to fifteen thousand dollars, on top of your down payment.",
         items=[SEC(3, "Closing Costs", 975, GREENH), B("Usually 2-5% of the loan", 1025, GREENH, hl="2-5%"),
                B("$300K loan = $6K to $15K", 1067, GREENH), B("On top of your down payment", 1109, GREENH),
                CHART(850, 1110, 0.8)]),
    dict(line="Step four. Get pre-approved. A lender checks your income, your debts and your credit, and tells you how much "
              "you can borrow. Compare a few lenders, then go house hunting.",
         items=[SEC(4, "Get Pre-Approved", 1200, ORANGE), B("Lender checks income, debts, credit", 1250, ORANGE),
                B("Shows how much you can borrow", 1292, ORANGE), B("Compare a few lenders", 1334, ORANGE, hl="Compare", hlc="orange"),
                NOTE("then go shopping!", 690, 1334, RED, 28)]),
    dict(line="Step five. Make an offer, get a home inspection before you commit, then close and get your keys. "
              "If this helped, follow for more, and send it to someone saving for a home.",
         items=[SEC(5, "Offer, Inspect, Close", 1420, PURPLE), B("Make an offer", 1470, PURPLE),
                B("Get a home inspection", 1512, PURPLE, hl="inspection", hlc="yellow"), B("Close & get your keys", 1554, PURPLE),
                HEART(820, 1505, 0.8), T("Educational, not financial advice.", 120, 1612, 21, GREY)]),
]

if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        stills_point2(PAGE, TITLE, "/home/claude/short/notebook/stills_n02")
    else:
        os.makedirs("/home/claude/short/notebook", exist_ok=True)
        build_point2(PAGE, TITLE, "/home/claude/short/notebook/n02-buy-a-house.mp4", "/home/claude/short/notebook/work_n02")
