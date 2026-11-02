---
title: "Core Loop — 6.8 Anti-Griefing & Fair Play"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - multiplayer
---

# 6.8 Anti-Griefing & Fair Play

## TL;DR
- Instanced loot, quitter penalties with rising cooldowns, 90 s AFK kick, vote-kick only early in a run.
- Server-authoritative movement/loot/inventory, economy anomaly detection, market price bands vs. RMT.

| Problem | Mitigation |
|---|---|
| Loot stealing | Personal instanced loot; crew pool split |
| Teammate quitting mid-run | Quitter keeps only banked haul + 50% XP; remaining crew gets a scaling adjustment and a reconnect window of 120 s |
| Repeated quitting | Rising matchmaking cooldown (5 → 15 → 30 min) |
| AFK in expedition | 90 s inactivity → warning → auto-return; no rewards |
| Trolling (blocking skiff, wasting consumables) | Vote-kick (3 of 4) during Prep or [[Expedition-Session-Loop\|Shallows]] only; reports with replay snippets |
| Toxic chat | Platform-compliant text filtering; quick-chat default for under-13 accounts; mute/block always available |
| Cheating / exploits | **Server-authoritative** movement checks, loot rolls and inventory; anomaly detection on the economy (see [[Economy-Telemetry-and-Levers]]) |
| Real-money trading / bots | Market price bands, account age gate, trade limits, bind-on-craft gear |

---

## Related
- Parent: [[Multiplayer-Mechanics]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Player Reports and In-Game Moderation]]
- [[False Positives Lag and Fair Enforcement]]
- [[Logging Bans and Appeals]]
