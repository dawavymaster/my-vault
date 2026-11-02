---
title: "Core Loop — 4. Multi-Tier Progression"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/server/Services/ProgressionService.luau
tags:
  - gdd
  - game-design
  - progression
---

# 4. Multi-Tier Progression

## TL;DR
- Six progression layers at different speeds: Run → Player Level → Gear → Island → Reputation → Mastery, plus the Season Track.
- Gear Tiers are the main power axis; Level and Reputation gate options, not stats.

Progression runs on **six layers** at different speeds. Fast layers keep players engaged during a session; slow layers give reasons to return over months.

| Tier | Layer | Speed | Represents | Resets? | Power impact |
|---|---|---|---|---|---|
| T1 | **Run progression** | Minutes | In-run pickups (Relic Cores) | Every expedition | Temporary, high |
| T2 | **Player Level** | Hours | Overall experience | Never | Low (unlocks options, not stats) |
| T3 | **Gear Tiers** | Days | Tools, weapons, skiff parts | Never (can be salvaged back) | **Main power axis** |
| T4 | **Island Tiers** | Days–weeks | Base growth, shared by the crew | Never | Medium (crafting access, passives) |
| T5 | **[[Reputation-and-Zones\|Reputation & Zones]]** | Weeks | Access to harder content | Never | Gate (not stats) |
| T6 | **Mastery & Prestige** | Months | Long-term expertise | Optional prestige | Cosmetic + tiny perks |
| ∞ | **Season Track** | 8 weeks | Seasonal engagement | Each season | Cosmetic / convenience only |

```mermaid
flowchart LR
  Run[T1 Run<br/>Relic Cores] -->|XP| PL[T2 Player Level]
  Run -->|Materials| Gear[T3 Gear Tiers]
  Run -->|Materials + Scrap| Island[T4 Island Tiers]
  Run -->|Contracts| Rep[T5 Reputation]
  Island -->|unlocks crafting stations| Gear
  Rep -->|unlocks zones/materials| Gear
  Gear -->|survive deeper| Run
  PL -->|unlocks loadout slots| Run
  Gear -->|usage| Mastery[T6 Mastery]
```

## Sections
- [[Run-Progression-Relic-Cores]]
- [[Player-Level]]
- [[Gear-Tiers]]
- [[Island-Tiers]]
- [[Reputation-and-Zones]]
- [[Mastery-and-Prestige]]
- [[Season-Track]]
- [[Progression-Pacing-Targets]]

---

## Related
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Progression Levels and Unlocks]]
- [[Progression and Pacing Design]]
