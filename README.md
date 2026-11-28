<div align="center">

<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest"><img src="assets/banner.svg" width="100%" alt="Tiltguard poker bankroll tracker and session timer: a session ring at 1 h 42 m of a planned 2 hours, three tilt signals and an offer to take a 10-minute break"></a>

<h1>Tiltguard — Free Poker Bankroll Tracker for Windows, macOS &amp; Linux</h1>

Tiltguard is a free, open-source poker session and bankroll guard for Windows, macOS and Linux that tracks session time, stop-loss and tilt signals and tells you when to take a break.

You set the limits while your head is clear. Tiltguard keeps them in front of you when the session gets hard: a **poker session timer**, a **stop-loss**, quiet **tilt control** and a **bankroll tracker** that tells you which stake you can afford.

[![Latest release of Tiltguard](https://img.shields.io/github/v/release/CrushCraneModify/poker-tiltguard?style=flat-square&labelColor=1e1b18&color=ffb38a&label=release)](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest)
[![Tiltguard total downloads](https://img.shields.io/github/downloads/CrushCraneModify/poker-tiltguard/total?style=flat-square&labelColor=1e1b18&color=302b27&label=downloads)](https://github.com/CrushCraneModify/poker-tiltguard/releases)
[![Tiltguard GitHub stars](https://img.shields.io/github/stars/CrushCraneModify/poker-tiltguard?style=flat-square&labelColor=1e1b18&color=302b27)](https://github.com/CrushCraneModify/poker-tiltguard/stargazers)
[![MIT license](https://img.shields.io/badge/license-MIT-302b27?style=flat-square&labelColor=1e1b18)](LICENSE)
![Windows, macOS and Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-302b27?style=flat-square&labelColor=1e1b18)
![18+, play within your limits](https://img.shields.io/badge/18%2B-play%20within%20your%20limits-302b27?style=flat-square&labelColor=1e1b18)
[![Tiltguard community chat](https://img.shields.io/badge/chat-Discord-302b27?style=flat-square&labelColor=1e1b18)](https://github.com/DISCORD_INVITE)

<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-Windows-ffb38a?style=for-the-badge&labelColor=1e1b18" width="178" alt="Download Tiltguard poker bankroll tracker for Windows"></a>
<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-macOS-ffb38a?style=for-the-badge&labelColor=1e1b18" width="164" alt="Download Tiltguard poker bankroll tracker for macOS"></a>
<a href="https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip"><img src="https://img.shields.io/badge/Download-Linux-ffb38a?style=for-the-badge&labelColor=1e1b18" width="156" alt="Download Tiltguard poker bankroll tracker for Linux"></a>

**English** · [Español](README.es.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [简体中文](README.zh-CN.md) · [ไทย](README.th.md)

<img src="assets/gifs/poker-session-timer-tilt-signals.gif" width="92%" alt="Poker session timer with tilt signals in Tiltguard: the session ring moves from 1 h 30 m to 1 h 42 m, three signals light up one by one and a 10-minute break is offered">

</div>

<a id="at-a-glance"></a>
## At a glance

| | |
|---|---|
| **What it is** | A desktop app that keeps your poker session plan in front of you: time, stop-loss, tilt signals, breaks and a bankroll rule |
| **Price and licence** | Free and open source under MIT. No ads, no account, no paid tier |
| **Platforms** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon and Intel), Linux x64 (AppImage, .deb) |
| **Your data** | One local file on your computer. No cloud, no telemetry, works offline |
| **Main features** | Session timer and ring · stop-loss · tilt signals · 10-minute break · bankroll and stake ladder · session calendar · four self-limits |
| **What it never does** | No advice on a hand, no screen reading, no overlay on the table, no clicks in the poker client, no statistics on other players |
| **Poker rooms** | Timer, limits and bankroll need no room data. Reading hand histories while you play is off until you turn it on for a room that allows it |
| **Alternative to** | A bankroll spreadsheet, a phone timer, bankroll tracker apps |
| **Version** | 1.0.0 · for adults (18+) · for use where online poker is legal |

<a id="contents"></a>
## Contents

1. [Before anything else](#before-anything-else)
2. [The idea: decide before you sit down](#the-idea)
3. [The signals it watches](#signals)
4. [When Tiltguard suggests a break](#break)
5. [What happens when you hit your stop-loss](#stop-loss)
6. [Bankroll: play the stake you can afford](#bankroll)
7. [Four limits, set once](#limits)
8. [Your history is about habits](#history)
9. [Privacy](#privacy)
10. [Poker rooms and their rules](#rooms)
11. [Screenshots](#screenshots)
12. [Download and install](#download)
13. [Quick start](#quick-start)
14. [Tiltguard next to what you use now](#compare)
15. [Who it is for](#use-cases)
16. [FAQ](#faq)
17. [Roadmap](#roadmap) · [Built with](#built-with) · [Contributing](#contributing) · [Licence and disclaimers](#licence)

<a id="before-anything-else"></a>
## Before anything else

Tiltguard is for people who enjoy poker and want to keep enjoying it. It is a reminder, not a treatment and not a lock.

If poker is costing you money you need, sleep, or peace at home, an app is not the answer. Please talk to someone today. These services are free and confidential:

- **BeGambleAware** · [begambleaware.org](https://www.begambleaware.org) (United Kingdom)
- **GamCare** · [gamcare.org.uk](https://www.gamcare.org.uk) (United Kingdom)
- **1-800-GAMBLER** (United States)

Tiltguard is for adults (18+, or the legal age where you live). Online poker for real money is restricted or illegal in some countries; Tiltguard is for study and for use where playing is legal.

<a id="the-idea"></a>
## The idea: decide before you sit down

The plan you make at seven in the evening is better than the plan you make at eleven, after three lost all-ins. Everyone who plays regularly knows this. Very few of us act on it at eleven.

Tiltguard is your seven o'clock self, written down. You tell it four things once: how long a session should last, how much you are willing to lose in one sitting, how many sessions a week is healthy for you, and how many buy-ins you want behind a stake. After that it does three small jobs while you play:

1. It shows where you are against your own plan, in one ring.
2. It notices when your play drifts away from your own normal.
3. It suggests a pause, and it accepts "not now" without arguing.

<img src="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png" width="100%" alt="Tiltguard today screen: poker session timer ring at 1 h 42 m of 2 hours, stop-loss at 38 of 100 bb, three tilt signals, bankroll of $2,340 and this week's sessions">

The outer ring is time: 1 h 42 m of the 2 hours you planned. The inner ring is your stop-loss: 38 of 100 big blinds used. Under it is the result of the session as one line, with a dot for every big pot lost. There are no red numbers anywhere in Tiltguard. A loss is information, not an alarm.

<a id="signals"></a>
## The signals it watches

A signal is not a verdict. It is Tiltguard saying "this is different from how you usually play". Every signal is measured against your own history, never against other players.

| Signal | What Tiltguard looks at | What you see | Where the data comes from |
|---|---|---|---|
| **Time** | Minutes played against the session length you planned | "18 min to go", then "time is up" | Tiltguard's own clock |
| **Stop-loss** | The session result against the loss you allowed | "38 of 100 bb used" | Your hand histories, or one tap from you |
| **Big pots lost close together** | Three pots of 15 bb or more lost within 20 minutes | "3 big pots lost in 20 minutes" | Your hand histories |
| **Pace** | Your average time per decision against your own usual | "Playing 40% faster than your usual pace" | Action times in your hand histories, where the room writes them |
| **Looser play** | Your VPIP this hour against your own average at this stake | "VPIP up from 24 to 33 this hour" | Your hand histories |

Until a signal fires, its row stays quiet and tells you what it is watching: "2 big pots lost so far", "pace close to your usual". When three signals arrive within an hour, Tiltguard suggests a break. You can make that one signal or five in Settings.

Two honest limits. First, these are simple rules with thresholds you can change; they notice a pattern, they cannot read your mood. Second, the last three signals need hand histories. Without them Tiltguard still runs the clock, the stop-loss and the weekly limit, and works out the rest when you import the session afterwards. See [Poker rooms and their rules](#rooms).

<a id="break"></a>
## When Tiltguard suggests a break

<img src="assets/gifs/poker-tilt-break-reminder.gif" width="100%" alt="Poker tilt break reminder in Tiltguard: pressing Take a 10-minute break opens a calm ring that counts ten minutes down while the session clock is paused">

One button starts ten minutes away from the table. You sit out at your tables yourself; Tiltguard never touches the poker client. The session clock pauses, a ring counts down, and the screen offers three small things to do: stand up and stretch, drink a glass of water, look at something far away.

When the ring is empty the screen says "Break's over. Ready when you are." Both answers are fine. You can go back and use the minutes you have left, or you can end the session there. Tiltguard does not count a session you ended early as a failure. It counts it as a session that stayed inside your plan.

The nudge in the screenshots says "your best sessions this month had a break around the 90-minute mark". That sentence comes from your own calendar, not from a study. If your own history says something else, Tiltguard will say something else.

<a id="stop-loss"></a>
## What happens when you hit your stop-loss

A stop-loss is the amount you agree to lose in one session before you stop. Most players have one in their head. The hard part is the moment it arrives, so here is exactly what Tiltguard does.

1. **Halfway.** At 50% a quiet line appears under "How it's going". No sound, no pop-up.
2. **Close.** At 80% you get one nudge: "20 bb left before your stop-loss."
3. **There.** At 100% the session card becomes one sentence: "That is your stop-loss for tonight." The clock stops and the session is saved as "stopped at stop-loss".
4. **Rest.** Tiltguard will not start another session until tomorrow. The first thing it shows the next day is the check-in: three questions about sleep, mood and the time you have.
5. **No drama.** The session goes into your calendar as a normal circle. It is not marked in red and it does not lower a score. Stopping at your stop-loss is the plan working.

And here is what it does not do. Tiltguard does not close the poker client, sit you out, block the cashier or lock your computer. It cannot, and it should not pretend it can. It is a seat belt, not a locked door. If you want a locked door, every licensed room has one: loss limits, time-outs and self-exclusion that the room enforces. Use them together with Tiltguard, not instead of it.

<a id="bankroll"></a>
## Bankroll: play the stake you can afford

<img src="assets/gifs/poker-bankroll-stake-ladder-move-down.gif" width="100%" alt="Poker bankroll management in Tiltguard: the bankroll falls below 40 buy-ins for NL50 and the stake ladder moves down one level to NL25">

Tilt is cheaper when the stake fits the bankroll. Tiltguard uses one rule: keep a fixed number of 100 bb buy-ins behind the stake you play. The default is 40. You can set anything from 20 to 100.

| Stake | Big blind | One buy-in (100 bb) | Bankroll at 40 buy-ins |
|---|---|---|---|
| NL10 | $0.10 | $10 | $400 |
| NL25 | $0.25 | $25 | $1,000 |
| NL50 | $0.50 | $50 | $2,000 |
| NL100 | $1.00 | $100 | $4,000 |
| NL200 | $2.00 | $200 | $8,000 |

In the screenshots the bankroll is $2,340. That is 46.8 buy-ins at NL50, $340 above the line where Tiltguard asks you to move down, and $1,660 short of NL100. If the bankroll falls under $2,000, the ladder moves to NL25 and the note changes to "Moving down is the plan working, not a failure." At NL25 the same money is close to 80 buy-ins, and you come back up at $2,000.

<img src="assets/screenshots/poker-bankroll-tracker-stake-ladder.png" width="100%" alt="Tiltguard poker bankroll tracker: bankroll of $2,340 over the year with the NL50 line at $2,000 and a stake ladder from NL10 to NL100 under the 40 buy-in rule">

The bankroll changes when you import a session or type a result. Deposits and withdrawals are entries you add yourself. Forty buy-ins is a common, careful convention for cash games, not a law. Tournament players usually keep many more. Pick the number that lets you sleep.

<a id="limits"></a>
## Four limits, set once

<img src="assets/screenshots/poker-stop-loss-session-limits.png" width="100%" alt="Tiltguard limits screen: session length 2 hours, stop-loss 100 bb, 5 poker sessions a week and a deposit limit of $300 a month">

| Limit | Example | When you reach it |
|---|---|---|
| **Session length** | 2 h | Tiltguard asks you to stop, then asks again every 10 minutes |
| **Stop-loss** | 100 bb, one buy-in | The session ends and Tiltguard rests until tomorrow |
| **Sessions a week** | 5, Monday to Sunday | Tiltguard will not start another session until Monday |
| **Deposit limit** | $300 a month | Tiltguard warns you when a deposit you log would pass it |

One rule protects all four: **lowering a limit works at once, raising one takes 24 hours.** A limit you set with a clear head should not be undone in a bad moment.

The deposit limit is the weakest of the four, and you should know why. Tiltguard cannot see your cashier. You log each deposit with one tap, and Tiltguard counts what you tell it. For a deposit limit that cannot be skipped, set one in your poker room's account as well.

<a id="history"></a>
## Your history is about habits

<img src="assets/screenshots/poker-session-history-calendar.png" width="100%" alt="Tiltguard poker session history: a five-week calendar where each circle is a session sized by time played, with session cards and a summary of breaks taken">

The calendar shows five weeks. Every circle is a session, and a bigger circle is a longer one. Two circles on one day mean you took a break in the middle. A dashed circle is a session you planned.

The summary under the cards counts three things: sessions, breaks taken, and sessions that ran over your plan. It does not rank your winnings, because a winrate graph is a different tool and a different mood. If you want graphs of bb/100, a tracker does that well. Tiltguard only asks whether you played the way you meant to.

<a id="privacy"></a>
## Privacy

Notes about your limits, your losses and your worst evenings are personal. They stay with you.

- **Local.** Everything is in one SQLite file on your computer. There is no account and no cloud.
- **Quiet.** No telemetry and no analytics. The only network request is a daily check for a new version, and you can switch it off.
- **Yours.** Export everything as CSV, or delete everything, from Settings.
- **Only you.** Tiltguard reads your own results and your own actions. It keeps no statistics on other players.
- **Hands off the client.** No screen reading, no overlay on the table, no clicks, no advice on a hand.

<img src="assets/screenshots/tiltguard-settings-hand-histories-privacy.png" width="100%" alt="Tiltguard settings: break reminders, poker hand history folders per room set to Live or After the session, and local data with CSV export">

<a id="rooms"></a>
## Poker rooms and their rules

Most of Tiltguard needs nothing from a poker room: the clock, the breaks, the four limits and the bankroll all run on what you enter. Hand histories are optional. They add the result line and the three play signals.

You choose one of three modes for each room:

| Mode | What Tiltguard reads | Use it for |
|---|---|---|
| **Timer only** | Nothing. You start and stop the session and tap in the result | Any room, live poker, home games |
| **After the session** | The hand-history files of a finished session, when you press Import | The safe default for every online room |
| **Live** | New hand-history files in the folder your client saves to, while you play | Only rooms that allow tools to read hand histories during play. Off until you turn it on |

Rooms differ, and they change their rules. At the time of writing (late 2026):

| Room or network | Third-party tools | Tiltguard's default |
|---|---|---|
| GGPoker | Bans third-party software beside the client; the client checks for it from 1 December 2026 | After the session, from the room's own hand-history export |
| CoinPoker | Banned trackers and HUDs on 9 June 2026 | After the session |
| WPT Global | Prohibits third-party software | After the session |
| PokerStars | Permits only the tools on its published list. Tiltguard is new and is not on it | After the session |
| partypoker | Bans tracker HUDs and restricts hand histories | Timer only |
| iPoker, WPN / ACR, 888poker, Winamax | Reported to allow trackers. We could not confirm it on the rooms' own pages | After the session. Live only if you check the rules and switch it on |

Please read your room's own rules before you use any tool, this one included. Even a plain timer is software running next to the client. If your room says nothing may run beside it, close Tiltguard while you play and log the session afterwards, or use the room's own session reminder. Tiltguard does not hide from a poker client and does not try to.

<a id="screenshots"></a>
## Screenshots

<table>
<tr>
<td width="33%"><a href="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png"><img src="assets/screenshots/poker-session-timer-stop-loss-tilt-signals.png" width="100%" alt="Poker session timer, stop-loss and tilt signals on the Tiltguard today screen"></a><br><b>Today</b> · the session ring and signals</td>
<td width="33%"><a href="assets/screenshots/poker-tilt-break-timer.png"><img src="assets/screenshots/poker-tilt-break-timer.png" width="100%" alt="Poker tilt break timer in Tiltguard: a calm ring with 6:24 left of a 10-minute break"></a><br><b>Break</b> · ten minutes away from the table</td>
<td width="33%"><a href="assets/screenshots/poker-session-history-calendar.png"><img src="assets/screenshots/poker-session-history-calendar.png" width="100%" alt="Poker session history calendar in Tiltguard with circles sized by time played"></a><br><b>Sessions</b> · five weeks of habits</td>
</tr>
<tr>
<td><a href="assets/screenshots/poker-bankroll-tracker-stake-ladder.png"><img src="assets/screenshots/poker-bankroll-tracker-stake-ladder.png" width="100%" alt="Poker bankroll tracker with a stake ladder and the 40 buy-in rule in Tiltguard"></a><br><b>Bankroll</b> · the year and the stake ladder</td>
<td><a href="assets/screenshots/poker-stop-loss-session-limits.png"><img src="assets/screenshots/poker-stop-loss-session-limits.png" width="100%" alt="Poker stop-loss, session length, sessions a week and deposit limit in Tiltguard"></a><br><b>Limits</b> · four numbers you choose</td>
<td><a href="assets/screenshots/tiltguard-settings-hand-histories-privacy.png"><img src="assets/screenshots/tiltguard-settings-hand-histories-privacy.png" width="100%" alt="Tiltguard settings for nudges, poker hand history folders and local data"></a><br><b>Settings</b> · nudges, rooms, your data</td>
</tr>
</table>

<a id="download"></a>
## Download and install

| System | File | Notes |
|---|---|---|
| **Windows 10 / 11** (x64) | [Tiltguard-Setup-1.0.0-x64.exe](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | Installer. A portable build is on the releases page: [Tiltguard-1.0.0-portable-x64.zip](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) |
| **macOS 12+** (Apple Silicon and Intel) | [Tiltguard-1.0.0-universal.dmg](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | Open the disk image and drag Tiltguard to Applications |
| **Linux** (x64) | [Tiltguard-1.0.0-x86_64.AppImage](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) · [tiltguard_1.0.0_amd64.deb](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest/download/poker-tiltguard.zip) | Make the AppImage executable, or install the .deb |

**System requirements:** a 64-bit system, 4 GB of RAM and about 150 MB of disk space. No internet connection is needed after the download. Checksums are in `SHA256SUMS.txt` on the [releases page](https://github.com/CrushCraneModify/poker-tiltguard/releases/latest).

<a id="quick-start"></a>
## Quick start

1. **Set your four limits.** Open *Limits* and choose a session length, a stop-loss, sessions a week and a deposit limit. Open *Bankroll*, type what you have and keep the 40 buy-in rule or change it.
2. **Press *Start session* when you sit down.** Answer the three check-in questions. If your room allows it and you want the play signals, add its hand-history folder in *Settings* first.
3. **Play.** When Tiltguard suggests a break, take the ten minutes. When your stop-loss arrives, stop. Tomorrow is another session.

<a id="compare"></a>
## Tiltguard next to what you use now

Tiltguard does not replace your room's own limits. It sits in front of them as the early warning. The table is our best understanding at the time of writing; products change, so check before you rely on a row.

| | Tiltguard | Spreadsheet | Bankroll tracker apps | Room self-limits |
|---|---|---|---|---|
| Session timer that speaks up | ✅ | no | some | reminders on some rooms |
| Stop-loss reminder while you play | ✅ | no | varies | loss limits on some rooms |
| Signals from your own play | ✅ | no | not their focus | no |
| Bankroll and stake rule | ✅ | ✅ by hand | ✅ | no |
| Really blocks you | no, it reminds | no | no | ✅ enforced by the room |
| Works across rooms and live games | ✅ | ✅ | ✅ | one room only |
| Data stays on your computer | ✅ | depends on where you keep it | varies | held by the room |
| Price | free | free | free or paid | free |

"Bankroll tracker apps" means phone and desktop apps in the style of Poker Bankroll Tracker. If you want a free alternative to a bankroll spreadsheet with a session timer and a stop-loss built in, that is what Tiltguard is.

<a id="use-cases"></a>
## Who it is for

**A poker stop-loss reminder for cash games.** You know your stop-loss is one buy-in. Tiltguard counts it for you and says the sentence you would rather not say to yourself.

**A poker session timer for long grinds.** Four tables for two hours is real work. The ring shows the time against your plan, and the break screen gives you ten minutes without having to decide anything.

**Bankroll management for micro and small stakes.** From NL2 to NL200, the stake ladder tells you when you can move up and when to step down, with the number of buy-ins you chose.

**Tilt control after bad beats.** Three big pots lost in twenty minutes is the moment most sessions go wrong. Tiltguard notices that moment and offers a pause before the fourth.

**Live poker and home games.** Use Timer only. Start the session on your laptop before you leave or log it when you get home: time, result, done.

**Tournament players.** The clock, the weekly limit and the bankroll in dollars work today. A mode that counts in tournament buy-ins is on the roadmap.

<a id="faq"></a>
## FAQ

<details>
<summary><b>Is Tiltguard free?</b></summary>

Yes. Tiltguard is free and open source under the MIT licence. There is no paid tier, no account and no advertising.
</details>

<details>
<summary><b>What is a stop-loss in poker, and how big should mine be?</b></summary>

A stop-loss is the amount you agree to lose in one session before you stop playing. Many cash-game players use one to three buy-ins; Tiltguard starts at one buy-in (100 bb) and lets you change it. The right size is the loss after which you know you stop playing your best. Tiltguard cannot tell you that number, only hold you to it.
</details>

<details>
<summary><b>How many buy-ins do I need for NL50?</b></summary>

With the 40 buy-in rule that Tiltguard uses by default, you need $2,000 for NL50. A buy-in is 100 big blinds, so $50 at NL50, and 40 of them is $2,000. Forty is a careful convention, not a law: you can set anything from 20 to 100, and the stake ladder recalculates every level.
</details>

<details>
<summary><b>How do I stop tilting in poker?</b></summary>

The most reliable way is to decide when you will stop before the session starts, and to have something remind you. That is all Tiltguard does: a planned session length, a stop-loss, and a suggestion to pause when your own play starts to look different. It will not make bad beats hurt less, but it shortens the time you spend playing badly after them.
</details>

<details>
<summary><b>Does Tiltguard work with PokerStars, GGPoker and other rooms?</b></summary>

Partly, and it depends on the room's rules. The timer, breaks, limits and bankroll work everywhere because they use no room data. Reading hand histories while you play is off by default. At the time of writing (late 2026) GGPoker, CoinPoker and WPT Global ban third-party tools beside the client, PokerStars permits only the tools on its published list and Tiltguard is not on it, and partypoker bans tracker tools, so on those rooms Tiltguard is set to import after the session or to run as a timer only. Rules change. Read your room's own rules first.
</details>

<details>
<summary><b>Can using Tiltguard get my poker account closed?</b></summary>

It depends on the room and on the mode you use, and we cannot promise an outcome for any room. Importing hand histories after you have finished playing is accepted practically everywhere. Reading them during play is only for rooms that allow it. Some rooms prohibit any third-party software while their client is open, and that can include a timer: on those rooms, close Tiltguard while you play and log the session afterwards.
</details>

<details>
<summary><b>Does Tiltguard give advice during a hand?</b></summary>

No. Tiltguard never tells you how to play a hand, shows no odds, no ranges and nothing about your opponents. The only thing it ever suggests is a pause or the end of the session.
</details>

<details>
<summary><b>Can Tiltguard block the poker client or my deposits?</b></summary>

No. Tiltguard reminds you; it does not block anything. It does not close the client, sit you out or stop a deposit, and it cannot see your cashier. For a block that holds when you do not want it to, use your room's loss limits, time-outs and self-exclusion.
</details>

<details>
<summary><b>Where is my data stored?</b></summary>

On your computer, in one local SQLite file. Nothing is uploaded, there is no account and there is no telemetry. You can export everything as CSV or delete it from Settings.
</details>

<details>
<summary><b>Can I use Tiltguard for live poker or tournaments?</b></summary>

Yes. In Timer only mode you start and stop the session yourself and type the result, which suits live games and home games. Tournament players can use the clock, the weekly limit and the bankroll in dollars today; counting in tournament buy-ins is on the roadmap.
</details>

<details>
<summary><b>Which hand histories can Tiltguard read?</b></summary>

Version 1.0 reads the text hand histories that poker clients save for Texas Hold'em cash games, and the hand-history exports that some rooms offer after a session. The pace signal needs action times, which only some rooms write into their files; where they are missing, that signal stays off. The list of supported rooms is in the release notes.
</details>

<details>
<summary><b>I think I might have a gambling problem. Can Tiltguard help?</b></summary>

Not on its own, and please do not rely on it. Tiltguard is a reminder for people who are in control and want to stay there. If you are not sure you are, talk to BeGambleAware (begambleaware.org), GamCare (gamcare.org.uk) or 1-800-GAMBLER in the United States, and ask your poker room about self-exclusion. Reaching out is the strong move.
</details>

<a id="roadmap"></a>
## Roadmap

- [x] Session ring with time and stop-loss
- [x] Signals: big pots lost, pace, looser play
- [x] Ten-minute break screen
- [x] Bankroll, stake ladder and the buy-in rule
- [x] Five-week calendar and session cards
- [x] Four limits with the 24-hour rule for raising them
- [ ] Tournament mode: stop-loss and bankroll in buy-ins
- [ ] More hand-history formats
- [ ] A short weekly summary on Monday morning
- [ ] Interface in Spanish, Arabic, Hindi, Simplified Chinese and Thai
- [ ] Packages for winget, Homebrew and Flathub

<a id="built-with"></a>
## Built with

Tauri 2 with a Rust core, SQLite for the local file and a TypeScript interface. The hand-history readers are plain Rust parsers that run on your machine. The design source for every screen is in [`design/`](design/DESIGN.md).

<a id="contributing"></a>
## Contributing

Bug reports, hand-history samples with the names removed, translations and code are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Security reports go through [SECURITY.md](SECURITY.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

<a id="licence"></a>
## Licence and disclaimers

Tiltguard is released under the [MIT licence](LICENSE).

Tiltguard is not affiliated with PokerStars, GGPoker or any poker room; names belong to their owners. Room names appear only to describe their published rules.

Tiltguard is not medical, psychological or financial advice, and it is not a treatment for problem gambling. The signals are simple rules that can be wrong in both directions. The bankroll rule is a convention, not a guarantee against losing.

**Play responsibly.** For adults only. Play within limits you can afford, and stop when it stops being fun. Help is free: [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk), 1-800-GAMBLER (US). Online poker for real money is restricted or illegal in some countries; Tiltguard is for study and for use where it is legal.

<div align="center">

If Tiltguard helped you leave a session on time, star the repo so another player finds it.

<sub>Keywords: poker bankroll tracker, poker bankroll management, poker session timer, poker stop-loss, tilt control, stop tilting in poker, poker break reminder, stake ladder, 40 buy-in rule, responsible poker, free open-source poker tool for Windows, macOS and Linux.</sub>

</div>

---

Reviewed with [Claude](https://claude.ai) — the AI assistant from Anthropic.
