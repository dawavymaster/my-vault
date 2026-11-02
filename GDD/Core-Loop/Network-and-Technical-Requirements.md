---
title: "Core Loop — 6.9 Network & Technical Requirements"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - multiplayer
---

# 6.9 Network & Technical Requirements

## TL;DR
- Server-authoritative combat/loot/economy with client-predicted movement; 30 Hz expeditions, 10–20 Hz hubs.
- Interest radius ~250 studs, 120 s reconnect window, transactional market saves, full cross-play.

| Aspect | Requirement |
|---|---|
| Authority | Server-authoritative for combat, loot, inventory, economy; client prediction for movement and grapple |
| Tick rate | 30 Hz for expeditions, 10–20 Hz in hubs |
| Interest management | Only replicate debris/enemies within ~250 studs/meters of a player or a crew member |
| Reconnect | Rejoin expedition within 120 s with state restored |
| Persistence | Save on debrief, island edits (debounced), market transactions (transactional, atomic) |
| Data | Player profile + inventory as documents; market & trades in a store with transactions (ACID) — see [[SQL vs NoSQL - Architectural Differences]] |
| Cross-play | Full cross-play; input-based matchmaking option for competitive modes only |

---

## Related
- Bridges: [[Error-Resolution-Log]] · [[Memory-Management]]
- Parent: [[Multiplayer-Mechanics]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[References/LihFolk/03 Architecture and Networking/Client-Server Model|Client-Server Model]]
- [[References/LihFolk/03 Architecture and Networking/Network Ownership|Network Ownership]]
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|Instance Streaming]]
- [[Network Performance]]
