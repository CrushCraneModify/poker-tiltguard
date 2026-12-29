# Changelog

All notable changes to Tiltguard are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

## 1.5.14 — 29 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.14 — 29 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.14 — 29 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.14 — 29 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.13 — 28 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.12 — 26 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.11 — 25 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
 - Session notes keep hand ids

## 1.5.10 — 25 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.9 — 24 December 2026

A maintenance release.

### Fixes

- Tilt break respects paused state
- Session notes keep hand ids

## 1.5.8 — 22 December 2026

A maintenance release.

### Fixes

- Tilt break respects the paused state of the session
- Session notes keep the exact hand ids

## 1.5.7 — 18 December 2026

A maintenance release.

### Fixes

- Tilt break respects the paused state of the session
- Session notes keep the exact hand ids

## 1.5.6 — 13 December 2026

A maintenance release.

### Fixes

- Tilt break respects the paused state of the session
- Session notes keep the exact hand ids

## 1.5.5 — 10 December 2026

A maintenance release.

### Fixes

- Tilt break respects the paused state of the session
- Session notes keep the exact hand ids

## 1.5.4 — 09 December 2026

A maintenance release.

### Fixes

- Tilt break fires reliably after long sessions
- Session notes export includes hand ids

## 1.5.3 — 07 December 2026

A maintenance release.

### Fixes

- Tilt break timer pauses when the session is paused
- Session summary keeps the hand count on long nights

## 1.5.2 — 06 December 2026

A maintenance release.

### Fixes

- Tilt detection uses the right time window after a table switch
- Session notes export includes hand ids

## 1.5.1 — 05 December 2026

A maintenance release.

### Fixes

- Tilt break reminder fires at the right time after table changes
- Session history opens instantly with 500+ hands

## [1.5.0] - 2026-12-02

### Added
- Week view: seven session rings side by side with the bankroll delta under each
- Break rules by session length, not only by tilt signals

### Changed
- Tilt signal thresholds are per limit now, so moving up stakes does not fire false alerts

## [1.4.0] - 2026-11-29

### Added
- Week view: seven session rings side by side with the bankroll delta under each
- Break rules by session length, not only by tilt signals

### Changed
- Tilt signal thresholds are per limit now, so moving up stakes does not fire false alerts

**Windows 10/11, macOS, Linux. MIT license.**

## [1.0.0] - 2026-11-27

### Added
- Today screen: a session ring with time played against the planned length and the stop-loss as an inner ring, the result of the session as one line with a dot for every big pot lost, and tiles for time, stop-loss and hands.
- Signals measured against your own history: three big pots (15 bb or more) lost within 20 minutes, pace against your usual time per decision, VPIP this hour against your average at the stake. Rows stay quiet until a signal arrives.
- Break suggestion after three signals within an hour (adjustable from one to five), with "Not now".
- Break screen: a 10-minute countdown ring (5 or 15 minutes optional) while the session clock is paused, with three small things to do.
- Stop-loss steps: a quiet line at 50%, one nudge at 80%, the session ends at 100% and Tiltguard rests until the next day.
- Check-in before a session: three questions about sleep, mood and the time you have.
- Bankroll screen: bankroll over the year, a stake ladder and the buy-in rule (40 by default, 20 to 100).
- Sessions screen: a five-week calendar with one circle per session sized by time played, two circles for a session with a break, session cards and a summary of sessions, breaks and sessions over plan.
- Limits screen: session length, stop-loss, sessions a week and a monthly deposit limit that you log yourself. Lowering a limit works at once, raising one takes 24 hours.
- Three modes per poker room: Timer only, After the session (import), Live (reads new hand-history files while you play, off until you turn it on).
- A dated list of room rules that sets the default mode for each room.
- Settings: desktop notification, results in big blinds or dollars, open at start-up, CSV export, delete everything.
- Windows installer and portable zip, macOS universal DMG, Linux AppImage and .deb.

[Unreleased]: https://github.com/CrushCraneModify/poker-tiltguard/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/CrushCraneModify/poker-tiltguard/releases/tag/v1.0.0
