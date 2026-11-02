---
title: "Core Loop — 3.2 Session Loop — the Expedition (12–20 min)"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - core-loop
---

# 3.2 Session Loop — the Expedition (12–20 min)

## TL;DR
- Prep → Launch → Shallows → Midstorm → Eye Wall → Extract → Debrief; extract from any depth.
- Squall Timer: storm pressure fills over time (faster with noise); at 100% the depth collapses and players get 60 s to leave.
- A wipe loses the unbanked haul.

```mermaid
stateDiagram-v2
  [*] --> Prep
  Prep --> Launch: crew ready
  Launch --> Shallows
  Shallows --> Midstorm: push deeper
  Midstorm --> EyeWall: push deeper
  Shallows --> Extract
  Midstorm --> Extract
  EyeWall --> Extract
  Extract --> Debrief: success
  Shallows --> Downed
  Midstorm --> Downed
  EyeWall --> Downed
  Downed --> Debrief: wiped (lose unbanked haul)
  Debrief --> Prep
```

| Phase | Duration | Goal | Key decision |
|---|---|---|---|
| **1. Prep** | 1–3 min | Pick loadout, repair skiff, choose contract | Which tools and consumables to risk bringing |
| **2. Launch** | 30 s | Fly the skiff to a drop point | Which ruin cluster to target (known value vs. unknown) |
| **3. Salvage (Depth 1: Shallows)** | 3–5 min | Gather common materials and finish the contract | Is this enough, or push on? |
| **4. Depth 2: Midstorm** | 3–5 min | Rare materials, elite enemies, ruin vaults | Spend consumables now or save them? |
| **5. Depth 3: Eye Wall** | 2–4 min | Legendary salvage, boss "Wardens" | High risk and high reward; the storm timer is fastest here |
| **6. Extract** | 30–90 s | Return to the skiff and launch through the storm front | Defend the skiff while it spins up its engines |
| **7. Debrief** | 30–60 s | Loot tally, XP, contract rewards | — |

## The Squall Timer (core tension)
- Each depth has a **storm pressure meter** that fills over time and fills faster with noise (combat, explosions).
- At 100%, the depth becomes **Collapse**: heavy damage over time and enemy surges. Players have **60 s** to extract or drop to a shallower depth.
- **Banking:** players can send haul to the skiff at **Beacon Anchors** (1–2 per depth) to protect it. Banking costs time and makes noise.

| Outcome | Haul kept | XP kept | Notes |
|---|---|---|---|
| Clean extraction | 100% | 100% | + Extraction bonus (+10% currency) |
| Extraction with downed teammates (revived at skiff) | 100% | 100% | Downed players drop 25% of their haul where they fell |
| Crew wipe | **Banked only** + 20% "insurance" of unbanked commons | 75% | Gear durability −25% |
| Abandon (quit) | Banked only | 50% | Discourages leaving mid-run (see [[Anti-Griefing-and-Fair-Play]]) |

> [!tip] Why it works
> Losing unbanked haul creates tension. Banking, insurance and keeping XP make sure a failed run still moves progression forward, so failure stings but does not feel like wasted time.

---

## Related
- Parent: [[Core-Gameplay-Loops]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Core Loops and Session Design]]
- [[Spawn Director - Credit Budgets and Player-Count Scaling]]
