# Security policy

## Supported versions
Only the latest release of Tiltguard receives security fixes. The app checks for updates once a day (you can turn this off in Settings).

## Reporting a vulnerability
Please **do not** open a public issue. Report privately through
[GitHub Security Advisories](https://github.com/CrushCraneModify/poker-tiltguard/security/advisories/new).
Include the version, OS, steps to reproduce and, if possible, a sample file that triggers the problem (with screen names replaced).
We aim to reply within 72 hours and to ship a fix for confirmed issues within 14 days.

## Scope
Tiltguard holds private notes about your play and your money, and it opens text files written by other programs. These areas matter most:
- Crafted hand-history files that crash the reader or make it write outside Tiltguard's data folder.
- Anything that lets another program or a web page read or change the local data file, the limits or the 24-hour rule for raising a limit.
- The updater: anything that could install an unsigned or tampered build.
- The CSV export: formulas or paths that could run or overwrite something when the file is opened.

## What Tiltguard does not do
It has no account system, sends no telemetry and uploads nothing. It does not read the poker client's window or memory, does not send input to it and keeps no data about other players. The only automatic network request is the update check.

## Not a security boundary
The limits in Tiltguard are reminders for the person who set them. Someone with access to your computer account can change or delete the data. If you need limits that hold against yourself, use the limits and self-exclusion tools of your poker room.
