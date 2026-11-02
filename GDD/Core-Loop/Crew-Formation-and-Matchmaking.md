---
title: "Core Loop — 6.2 Crew Formation & Matchmaking"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/client/Controllers/CrewController.luau
tags:
  - gdd
  - game-design
  - multiplayer
---

# 6.2 Crew Formation & Matchmaking

## TL;DR
- Party, go solo (scaled difficulty) or quick-crew matchmaking.
- Match on zone, depth, Gear Score (±30), region (< 120 ms, widening to 180 ms), language and voice preference.

```mermaid
flowchart LR
  A[Player in hub or island] --> B{Has a crew?}
  B -->|Party of friends| C[Crew leader picks contract & depth]
  B -->|Solo| D{Choose}
  D -->|Go solo| E[Solo expedition<br/>scaled difficulty]
  D -->|Quick crew| F[Matchmaking queue]
  F --> G[Match by: zone, depth,<br/>Gear Score band, region/ping,<br/>language, voice preference]
  G --> C
  C --> H[Launch expedition]
```

| Matchmaking factor | Rule |
|---|---|
| Region / ping | Hard limit: < 120 ms, widening to 180 ms after 60 s |
| Gear Score | Within ±30 of the contract's recommended value; widens after 45 s |
| Depth access | All members must have unlocked the chosen depth |
| Backfill | Crews can enable "open slot" so players can join an expedition in progress, but only during the [[Expedition-Session-Loop\|Shallows]] phase |
| Age-appropriate settings | Respect platform chat/age restrictions; voice opt-in only |

---

## Related
- Parent: [[Multiplayer-Mechanics]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Matchmaking Queues with MemoryStore]]
- [[Parties and Group Teleports]]
- [[Reserved and Private Servers in Practice]]
