# Tiltguard — design spec

**Direction:** soft cards on warm charcoal. Everything is round: a session ring, circles for sessions, pill buttons, 26 px card corners. One rounded typeface, one peach accent, cream for data. The tone is calm and supportive; a loss is never painted red.

Approved reference: `_redesign/v2/tiltguard.html` (+ `.png`), 1240×780. `app.html#screen=today` adapts it to a 1280×800 window with the same layout, type, accent and content. The other five screens reuse the same tokens and components.

Changes made to the reference content, all for consistency of the numbers:
- Signal times are 21:50, 21:53 and 21:55 (the reference had 21:38 for the first). The chart puts the three big pots at 21:30, 21:40 and 21:50, so "3 big pots lost in 20 minutes" cannot arrive before 21:50.
- "This week" reads 4 of 5 planned sessions · 5 h 17 m (the reference had 7 h 10 m). The circles keep their reference sizes; with diameter = 4.06 × √minutes they are sessions of 1 h 02 m, 1 h 28 m + 24 m (one session with a break), 41 m and tonight's 1 h 42 m, which add up to 5 h 17 m. Two circles on one day are one session with a break, so the count stays 4.
- The axis labels under the session chart sit at their true positions (21:14 at the middle, "now 21:56" under the marker).
- A small sliders icon next to the greeting opens Settings.

## Palette

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#141210` | window background, hole in the logo mark |
| `--card` | `#1e1b18` | cards, nav pill, logo tile |
| `--card-2` | `#272320` | tiles inside cards, icon circles, ladder rungs, breathing disc, quiet pills |
| `--card-3` | `#302b27` | active nav item, quiet buttons, slider track, toggle off |
| `--line` | `#2f2a26` | hairlines between rows |
| `--track` | `#2c2724` | empty part of the rings |
| `--dash` | `#3a342f` | dotted and dashed guide lines, empty check circles |
| `--text` | `#f4ede5` | primary text and large numbers |
| `--text-2` | `#b8ada2` | secondary text |
| `--text-3` | `#7c7268` | labels, times, axis text, dashed "planned" circle |
| `--acc` | `#ffb38a` | **the only accent**: time ring, primary button, today's circle, live dots, signal icons, current rung |
| `--acc-ink` | `#2a160b` | text on the accent |
| `--acc-soft` | `#3a2a21` | nudge box, current rung, peach pills |
| `--acc-text` | `#f1d9c9` | text inside the nudge box |
| `--cream` | `#e6dccf` | data: stop-loss ring, chart lines, session circles, slider fill |

Rules: flat fills only, no colour blends, no glow, no blurred shadows, no shadows at all. Surfaces are separated by a step in lightness or a 1 px hairline. There is no red and no green: results are plain text with a sign.

## Type

One family, named first as `"SF Pro Rounded"`, then `ui-rounded`, then the system stack. Body tracking +0.012em, tabular numerals (`"tnum"`).

| Role | Size / weight | Notes |
|---|---|---|
| Break countdown | 84 / 300, −0.005em | |
| Bankroll number (Bankroll screen) | 68 / 300, −0.01em | sub-label 16 / 400 in `--text-2` |
| Session time in the ring, limit values | 52 / 300, −0.005em | "h" and "m" at 24 px in `--text-2` |
| Break headline | 44 / 300, line-height 1.15 | |
| Bankroll number (Today) | 40 / 300 | |
| Session result on a card | 28 / 300 | |
| Stake names, tile values | 22–24 / 500 | |
| Brand | 16 / 600 | |
| Card titles, row titles | 15 / 500 (14 / 500 in lists) | |
| Body | 14 / 400 | 13.5 for buttons and nav |
| Meta, times, captions | 12–12.5 / 400 | `--text-3` |

## Layout and radii

- Window 1280×800, frameless, Windows 11 controls on the right (46×60 hit areas, 10 px glyphs).
- Top bar 60 px: mark, brand, nav pill (Today, Sessions, Bankroll, Limits), greeting, Settings icon, window controls.
- Stage 688 px high with 28 px side padding and 18 px gaps. Footer 46 px: the self-limits in one line and the help line.
- Today: `536px | 1fr`; the right column is the signals card over `1fr | 288px` (bankroll, week).
- Break: one card, `600px | 1fr` (ring, text).
- Sessions: `1fr | 470px` (calendar, three session cards and a summary).
- Bankroll: `1fr | 440px` (chart, ladder).
- Limits: two by two, plus a full-width strip for the 24-hour rule.
- Settings: two equal columns; the right one is two cards.
- Radii: cards 26, rungs and nudge 20, tiles 18, pills and buttons 999, circles everywhere else.

## Screens (`design/app.html#screen=<id>`)

| id | Screen | Purpose |
|---|---|---|
| `today` | Today (main, approved) | The session against the plan: time ring with the stop-loss inside, result line with a dot per big pot lost, three tiles, the three signals, the break offer, bankroll scale and this week's circles |
| `break` | Break | One thing: ten minutes away. A countdown ring with a breathing disc, a headline, three small things to do, "I'm back" and "End the session for tonight" |
| `sessions` | Sessions | Habits, not winnings: a five-week calendar of circles (size = time played, two circles = a break, dashed = planned), the last three sessions as cards, a three-tile summary |
| `bankroll` | Bankroll | The bankroll over the year against the stake lines, and the stake ladder with the current rung, the two move rules and the buy-in rule |
| `limits` | Limits | Four numbers the player chooses: session length, stop-loss, sessions a week, deposit limit. Each shows the value, what is used and what happens when it is reached. One strip explains the 24-hour rule for raising a limit |
| `settings` | Settings | How Tiltguard talks (check-in, signals before a nudge, break length, notification, units, start-up), hand-history folders with a mode per room, and local data |

Demos for the GIFs (`window.__seek(t, dur)`, no CSS animation, last frame equals the first):

| URL | Length | What happens |
|---|---|---|
| `#screen=today&demo=today` | 7 s | Holds the full state, rewinds to 21:44, then the session runs to 21:56: the ring and the chart move, the three rows light up at 21:50, 21:53 and 21:55, the steady box becomes the break offer |
| `#screen=today&demo=break` | 7 s | The cursor presses "Take a 10-minute break", the break card opens as a circle from the button, ten minutes count down as a time-lapse with the breathing disc and the three ticks, "Break's over", the card closes back |
| `#screen=bankroll&demo=bankroll` | 6 s | The bankroll falls from $2,340 to $1,960 over four weeks, the highlight slides from NL50 to NL25 as the line crosses $2,000, texts follow, then everything rewinds |

## Components

- **Rings** — track `--track`, round caps. Today: outer 16 px peach (time), inner 12 px cream (stop-loss). Break: 17 px peach arc that is the time left, over a `--card-2` disc that breathes between 86% and 100%.
- **Card header** — title 15 / 500 left, a quiet note 12.5 in `--text-3` right.
- **Signal row** — 38 px icon circle, title and one line of detail, time on the right, hairline between rows. A row has a quiet version (icon in `--text-3`, title in `--text-2`) until its signal arrives.
- **Nudge box** — `--acc-soft`, radius 20: one sentence, "Not now", the peach button. Its quiet twin is a `--card-2` box with a tick: "All steady…".
- **Tiles** — `--card-2`, radius 18: a 9 px dot and label, then a 22 / 500 value with a small unit.
- **Scale** — 8 px track, cream fill, 20 px peach pin with a 4 px ring in the card colour. Used for the bankroll on Today and for three of the limits.
- **Circles** — one per sitting, diameter = 4.06 × √minutes. Cream = played, peach = today, dashed = planned. Two stacked circles (small one on top) = one session with a break.
- **Ladder** — four rungs of 96 px; the current one is `--acc-soft` with the stake in peach and a "You are here" pill on `--bg`. The highlight is a separate layer so it can slide.
- **Buttons** — primary: peach pill, 13.5 / 600. Quiet: `--card-3` pill. Ghost: text only.
- **Controls** — stepper (two 36 px circles), toggle 44×26 (on = peach with a dark knob), segmented pill.
- **Charts** — 2.2 px cream polyline with round joins, dashed limit line at 45% cream, peach dots for events, an open circle or a peach dot for "now".
- **Icons** — line icons, 1.6 px stroke, round caps, 18 px box. No emoji.

## Motion

- Nothing bounces and nothing flashes. Values ease in and out; rows cross-fade from quiet to lit.
- The break card opens and closes as a growing circle from the button that was pressed.
- The breathing disc: in for 40% of a cycle, out for 60%.
- The ladder highlight is half-way exactly when the bankroll crosses the line, so the texts and the highlight never disagree.
- In the app, a nudge never covers the poker table: it is a card in Tiltguard's own window and an optional system notification.

## Assets and rendering

- From the workspace root: `python _design-system/render.py tiltguard` (or `python design/render.py .` from the repo root). It runs every job in `design/render.json`: 6 screenshots at 2x, 3 GIFs at 960 px and 12 fps (128 colours), `assets/banner.png` at 2x and `assets/social-preview.png`. Add a job name to run one job. `design/render.py` is an unchanged copy of the shared script.
- `python design/marketing/gen_banner.py` writes `assets/banner.svg` (animated with CSS keyframes only, no scripts, system font stack) and `design/marketing/banner.html` (the same SVG with the app's rounded face, the source of `assets/banner.png`). The loop is 9 s and starts 5 s in, so the first thing a reader sees is the full state. The PNG job freezes it at `t = 2000`.
- `design/marketing/social.html` is the 1280×640 card; it shows `assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png`, so render the screenshots first.
- `assets/logo.svg` is the mark from the top-left corner on a `--card` tile (512×512). `python _design-system/make_ico.py tiltguard` turns it into `assets/icon.ico` (16–256 px).
- Every number on the screens comes from one data block at the top of the script in `app.html` (sessions of five weeks, tonight's result line, the bankroll of the year, the ladder), so totals, circles and texts cannot drift apart.

| Asset | Size |
|---|---|
| `assets/screenshots/*.png` (6) | 2560×1600 |
| `assets/gifs/poker-session-timer-tilt-signals.gif` | 960×600, 7 s |
| `assets/gifs/poker-tilt-break-reminder.gif` | 960×600, 7 s |
| `assets/gifs/poker-bankroll-stake-ladder-move-down.gif` | 960×600, 6 s |
| `assets/banner.png` | 2560×800 |
| `assets/social-preview.png` | 1280×640 |

## Fonts and images

- The design names Apple's rounded system face by family name and then falls back to the system stack. No font is linked, embedded or shipped. The Apple font files are used for the renders only: they live outside the repo in the workspace's local fonts folder, and the render script adds them at render time when that folder exists. Without it, the pages render with the system font. On a Mac the same CSS picks up the real system fonts.
- Apple licenses these fonts for mock-ups of software that runs on Apple platforms. Tiltguard also targets Windows and Linux, so decide before publishing whether to keep these renders or re-render with the system font.
- Everything else is drawn in HTML and SVG in this repo: the mark, icons, rings, charts, the cursor. There are no third-party images, no photos, no poker-room logos or brand colours and no client screenshots. Room names appear as plain text. "Sam" is an invented player.

## Verify before publishing

1. **Room rules** in README, `llms.txt` and the Settings screen: GGPoker (all third-party software banned, announced 15 Oct 2026, client-side checks from 1 Dec 2026), CoinPoker (trackers and HUDs banned from 9 Jun 2026), WPT Global (third-party software prohibited), PokerStars (published list only), partypoker (tracker HUDs banned since 2019, hand histories restricted). Re-read each room's own page in the week of launch.
2. **Rooms shown as "Live"** on the Settings screen (888poker, Winamax) and named in the README (iPoker, WPN / ACR): reported by secondary sources to allow trackers, not confirmed on the rooms' own pages.
3. **Whether a plain timer counts as third-party software** on rooms that ban everything beside the client. The README tells users to close Tiltguard there if in doubt; confirm that this advice is still right.
4. **Hand histories**: which rooms write files to disk while you play, which only offer an export afterwards, and which formats version 1.0 really reads. The README promises "text hand histories for Hold'em cash games" and points to the release notes for the list.
5. **Pace signal**: "average 4.1 s per decision" needs a time for every action. Many hand-history formats have one time per hand only. Confirm where the signal can work, and keep the "stays off where the times are missing" wording.
6. **Signal thresholds** (a big pot is 15 bb or more, three in 20 minutes, 40% faster, VPIP 24 to 33, three signals for a nudge) are design defaults. Nothing here is validated as a predictor of tilt; do not claim that it is.
7. **"Your best sessions this month had a break around the 90-minute mark"** is example copy built from the demo data (breaks at 88–92 minutes on 7, 13, 19 and 25 Nov). It must come from the user's own history in the real app, and it is not a health claim.
8. **The 40 buy-in rule** and "one to three buy-ins" for a stop-loss are common conventions, not facts. The ladder values ($400, $1,000, $2,000, $4,000, $8,000) follow from 40 × the buy-in.
9. **Help lines**: begambleaware.org, gamcare.org.uk and 1-800-GAMBLER, and which countries each serves. Add local services for the translated READMEs if needed.
10. **Legal lines**: "18+" (higher in some places) and "restricted or illegal in some countries".
11. **Deposit limit**: Tiltguard only counts deposits the user logs. Keep that sentence wherever the feature is mentioned.
12. **The 24-hour rule** for raising a limit and "rests until tomorrow" after a stop-loss are product promises; the build must really behave that way.
13. **Demo numbers** are illustrative: 486 hands in 102 minutes on four tables, the bankroll curve of the year, the five weeks of sessions.
14. **File names and requirements**: installer names in the README, "about 150 MB", "4 GB of RAM", macOS 12+, and the data-file location if you document it.
15. **Comparison table**: what bankroll tracker apps and room self-limits offer varies and changes; the table is cautious on purpose.
16. **Name**: check that "Tiltguard" is free as a GitHub repo name, a trademark in your markets and a package name.
17. **Font licence** for the published screenshots (see "Fonts and images").
