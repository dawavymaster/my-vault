---
title: "Core Loop — 3. Core Gameplay Loops"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - core-loop
---

# 3. Core Gameplay Loops

## TL;DR
- Three nested loops: moment-to-moment (5–30 s) → expedition (12–20 min) → meta (days–weeks).
- Inner loops feed loot/XP outward; outer loops feed tools, zones and verbs back in.

The game is built from three nested loops. Each inner loop feeds resources into the loop outside it.

```mermaid
flowchart TB
  subgraph Meta["META LOOP — days/weeks"]
    direction LR
    M1[Unlock new zones & tiers] --> M2[Grow island & crew rank] --> M3[Seasonal goals & mastery] --> M1
  end
  subgraph Session["SESSION LOOP — 12–20 min"]
    direction LR
    S1[Prepare at island] --> S2[Launch expedition] --> S3[Salvage & fight] --> S4{Extract or push deeper?}
    S4 -->|Push| S3
    S4 -->|Extract| S5[Return & process loot] --> S1
  end
  subgraph Moment["MOMENT-TO-MOMENT — 5–30 sec"]
    direction LR
    A1[Traverse / grapple] --> A2[Spot salvage or threat] --> A3[Harvest / fight / solve] --> A4[Pocket loot, manage weight] --> A1
  end
  Moment -->|loot, XP| Session
  Session -->|materials, blueprints, currency| Meta
  Meta -->|new tools, zones, modifiers| Session
  Session -->|new verbs, gear| Moment
```

## Sections
- [[Moment-to-Moment-Loop]]
- [[Expedition-Session-Loop]]
- [[Meta-Loop]]
- [[Loop-Health-Checklist]]

---

## Related
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Core Loops and Session Design]]
- [[Retention and Return Hooks]]
