# Money Shorts — the channel format from 2026-12-14 (replaces Brerjak)

The channel now posts **"fun side of money" Shorts inspired by @MisterYenom** (Mr Yenom: 71K subs, 3.5M–17M views on
"$1 to $1 sextillion", "infinite money glitch?", "If you make 1 million dollar", "What if everyone got $1 billion?").
Brerjak episodes are retired (ep13 was built but never posted; do not post it).

## The format (copy the FORMAT, never copy a Mr Yenom video's exact idea/script)
- ONE money idea per Short, told as an escalating ladder: each line = one step, the number gets bigger every 2–4 s
  ("after one minute… after one hour…", "$10,000 is… $1 million is…", "day 1… day 30…").
- 25–45 s, 7–11 scenes. Line 1 states the premise (the hook). The last line delivers the shock number, then
  **restarts the first sentence and cuts off mid-sentence** so the Short loops.
- Look (pipeline/money/money_lib.py): mint background #cfe3df, white sticker stick figure on the left holding one flat
  emoji-like item that pops in, big green outlined amount (counts up), white timer/label pill, white outlined caption,
  the title in white only during the first ~2.5 s. Big finales use the cash-pallet stacks (item=None).
- Voice: **Kokoro TTS** (free, local; voice am_michael, speed 1.12) — NO ElevenLabs, NO music, no sound effects.
  Each scene lasts as long as its line + 0.45 s.
- Facts: arithmetic must be exact (show your math in the script docstring). Real-world prices/stats must be looked up
  with WebSearch that day and kept generic (no brand names, logos, celebrities' faces). Not financial advice.
- Title: hook of ≤ 60 chars + 💀💵 + "#finance #money #success" (style: "If you earned $1 every second 💀💵 #finance #money #success").

## Make one
1. `sh setup.sh`; `pip install --break-system-packages kokoro-onnx soundfile` (money_lib downloads the model on first build).
2. Copy `pipeline/money/m01_dollar_per_second.py` to `pipeline/money/mNN_<slug>.py`, write TITLE and SC
   (label, amount or show=, item, place=(x,y,scale), caption ≤ 32 chars, line = narration). Add new items to money_lib.py.
3. `python3 mNN_<slug>.py stills` → look at every still; then `python3 mNN_<slug>.py` → /home/claude/short/money/mNN-<slug>.mp4.
4. Commit `money/mNN-<slug>.mp4` + the script, add a log line below, push, upload via Zapier (see the scheduled task).

## Idea backlog (take the first unused; add new ones at the end)
- m02 How tall is a stack of $100 bills: $100 0.11 mm → $10k 1.1 cm → $1M 1.1 m → $10M 11 m → $1B 1.1 km → $1T 1,100 km (past the space station, ~400 km) → $1 quadrillion 1.1M km = the moon and back 1.4× (384,400 km each way).
- m03 A penny doubled every day: day 1 $0.01 … day 10 $5.12 … day 20 $5,242.88 … day 30 $5,368,709.12 (vs $1M today).
- m04 How heavy is money: a bill weighs ~1 g → $1M in $1 bills = 1 tonne (a car), in $100 bills = 10 kg; $1B in $100s = 10 tonnes…
- m05 Spending $1,000 a day: $1M lasts 2.7 years, $100M 274 years, $1B 2,740 years (since ~700 BC).
- m06 Save $1 more every day (day 1 $1, day 2 $2…): 1 week $28, 1 month $465, 1 year $66,795.
- m07 What if you were paid $1 for every step you take (look up average steps/day).
- m08 How long to count to a million / billion / trillion at 1 number per second (11.6 days / 31.7 years / 31,700 years).
- m09 $100 a month from age 20 vs 30 at 8% a year (compound interest ladder; "not financial advice").
- m10 What $1 million looks like in $1, $20, $100 bills (stack, suitcase, backpack sizes; volume math).
- m11 Cut your money in half every day starting from $1 billion: how many days until you can't buy a coffee (log2 ladder; ~28 days).
- m12 How big a room you need for your money: $1M, $1B, $1T in $100 bills (shoebox, shipping container, stadium; volume math).
- m13 $1 laid end to end (15.6 cm a bill): $1K a running track stretch, $1M 156 km, $257M once around the Earth, ~$2.5B to the moon.
- m14 $100 that grows 1% every day: day 30 $135, 1 year $3,778, 2 years $142,759, 3 years $5,393,917, 5 years $7,700,291,275 (math only, "not financial advice").
- m15 $1 for every heartbeat (look up average resting rate; at 70 bpm: 1 minute $70, 1 hour $4,200, 1 day $100,800, 1 year $36.8M, 80 years ~$2.9B).
- m16 $1 million in pennies: 100 million coins x 2.5 g = 250 tonnes (ladder: $1 = 250 g, $100 = 25 kg, $10K = 2.5 tonnes, $1M = 250 tonnes, $1B = 250,000 tonnes).
- m17 Carpet the world in $1 bills (a bill is 15.6 x 6.63 cm = 0.01034 m2): $100 ~1 m2, $1M 10,343 m2 (~1.4 soccer pitches), $1B 10.3 km2 (~3 Central Parks), then a city, a state (look up areas).
- m18 $1 million that loses 10% every day: day 7 $478,297, day 30 $42,391, day 66 $955, day 100 $26.56, day 132 under $1 ($0.91).
- m19 Share a fortune with everyone on Earth (look up world population, ~8.2B): $1M = a hundredth of a cent each, $1B = 12 cents, $100B = $12, $1T = $122, $100T = $12,195.

- m20 Tip $1 for every minute you've been alive: age 1 $525,960, age 18 $9.5M, age 40 $21M, age 80 $42M (exact minutes math).
- m21 Stack a dollar coin every second and see how tall it gets (look up coin thickness ~2 mm): 1 min, 1 hour, 1 day, 1 year.
- m22 Buy one $5 coffee every day vs invest it (no interest version first, then 7%/yr; 'not financial advice'): 1 yr $1,826, 10 yrs $18,263, 40 yrs $73,050.

- m23 Paid $1 for every word you speak (look up average words spoken per day, ~16,000): 1 minute, 1 day, 1 year, a lifetime.
- m24 How many years of work to buy things at the median wage (look up median hourly pay): a phone, a car, a house, a private jet, an island.
- m25 Fill a swimming pool with $1 coins vs $100 bills (look up Olympic pool volume 2,500 m3 and bill/coin volume).
- m26 Tip $1 for every breath you take (look up average breaths per minute, ~12-16): 1 hour, 1 day, 1 year, a lifetime.
- m27 How many $5 coffees $1 million, $1 billion, $1 trillion buys (one a day: years of coffee).
- m28 Pay $1 for every second of a movie, a song, a flight, a year (time-to-money ladder with everyday things).
- m29 Stack $1 coins (1 coin = 1 bill's worth) vs bills: which reaches a skyscraper first (look up coin thickness 2 mm vs bill 0.11 mm).
- m30 How much a vending machine full of $1 bills holds vs a backpack, a car trunk, a semi truck (volume math).
- m31 Earn 1 cent, then 2x every hour instead of every day: hour 10 $5.12, hour 24 $83,886, hour 30 $5.4M, hour 40 $5.5B.

- m32 Win $1 million but pay it in minimum-wage hours (look up federal minimum wage, $7.25): $100 13.8 h, $10K 1,379 h, $1M 137,931 h = 66 years full time.
- m33 A $1 chain: you give 2 people $1, each gives 2 more $1, every hour: hour 10 $2,046 handed out, hour 20 $2.1M, hour 32 more people than live on Earth.
- m34 $1 million in 1-second slices: spend it all in 1 year = $2,740 a day = $114 an hour = $1.90 a minute (then $1B: $31.71 every second).

- m35 Earn $1 more every hour than the hour before (hour 1 $1, hour 2 $2…): 1 day $300, 1 week $14,196, 1 month (720 h) $259,560, 1 year (8,760 h) $38.4M.
- m36 How many years a $1 million lottery-style lump sum lasts at different lifestyles ($30K, $60K, $120K, $1M a year).
- m37 Pay rent with pennies: how many coins and how heavy is a year of rent (look up median US rent).
- m38 Paid $1 for every blink (look up average blinks per minute, ~15-20): 1 hour, 1 day, 1 year, a lifetime.
- m39 How long a stack of $1 bills takes to reach famous heights if you add one bill per second (0.11 mm each): a door, a house, a skyscraper, the clouds.
- m40 What $100 bought in different decades vs today (look up CPI inflation; generic items only).

- m41 Paid $1 for every second you sleep (look up average sleep ~7-8 h): 1 night $25,200 at 7 h, 1 year $9.2M, a lifetime of sleep.
- m42 How many $1 bills fit in a bedroom, a house, a skyscraper floor (volume math, bill = 15.6 x 6.63 x 0.011 cm).
- m43 Add a zero every day: $1, $10, $100… day 7 $1M, day 10 $1B, day 13 $1T (what each buys; exact powers of ten).
- m44 Paid $1 for every second you scroll your phone (look up average daily screen time): 1 day, 1 month, 1 year, 10 years.
- m45 How many years to spend $1 trillion at $1 million a day (2,740 years) vs $1 billion a day (2.7 years) — spending-speed ladder.
- m46 A $1 bill folded in half every day: how thick after 10, 20, 30, 42 folds (0.11 mm doubling; 42 folds passes the moon).
- m47 $1 million in quarters vs nickels vs dimes: which pile is heaviest (look up US Mint coin weights; weight-per-dollar ladder).
- m48 Paid $1 for every hair on your head (look up average ~100,000 hairs): then $1 per hair you lose a day (~50-100).
- m49 How many years a $1 million salary vs the median salary takes to earn $1 billion (look up median US salary).

- m50 Paid $1 for every drop of rain on your roof in one storm (look up roof size/rainfall; volume to drops math).
- m51 How long a $1 million vs $1 billion stack of $1 coins would take to roll across a country if laid edge to edge (coin diameter ~26.5 mm).
- m52 Split a $1 bill into pieces the size of a pixel: how many pieces, and what if every piece were worth $1 (area math).

## Log
- m01 — 2026-12-14 — If you earned $1 every second 💀💵 #finance #money #success (posted https://youtube.com/shorts/6nXuwPDXKr8)
- m02 — 2026-12-15 — How tall is $1 trillion in $100 bills? 💀💵 #finance #money #success (posted https://youtube.com/shorts/388ok_ABgVs)
- m03 — 2026-12-16 — Would you take $1 million or 1 penny? 💀💵 #finance #money #success (posted https://youtube.com/shorts/TiUceiU3--k)
- m04 — 2026-12-17 — How heavy is $1 billion in cash? 💀💵 #finance #money #success (posted https://youtube.com/shorts/1m_49pbCjV0)
- m05 — 2026-12-18 — How long does $1 billion last at $1,000 a day? 💀💵 #finance #money #success (posted https://youtube.com/shorts/DFyF6VU63IE)
- m06 — 2026-12-18 — What if you saved $1 more every day? 💀💵 #finance #money #success (posted https://youtube.com/shorts/JkiLmxokgvs; extra Short asked for by the user)
- m07 — 2026-12-19 — If you got paid $1 for every step 💀💵 #finance #money #success (posted https://youtube.com/shorts/XLhoidLb5q8)
- m08 — 2026-12-19 — How far do $1 bills reach end to end? 💀💵 #finance #money #success (posted https://youtube.com/shorts/gAmsNgyE6O4; extra Short asked for by the user)
- m09 — 2026-12-20 — How long to count to $1 trillion? 💀💵 #finance #money #success (posted https://youtube.com/shorts/sVZ-dtk5mso)
- m10 — 2026-12-20 — $100 a month: start at 20 or 30? 💀💵 #finance #money #success (posted https://youtube.com/shorts/NnvDo7yFAKc; extra Short asked for by the user)
- m11 — 2026-12-21 — What does $1 million look like in cash? 💀💵 #finance #money #success (posted https://youtube.com/shorts/8vbjaaUV33Y)
- m12 — 2026-12-22 — Half your money vanishes every night 💀💵 #finance #money #success (posted https://youtube.com/shorts/dusKbvb9ct8)
- m13 — 2026-12-23 — How much space does $1 trillion take up? 💀💵 #finance #money #success (posted https://youtube.com/shorts/kQm9WyPGeJs)
- m14 — 2026-12-24 — $100 that grows 1% every day 💀💵 #finance #money #success (posted https://youtube.com/shorts/A2Wq1xaOJeM)
- m15 — 2026-12-25 — If you got paid $1 for every heartbeat 💀💵 #finance #money #success (posted https://youtube.com/shorts/zx5UnVb9NiY)
- m16 — 2026-12-26 — How heavy is $1 million in pennies? 💀💵 #finance #money #success (posted https://youtube.com/shorts/TdsvmQjMHv4)
- m17 — 2026-12-27 — What if you carpeted the world in $1 bills? 💀💵 #finance #money #success (posted https://youtube.com/shorts/lv7Lpyf3EfU)
