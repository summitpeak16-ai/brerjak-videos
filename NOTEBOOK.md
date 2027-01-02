# Notebook-tutorial Shorts (style brief, from the user's reference page + the reel they downloaded)

Goal: YouTube Shorts in the same style as a popular Facebook "notebook" finance creator: legit, practical money
lessons with the same kind of headers ("Roth IRA (Explained In Simple Steps)", "4 Bank Accounts You Need",
"How To Buy A House", "Paycheck Rules", "Debit vs Credit", "How To Invest Your First $100"...). It should feel like
a dad helping his son with homework: just a notebook, a hand and a pen.

## What the reference reel actually does (studied frame by frame + transcript, 90 s)
- Camera straight down on a dark wood desk, spiral notebook with light grid paper, warm sunlight.
- The page is ALREADY fully written when the video starts (no writing on camera).
- 0–2.5 s: the pen lies on the page, a black rounded box with white bold text shows the hook in the middle.
- Then the hand picks up the pen and POINTS at each part while the voice explains it, top to bottom.
- Ends with "follow for more / like this" and the pen going back down (loops).
- Page: big hand-lettered title in pink with doodled light bulbs; numbered sections each in its own colour
  (grey, blue, green, orange...) with a red push-pin; coloured dot bullets; side notes with arrows; small doodles
  (house, card, piggy bank, chart, heart); one big orange number; signature in the corner.
- Script shape: "Here are the N ___ you need in 2027." → per item: what it is / what it's for → the rules
  (no fees, limits) → a concrete number example → what to do → CTA.

## Our version (pipeline/notebook)
- nb_lib.py, point mode: `build_point(PAGE, TITLE, out, work)`; PAGE[0] = hook line (no hand), PAGE[1:] = sections.
  Items: SEC (section header), B (dot bullet, optional highlighter), NOTE (side note + arrow), BIG (big number),
  BULB / CHART / HEART / PIN doodles, T (free text).
- The hand is the user's real hand (photo cut-out, assets/hand.png) holding a red pen, green sleeve.
- Voice: Gemini 3.8 Flash TTS (warm dad style) when GEMINI_API_KEY is set, else Kokoro am_michael.
- Rules: every figure checked that day (IRS limits etc.), math checked in code and shown in the docstring;
  generic picks (no brand/ticker endorsements unless the user asks); footer "Educational, not financial advice."

## Topic backlog (take the first unused; log what was made below)
1. How to Buy a House (Beginner Steps)
2. From $30K to $100K With Index Funds (no stock picking)
3. How to Know When to Invest in the Stock Market
4. The Stock Market Will Make Me a Millionaire: What I Check First
5. Roth IRA vs Roth 401(k): Which One Should You Use?
6. 4 Baby Steps to Financial Freedom
7. 4 Bank Accounts You Need in 2027
8. 401(k) Explained in Simple Steps (2027 limit $25,500, IRS IR-2026-136)
9. How to Start Investing With Just $50
10. Things to Do Before Spending Your Paycheck
11. Roth IRA Explained in Simple Steps (sample n01 exists)
12. Debit Card vs Credit Card: When to Use Each
13. High-Yield Savings Accounts Explained
14. The Emergency Fund: How Much and Where to Keep It
15. Paycheck Rules That Changed My Finances (50/30/20)
16. How Credit Scores Actually Work
17. Pay Off Debt: Avalanche vs Snowball
18. Why Credit Card Interest Is So Dangerous (avg APR 24.00% Dec 2026, LendingTree)
19. Should You Overpay Your Mortgage or Invest?
20. How to Read Your Pay Stub
21. What Is an Index Fund? (Explained Simply)
22. ETFs vs Mutual Funds
23. Compound Interest: Why Starting at 20 Beats 30
24. Dollar-Cost Averaging Explained
25. The Stock Market Is Crashing… Should You Sell Everything?
26. Retiring With $1M as a 9-5 Employee
27. The Easiest Ways to Make Your Kids Rich
28. Money Moves for Your First Job
29. Renting vs Buying: The Real Math
30. How Much House Can You Actually Afford?
31. Sinking Funds: Stop Big Bills From Surprising You
32. What Is a Credit Utilization Ratio? (Keep It Low)
33. Traditional IRA vs Roth IRA: Pay Tax Now or Later?
34. What Is an HSA? The Triple Tax Advantage
35. Your 401(k) Match Is Free Money (Don't Leave It)
36. Car Buying: The 20/4/10 Rule Explained
37. What Is APR vs APY? (Explained Simply)
38. How to Build Credit From Zero
39. Term vs Whole Life Insurance: What You Actually Need
40. What Is a Brokerage Account? (Explained Simply)
41. Expense Ratios: The Tiny Fee That Costs You Thousands
42. Required Minimum Distributions (RMDs) Explained
43. What Is a 529 Plan? (Saving for College)
44. Backdoor Roth IRA Explained Simply
45. Emergency Fund or Investing First? The Order
46. Net Worth Explained: The One Number to Track
47. How to Negotiate Your First Salary (Why $5K Matters)
48. Bills You Can Lower With One Phone Call

## Rendering (v2, cinematic) — use build_point2 / stills_point2
- Background = assets/bg_blender.png + assets/lightmap.png, rendered ONCE with Blender (pip `bpy`, Cycles, CPU):
  `cd pipeline/notebook/blender && python3 make_textures.py /tmp/tex && python3 scene.py /tmp/tex /tmp/tex 40`, then copy
  both PNGs to assets/. Nightly runs don't need Blender. Re-render only to change the desk/light.
- Hand = assets/hand_body.png built by assets/make_hand.py from assets/hand_cutout.png (the user's real hand).
- Motion: moving soft shadow (grows/fades when the hand lifts), tilt by position, pen tap on landing, motion blur on fast
  moves, handheld camera drift, 24 fps, frames rendered in parallel. ~3-4 min for frames + voice time.

- Arm (v3): articulated. assets/make_arm_parts.py -> hand_part.png (real hand + pen, pivots at the wrist) + sleeve;
  nb_lib.arm_pose: elbow fixed off-screen bottom-right (slight drift), forearm (sleeve drawn per frame) aims at the
  elbow, wrist bends 0.62x the forearm swing, micro hover motion, tap on landing. Chatterbox lines cached per text.
- A full 3D Blender hand was evaluated and rejected: no realistic rigged hand model available, a scripted one looks
  like a mannequin, and Cycles on this 2-core CPU is ~10-20 s/frame (hours per Short).

## Status / handoff (2026-12-27)
- Sample n01 (Roth IRA) built in point mode: pipeline/notebook/n01_roth_ira.py -> /home/claude/short/notebook/n01-roth-ira.mp4 (~80 s).
  So far voiced with Kokoro only, because the session that built it started before GEMINI_API_KEY was added.
- NEXT: re-render n01 with the Gemini voice (`cd pipeline/notebook && python3 n01_roth_ira.py`; the log line must say
  "voice: gemini ..."), check it, send it to the user. Fix nb_lib.gemini_tts if the API call shape is wrong
  (model gemini-3.8-flash-tts; style goes in speech_metadata.style; output is WAV).
- The user still has to approve switching the nightly scheduled task (trig_01Kpg2ewf3oH8dAFMP3WjiwE) from the old
  "money" Shorts (MONEY.md) to these notebook Shorts with the Gemini voice. Not switched yet.
- Open questions for the user: named product picks (the reference names banks/funds) vs generic; target length (~80 s ok?).
- Gemini key: saved as a Claude Code NETWORK SECRET on the Default environment — `GEMINI_API_KEY` reads empty, the proxy adds
  the real key to requests to generativelanguage.googleapis.com. nb_lib.gemini_tts sends a placeholder key for that reason.
  (gemini-flash-lite-latest answered a test in the user's new session; gemini-flash-latest gave a temporary 503.)
- Voice engine (NB_VOICE env, default chatterbox): Chatterbox (local, free, MIT) -> Gemini -> Kokoro fallback chain.
  `pip install --break-system-packages chatterbox-tts` (~9 min, pulls torch). ~9x slower than real time on CPU
  (n01 voice took ~8 min). Put a 10-20 s clean recording of the user at pipeline/notebook/assets/voice.wav to clone his voice.
- Setup in a fresh session: `sh setup.sh`; `pip install --break-system-packages kokoro-onnx soundfile`; fonts install themselves.

## Log
- n01 — 2026-12-27 — Roth IRA Explained Simply (2027) 📝💵 #finance #money #success (READY, not yet posted)
- n02 — 2026-12-28 — How To Buy A House (Beginner Steps) 📝💵 #finance #money #success (posted https://youtube.com/shorts/a3JYe9DniWk)
- n03 — 2026-12-29 — $30K to $100K With Index Funds (No Stock Picking) 📝💵 #finance #money #success (posted https://youtube.com/shorts/JFWn8NtM0lc)
- n04 — 2026-12-30 — How To Know When To Invest In Stocks (4 Checks) 📝💵 #finance #money #success (posted https://youtube.com/shorts/aHCIZgVpYXw)
- n05 — 2026-12-31 — Can The Stock Market Make You A Millionaire? (The Math) 📝💵 #finance #money #success (posted https://youtube.com/shorts/M4DaYxJCoUw)
- n06 — 2027-01-01 — Roth IRA vs Roth 401(k): Which One To Use (2027) 📝💵 #finance #money #success (posted https://youtube.com/shorts/z7YBKXtxWXc)
- n07 — 2027-01-02 — 4 Baby Steps To Financial Freedom (In Order) 📝💵 #finance #money #success (posted https://youtube.com/shorts/vr7Rd3A96oU)
