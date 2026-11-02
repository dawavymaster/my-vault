---
title: Playtest Checklist
created: 2026-11-02
tags:
  - qa
  - playtest
type: reference
status: active
---

# Playtest Checklist

## TL;DR
- Pre-playtest checks: Studio Server + 2/4 clients, clean output, test-place API services.
- Data persistence (session lock, BindToClose, failed load kicks), remote fuzzing, and more; failures go to [[Bug-Tracker]].

Run these checks before each playtest build. Failures are logged in [[Bug-Tracker]]. Design health checks for the loops are in [[Loop-Health-Checklist]].

## 1. Setup
- [ ] Studio: **Test → Server + 2 Clients** (also 4 clients for full crews).
- [ ] Output window is clear of errors and warnings on startup (both sides).
- [ ] API Services enabled (DataStores) in a test place, not production.

## 2. Data & Persistence ([[DataStore-Protocol]])
- [ ] A new player loads with default data.
- [ ] Rejoining keeps Scrap, materials and island tier.
- [ ] Leaving and quickly rejoining on another server doesn't duplicate or wipe data (session lock).
- [ ] Shutting the server down saves every player (BindToClose).
- [ ] A failed load kicks the player instead of overwriting their data.

## 3. Security ([[Security-Standards]])
- [ ] Firing each remote with wrong types, NaN, huge numbers or nil changes nothing and doesn't error.
- [ ] Spamming each remote is rate-limited.
- [ ] Unlocking an island tier without enough Scrap or materials fails, and balances don't change.
- [ ] Client-side changes to attributes or GUIs don't affect server state.

## 4. Memory ([[Memory-Management]])
- [ ] 10 join/leave cycles: Developer Console → Memory doesn't keep rising.
- [ ] Opening and closing each UI 20× leaves no duplicate connections or instances.
- [ ] No Player-keyed table entries remain after a player leaves.

## 5. Core Loop ([[Core-Gameplay-Loops]])
- [ ] Moment-to-moment: traverse, harvest and pocket loot feels responsive ([[Moment-to-Moment-Loop]]).
- [ ] Expedition: launch → salvage → extract finishes in 12–20 min ([[Expedition-Session-Loop]]).
- [ ] Island tier unlock shows the visual change and the unlocks ([[Island-Tiers]]).
- [ ] Crew: invite, accept, the crew panel updates, and leave works ([[Crew-Formation-and-Matchmaking]]).

## 6. Performance & Devices
- [ ] Server heartbeat ≥ 55 Hz with 4 players during an expedition.
- [ ] Client FPS is acceptable on the mobile emulator; the UI fits phone safe areas.
- [ ] Ping-sensitive actions feel fair at a simulated 150 ms.

## 7. Report
| Build | Date | Tester | Pass / Fail | Bugs logged |
|---|---|---|---|---|
| | | | | B-### |

---

## Related
- [[Bug-Tracker]] · [[Loop-Health-Checklist]] · [[Key-Metrics-and-Telemetry]]

## LihFolk References
- [[QA Checklists Before Release]]
- [[Multi-Client and Device Playtesting Protocols]]
- [[Genre QA Passes - Test Checklists per Game Type]]
