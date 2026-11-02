---
title: "Core Loop — 5.7 Monetization Guardrails"
created: 2026-11-02
type: design
status: draft
implemented_by:
  - src/shared/EconomyManager.luau
tags:
  - gdd
  - game-design
  - economy
---

# 5.7 Monetization Guardrails

## TL;DR
- Allowed: cosmetics, season premium track, generous convenience (presets, storage).
- Banned: power/stat sales, paid materials, randomized paid loot, blocking timers, sold XP boosts.
- Every paid item shows exact contents and price; follows age-10+ platform rules.

| ✅ Allowed | ❌ Not allowed |
|---|---|
| Cosmetics: character, skiff, island decor, emotes | Gear, Item Power, stat boosts |
| Season premium track | Selling materials for premium currency |
| Extra loadout presets, extra storage (with generous free amounts) | Loot boxes with randomized paid outcomes |
| Crew-wide cosmetic gifts | Paid timers that block gameplay |
| Convenience that saves clicks, never effort | XP boosts on sale (prestige boosts are earned only) |

- All paid items show their **exact contents and price** up front; nothing is randomized.
- Spending limits and parental controls follow platform and regional rules (especially important for an audience aged 10+).

---

## Related
- Parent: [[Economy]]
- Hub: [[GDD/Core-Loop]]

## LihFolk References
- [[Monetization Overview]]
- [[Ethical Design and Player Trust]]
- [[Paid Random Items and Odds Disclosure in Practice]]
- [[Limited-Time Offers - Design and Ethics]]
