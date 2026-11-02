---
title: "GDD — Core Loop, Progression, Economy & Multiplayer"
project: "Driftwrights (working title)"
created: 2026-11-02
type: design
status: draft
version: 0.1
owner:
tags:
  - gdd
  - game-design
  - core-loop
  - progression
  - economy
  - multiplayer
---

# Driftwrights — Game Design Document: Core Loop

## TL;DR
- Hub for the *Driftwrights* GDD: co-op salvage-and-build, crews of 1–4 raid storm ruins and grow a shared island base.
- Placeholder concept; structure, formulas and tables are reusable.
- Table of contents links every atomic section note in `GDD/Core-Loop/`.

> [!warning] Working concept
> The vault had no existing game concept, so this GDD uses an **original placeholder concept** (*Driftwrights*) to make the systems concrete. The structure, formulas and tables are meant to be reused. Swap in your own setting, names and numbers. All values are **starting points for tuning**, not final balance.

> [!summary] One-line pitch
> A co-op salvage-and-build game: crews of 1–4 pilot skiffs into a storm-wracked sky full of floating ruins, salvage what they can before the storm closes in, and bring it home to grow a shared island base. Each run is a gamble between pushing deeper and getting out alive with the loot.

## Table of Contents
> [!note] Atomic notes
> Each section is its own note in `GDD/Core-Loop/`. Sections 3–6 are split further by subsection.

1. [[Game-Overview]]
2. [[Design-Pillars]]
3. [[Core-Gameplay-Loops]]
    - [[Moment-to-Moment-Loop]]
    - [[Expedition-Session-Loop]]
    - [[Meta-Loop]]
    - [[Loop-Health-Checklist]]
4. [[Multi-Tier-Progression]]
    - [[Run-Progression-Relic-Cores]]
    - [[Player-Level]]
    - [[Gear-Tiers]]
    - [[Island-Tiers]]
    - [[Reputation-and-Zones]]
    - [[Mastery-and-Prestige]]
    - [[Season-Track]]
    - [[Progression-Pacing-Targets]]
5. [[Economy]]
    - [[Currencies-and-Resources]]
    - [[Faucets-and-Sinks]]
    - [[Reward-Formulas]]
    - [[Durability-and-Loss]]
    - [[Player-Market]]
    - [[NPC-Vendors]]
    - [[Monetization-Guardrails]]
    - [[Economy-Telemetry-and-Levers]]
6. [[Multiplayer-Mechanics]]
    - [[Session-Structure]]
    - [[Crew-Formation-and-Matchmaking]]
    - [[Crew-Size-Difficulty-Scaling]]
    - [[Crew-Roles]]
    - [[Cooperative-Mechanics]]
    - [[Social-and-Persistent-Multiplayer]]
    - [[Competitive-Layer]]
    - [[Anti-Griefing-and-Fair-Play]]
    - [[Network-and-Technical-Requirements]]
7. [[Retention-and-Live-Ops]]
8. [[Key-Metrics-and-Telemetry]]
9. [[Risks-and-Open-Questions]]
10. [[Tuning-Reference]]

---

## 11. Change Log
| Version | Date | Author | Changes |
|---|---|---|---|
| 0.1 | 2026-11-02 | | Initial draft: core loops, progression, economy, multiplayer |
| 0.2 | 2026-11-02 | | Split sections 1–10 into atomic notes under `GDD/Core-Loop/`; this note is now the hub |

## Related
- Bridges: [[Luau-Architecture]] · [[Security-Standards]] · [[Agent-Core-Directives]] · [[CLAUDE]] · [[Token-Optimization]]
- [[Templates/Project Template]] — use it to create the project tracking note for this game
- [[SQL vs NoSQL - Architectural Differences]] — backend data storage choices

## LihFolk References
- [[Core Loops and Session Design]]
- [[Genre Playbook - Naval and Open-Sea Adventure]]
