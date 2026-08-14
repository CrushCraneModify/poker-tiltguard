# Contributing to Tiltguard

Thanks for helping make Tiltguard, the free poker bankroll tracker and session guard, better. Bug reports, hand-history samples, translations, docs and code are all welcome.

## Before you start
- Search [issues](https://github.com/CrushCraneModify/poker-tiltguard/issues) and [Discussions](https://github.com/CrushCraneModify/poker-tiltguard/discussions) first.
- For anything bigger than a small fix, open an issue so we can agree on the approach before you write code.

## What Tiltguard will not become
These are not up for discussion, so please do not spend time on them:
- No advice on how to play a hand, no odds, no ranges, no solver output.
- No reading of the poker client's window, no overlay on the table, no clicks or key presses sent to the client.
- No statistics on other players, no shared or downloaded databases.
- No account, no cloud sync, no telemetry.
- No claim that Tiltguard is hidden from, approved by or safe on any poker room.

## Reporting a bug
Use the **Bug report** template. The most useful things to include:
- Tiltguard version and OS.
- The mode for the room: Timer only, After the session or Live.
- What the ring, the signals or the bankroll showed, and what you expected.
- For hand-history problems: the room, the game and the client language. Do not attach raw files. If a sample is needed, replace every screen name first.

## Development setup
```bash
git clone https://github.com/CrushCraneModify/poker-tiltguard
cd tiltguard
# app source lives in /app (Tauri 2 + Rust + TypeScript)
npm install
npm run tauri dev
```

## What a good pull request looks like
- One topic per PR, with a short description and a linked issue.
- **Signals**: say what the rule compares, the default threshold and why. A signal compares the player with their own history and nothing else.
- **Hand-history readers**: add fixtures with invented screen names to `tests/fixtures/`, and add the room to the room list with its rule (reading during play allowed or not), a source link and the date you checked it. If you are not sure, the default is "After the session".
- **Copy**: Tiltguard speaks calmly. No red numbers, no exclamation marks, no shaming, no promise of winnings. A session that ended early is a good session.
- **UI** changes follow `design notes`: the rounded system face, one flat peach accent `#ffb38a`, soft cards, flat fills only, no emoji in the UI. Re-render the screenshots with `python design/render.py .`
- No new network requests without discussion. The only automatic request is the update check.
- Update `CHANGELOG.md` under **Unreleased**.

## Translations
UI strings are in `app/src/i18n/<lang>.json`. Copy `en.json`, translate it and open a PR. Keep poker terms that players use in English (stop-loss, buy-in, VPIP, bb) and keep the help links intact.

## Code of conduct
Be kind, assume good intent, keep discussions about the work. If someone writes about a problem with their own gambling, answer with care and point to the help links in the README before anything else. Harassment of any kind is not tolerated.

By contributing you agree that your contribution is licensed under the MIT License.
