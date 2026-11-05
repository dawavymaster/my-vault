---
title: "+1 Clone Every Second"
created: 2026-11-05
type: design
status: draft
tags:
  - clone-army
  - simulator
  - plus-one
  - project
related:
  - "[[Projects/Dropper/README]]"
---

# +1 Clone Every Second

## TL;DR
- Standalone "+1" simulator (separate from Driftwrights and Dropper). You gain **+1 clone of yourself every second**, and **10 clones auto-merge** into one bigger clone.
- Your army smashes **barricade lanes** for coins and eggs. **Pets multiply clone spawn rate.** **Rebirth** resets clones and coins for a permanent spawn multiplier.
- The steal layer: **raid other players' bases** with part of your army to take unhatched eggs and banked coins. This is the Steal-An-Egg hook, the top driver of CCU among the top 50 simulators (Nov 2026).
- Server-authoritative and **count-based**: clones are integers per tier, never one instance each. The client renders at most ~30 pooled followers.
- Reuse from Dropper: DataService (session lock), drone gacha/follower code → pets/clones, RebirthService.
- Monetization follows genre norms: paid stat boosts are allowed, but raid outcomes can't be bought and paid eggs show their odds (§5).

## 1. Pitch
"Every second there's one more of you." The army is visible on screen from second one and becomes an absurd crowd of giant clones within minutes. That makes for good thumbnails and clips, and anyone gets the loop in five seconds.

Studied from: +1 Venom Evolution, +1 Spider Arm (+1 stat), Steal An Egg / Steal a Brainrot (stealing), Pet Sim 99 / Bubble Gum Sim (egg multipliers). See the Nov 2026 market snapshot in chat (2026-11-05).

## 2. Core Loop
```mermaid
flowchart LR
    A[+1 clone / sec] --> B[Auto-merge 10 → 1 bigger clone]
    B --> C[Army Power]
    C --> D[Smash barricade lane]
    D --> E[Coins + Eggs]
    E --> F[Hatch pets]
    F -->|spawn multiplier| A
    C --> G[Raid other bases]
    G -->|steal eggs / coins| E
    E --> H[Bank eggs in base vault]
    H -.->|raided by others| G
    C --> I{Rebirth?}
    I -->|reset clones + coins| J[+50% spawn permanent, new zone]
    J --> A
```

## 3. Mechanics

### 3.1 Clone spawning
| Rule | Value |
|---|---|
| Base spawn | 1 clone / sec (server tick) |
| Tap "Clone!" button | +1 instant, 4 taps/sec cap (server rate limit) |
| Spawn rate | `base × (1 + Σ pet%) × rebirthMult × zoneBonus` |
| Offline gain | 25% of spawn rate, capped at 8 h |

### 3.2 Merge tiers (visual compression)
- Merging happens automatically: 10 of tier *n* become 1 of tier *n+1*.
- **Army Power = total clones × multipliers.** Merging changes how the army looks, not how strong it is. This is a performance device: 1M clones render as a few huge ones.

| Tier | Name | Equals | Scale |
|---|---|---|---|
| 0 | Clone | 1 | 1× |
| 1 | Twin | 10 | 1.4× |
| 2 | Squad | 100 | 2× |
| 3 | Titan | 1K | 3× |
| 4 | Colossus | 10K | 4.5× |
| 5 | Mega | 100K | 6× |
| 6 | Omega | 1M | 8× + aura |

### 3.3 Barricade lane
- Each zone is a straight lane of walls. A wall breaks when Army Power ≥ wall HP, and the army walks over it in a cinematic push.
- Wall HP scales ×1.6 per wall and ×8 per zone. Every 5th wall drops an **egg**; the last wall is a **boss gate** that unlocks the next zone.
- Zones (8 at launch): Backyard → Suburb → City → Factory → Desert → Ice → Volcano → Space.

### 3.4 Eggs & pets
- Each zone has an egg, bought with coins or dropped by walls. Pets give spawn rate +% (Common 5% to Secret 2,500%).
- 3 equip slots, +1 per 5 rebirths (max 8). Pets follow you, reusing the Dropper drone follower system.
- **Unhatched eggs** can be stored in your base vault (hatching takes 30 s to 10 min). Raiders can steal stored eggs, which creates the steal tension.

### 3.5 Raids (steal layer)
| Rule     | Value                                                                  |
| -------- | ---------------------------------------------------------------------- |
| Send     | Choose 10–90% of your army; the rest stays home on defense             |
| Resolve  | Attacking power vs. defending power (+20% defender bonus), server-only |
| Win      | Steal 1 unhatched egg **or** 10% of banked coins (attacker picks)      |
| Lose     | The units you sent are lost (they respawn at normal rate)              |
| Shield   | 10 min new-player shield; 3 min shield after being raided              |
| Fairness | You can raid targets 0.25×–4× your power; raiding up gives +50% loot   |
| Cooldown | 60 s per raider, 5 min per raider→target pair                          |

### 3.6 Rebirth
- Cost: clear the current zone's boss gate.
- Resets clones, coins and walls. Keeps pets, eggs and cosmetics. Grants a permanent **+50% spawn rate**, compounding.
- Rebirth tiers unlock clone skins (Shadow, Gold, Glitch).

## 4. Session Targets
| Moment | Target |
|---|---|
| First merge (Twin) | 10 s |
| First wall broken | 30 s |
| First egg | 2 min |
| First raid unlocked | 5 min |
| First rebirth | 25–40 min |

## 5. Monetization
**Decision (2026-11-05):** Driftwrights' [[Monetization-Guardrails]] do **not** apply here. Paid stat boosts are allowed, following genre norms.
- Cosmetic: clone outfits, merge VFX, army banners, emotes.
- Convenience: auto-tap, extra vault slots, +1 equip slot.
- Power: 2× spawn gamepass, 3× luck egg, coin packs, Robux-exclusive pets.
- **Hard limits:**
  - Raid outcomes can never be bought. No paid raid power, shield bypass or cooldown skip.
  - Every paid random item (eggs) shows its exact odds, as Roblox policy requires.

## 6. Tech Notes
- **Server owns** clone counts, power, raids and loot. The client only sends `Tap`, `StartRaid(targetUserId, percent)`, `BuyEgg(id)` and `Rebirth()`, all validated and rate-limited.
- Clones are `{[tier]: count}`. Big numbers use suffix formatting (K/M/B/T); use a float with mantissa past 1e15.
- The client renders the top ~30 highest-tier units as pooled R15 clones that copy the player's avatar description once, then just scale and recolor.
- Reuse from Dropper: `DataService` (session lock), `RebirthService` pattern, drone gacha → `PetService`, follower controller.

## 7. Risks
- **Raid frustration:** mitigated by shields, bracket limits and vault slots that can't be stolen.
- **Copycats:** the "+1" format is cheap to clone. Ship fast and keep a weekly update cadence (new zone or egg).
- **Number inflation** past zone 8 needs a soft cap or a prestige layer above rebirth.

## 8. Build Log
Code: `Projects/Clone-Army/src`, Rojo file `Projects/Clone-Army/default.project.json`. Reuses vault `Maid`, `Logger`, `ErrorCodes` and both `Runtime` scripts.

| Bit | Scope | Status |
|---|---|---|
| 1 | Clone spawning, taps, offline gain, merge tiers, HUD, army render | ✅ 2026-11-05 |
| 2 | Barricade lane (walls, coins, boss gate) | next |
| 3 | Eggs + pets (spawn multiplier) | — |
| 4 | Rebirth | — |
| 5 | Raids (steal layer) | — |
| 6 | Monetization (gamepasses, paid eggs with odds) | — |

**Bit 1 files:**
- `CloneConfig` (shared, pure rules)
- `CloneRemotes`
- `DataService` (session lock, from Dropper)
- `CloneService`
- `CloneHudController`
- `CloneArmyController`
- `tests/CloneConfig.spec.luau`

**Bit 1 decisions:**
- A tap grants **25% of spawn rate (min 1)**, not a flat +1, so tapping stays relevant after rebirths.
- Only the clone root is anchored. Body and accessories follow through joints; anchoring every part left accessories floating.
- Clones closer to the camera than 7 studs × scale fade to 75% transparency, so big tiers don't block the view.

**Bit 1 playtest (2026-11-05, Studio baseplate):**
- selene and luau-lsp: 0 errors. Spec: 9/9.
- Spawn rate measured at +1/s (18 → 21 in 3 s).
- With a 12,345-clone seed, the army showed Colossus, Titan, Squad, Twin and Clone units at the correct scales. Accessories stayed attached and the fade worked.
- Not yet tested: the tap rate limit, because Studio MCP can't fire remotes. Saving, because the place is unpublished.

## Related
- [[Projects/Dropper/README]] (reusable systems)
