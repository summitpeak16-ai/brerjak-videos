# Brerjak — daily parody Shorts

> **2026-12-14: the channel switched format.** New daily content = Mr Yenom-style money Shorts — see **MONEY.md**. Brerjak (below) is retired.

Brerjak is a meme rabbit day-trader (Wojak-style). Every episode is a **31–40 s vertical Short (1080x1920, 24 fps)**,
a parody of the day/crypto-trader dream: **9-5 grind + trading on the side → the "gold" moment → rich-life payoff
(money, penthouse, girls)**, with adult (innuendo-level, YouTube-safe) humor and a twist at the end.

## Setup (fresh session)
```
sh setup.sh            # copies pipeline to /home/claude/short, assets, converts the trap beat
```

## Style rules (match the studied channel, @Yeti_dyor)
- Multiple locations, **hard cuts on the 140 BPM beat** (BEAT = 60/140 s); shots 2–8 beats; something new every ~1.5 s.
- **Poses held on 2s** (12 drawings/s): source time quantised to 1/12 s, output 24 fps.
- High-angle isometric rooms, **drab/desaturated locations**, saturated characters, cash, charts. Medium even black outlines.
- No lip sync; expression swaps (`sheet.face`: smirk, adjust, alert, panic, win, deadpan).
- Banner at top: `day in the life of a 9-5 trader:` (white box, black Arial Black) + BALANCE HUD that tells the money story.
- One **punch-in close-up** at the key beat; the "gold" beat = phone close-up + glowing-eyes close-up.
- Music: `assets/audio/trap.mp3` (original ElevenLabs trap beat, royalty free). Use a different 31+ s window each episode
  (`-ss` multiples of 30/90/150 s… keep on the beat grid: start = k * 60/140). No sound effects.
- Keep it YouTube-safe: clothed characters, innuendo not explicit content, no real brands/logos.

## Cast & building blocks (pipeline/)
- `chars.py` — girls (blonde "bombshell" BL, brunette "baddie" BR): `walker`, `standing`, `dancer`, `bed_girls`, `bong_girl`;
  Brerjak full body: `jak_body`, `jak_seated`, `jak_back` (from behind at desk, `bang=`), `jak_full`, `sweat`, `chair_svg`.
- `ep_wins.py` — `chad()` character, `room_shell/box/poly` iso helpers, `street`, `rain`, `eyes_closeup`, `boardwalk`, `jak_stand`, `gold_chain`.
- `ep_9to5.py` — **reference episode** (ep01): office, boss, toilet, subway, 3am, calendar montage, gold phone, quit, penthouse
  (`B._render_frame(T)` scenes from the Part-3 neon penthouse), `hud()`, `banner()`, `pop()` text, render plan + 12 fps hold logic.
- `detail.py` — set dressing: posters/cracks/windows/string lights on walls, clutter (pizza, cans, ramen, laundry, roach), office props (NPC coworkers, cooler, printer, plants, clock, fluorescent lights) and FOREGROUND layers (`studio_fg`, `office_fg`). Every location must be this full.
- `build_part3.py` — penthouse scenes/frames (`frame()` applies the hand-drawn filter). Env: `YETI=1 PRO=1 LUMINOUS=1 NOTEXT=1`.

## Make an episode
1. Copy `ep_9to5.py` to `ep_<slug>.py`, write new shots (keep the 9-5 → side hustle → gold → rich-life arc), set `EP_OUT`.
2. `python3 ep_<slug>.py` writes SVG frames; render: `ls s*.svg | xargs -P 2 -I{} sh -c 'rsvg-convert -w 1080 "$1" -o "${1%.svg}.png"' _ {}`
3. Copy frames in plan order to f%04d.png, mix the beat window, encode:
   `ffmpeg -framerate 24 -i f%04d.png -i mix.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out.mp4`
4. Commit to `episodes/epNN-<slug>.mp4` and `pipeline/ep_<slug>.py`.

## Series plan
Follow SERIES.md for the next episode (slow rags-to-riches progression).

## Episodes
- ep01 — 2026-12-02 — POV: you trade on the toilet at your 9-5 (alarm, cubicle, toilet trading, subway, 3am, calendar, $CARROT gold, I QUIT, penthouse, boardwalk)
- ep02 — 2026-12-03 — POV: rent is due and you have $3.17 💀 #shorts (posted https://youtube.com/shorts/BrZ5ivA1Kgg)
- ep03 — 2026-12-04 — POV: your car dies on the way to pay rent 🚗💀 #shorts (posted https://youtube.com/shorts/iTBYpF7hxlo)
- ep04 — 2026-12-05 — POV: your card gets declined on the first date 💳💀 #shorts (posted https://youtube.com/shorts/iOB1wf586tA)
- ep05 — 2026-12-06 — POV: mom asks when you'll get a real job 🦃💀 #shorts (posted https://youtube.com/shorts/NM9_zNpo0Bo)
- ep06 — 2026-12-07 — POV: you get laid off and the severance is a $5 gift card 💀 #shorts (posted https://youtube.com/shorts/3C-WkUfAAXA)
- ep07 — 2026-12-08 — POV: you work 2 jobs and payday leaves you $1.31 💀 #shorts (posted https://youtube.com/shorts/oR5wVQLyJ-I)
- ep08 — 2026-12-09 — POV: you pawn everything for a $997 trading course 💀 #shorts (posted https://youtube.com/shorts/1QNRSk_qQrU)
- ep09 — 2026-12-10 — POV: your first green day lasts until bedtime 📈💀 #shorts (posted https://youtube.com/shorts/GjBFdBPSNTw)
- ep10 — 2026-12-11 — POV: you study charts all night and you're 33 cents short 📉💀 #shorts (posted https://youtube.com/shorts/mCD-hg4kPxQ)
- ep11 — 2026-12-12 — POV: your $180 sneaker flip gets charged back 👟💀 #shorts (posted https://youtube.com/shorts/YZbSFjHq5vE)
- ep12 — 2026-12-13 — POV: 7 days of discipline ruined in 11 minutes 🍕💀 #shorts (posted https://youtube.com/shorts/u7fyjUmA1fQ)
- ep13 — 2026-12-14 — POV: you block the scammer and lose $68 by one cent 📉💀 #shorts (READY, not yet posted)
- ep13 — (never posted; channel switched to MONEY.md format) — The $1,000 Account (SHELVED)
