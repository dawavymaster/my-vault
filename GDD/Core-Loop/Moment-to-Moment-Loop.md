---
title: "Core Loop — 3.1 Moment-to-Moment Loop (5–30 s)"
created: 2026-11-02
type: design
status: draft
tags:
  - gdd
  - game-design
  - core-loop
---

# 3.1 Moment-to-Moment Loop (5–30 s)

## TL;DR
- Traverse → Spot (Salvage Lens, 8 s cooldown) → Act (1.5–4 s per node) → Pocket.
- Haul weight is the per-moment push-your-luck lever: penalties start at 70% fill, pickup blocked at 100%.

| Step | Player action | Feedback | Design notes |
|---|---|---|---|
| **Traverse** | Run, jump, grapple-hook between debris, glide | Wind whoosh, speed lines, camera FOV kick | Movement should feel good with no goal at all; it is the "toy" |
| **Spot** | Scan with the **Salvage Lens** (highlights loot and hazards) | Pinging outlines colored by rarity | Short cooldown (8 s) so scanning is a rhythm, not spam |
| **Act** | Harvest (hold to cut), fight (melee + tool), or solve (power a ruin console) | Particle burst, satisfying "clunk", item pop | Each salvage node takes 1.5–4 s, short enough to keep moving |
| **Pocket** | Loot enters the **Haul** inventory, which has weight | Weight meter fills; movement slows past 70% | Weight is the main push-your-luck lever in a single moment |

**Core verbs:** Move · Grapple · Scan · Cut · Fight · Carry · Repair · Signal

## Weight & Encumbrance
| Haul fill | Effect |
|---|---|
| 0–70% | No penalty |
| 70–90% | −15% move speed, grapple range −20% |
| 90–100% | −30% move speed, cannot glide |
| 100% | Cannot pick up; must drop or **bank** to the skiff |

---

## Related
- Parent: [[Core-Gameplay-Loops]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Game Feel Start Here]]
- [[Input Responsiveness Buffering and Coyote Time]]
