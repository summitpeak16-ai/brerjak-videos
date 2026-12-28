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
