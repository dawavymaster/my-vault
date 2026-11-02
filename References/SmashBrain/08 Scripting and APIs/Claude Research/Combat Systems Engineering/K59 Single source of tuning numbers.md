---
title: K59 Single source of tuning numbers
tags: [research, combat, data, balance, maintenance]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K59 Single source of tuning numbers

**Purpose:** stop the "which number is real?" problem: the vault, hero notes, cue modules, server packs and global scalers currently each hold timing and cooldown values.

## Mechanism

A tuning number has one **owner location**; every other place reads it. Global modifiers (cooldown scale, ability damage reduction) are applied in exactly one function at runtime, never baked into tables, so the base value stays meaningful to designers and the modifier can change in one edit. A change log records each tuning edit with its reason and owner line.

Layering that works:
1. **Base move data** (per hero, per move): design values as the hero note states them.
2. **Global modifiers** (one module): `CooldownScale = 1.38`, `AbilityDamageScale = 0.9`, M1 constants (0.3 s hitstun, 1.1 s pause).
3. **Runtime accessor**: `Tuning.cooldown(move)` returns `move.cooldown * CooldownScale`; nothing else multiplies.
4. **Presentation** reads the accessor (cooldown rings, ability tooltips) so the HUD never disagrees with the server.

## Application to Smash Universe

The owner audit of 2026-10-17 found cooldowns were x1.38 in total (+20% then +15%, `CooldownScale214 SCALE 1.38`) while hero notes keep pre-scale values; the Spider-Man X note records 15.4 s in game for 14 pre-scale. That convention is good; make code follow it everywhere:
- Find every place that multiplies cooldowns or damage and route it through one accessor.
- When the owner says "make X 1 s shorter", edit base data, recompute the in-game value with the accessor, and record both in the hero note and `99 Vault Administration/History/Timeline.md`.
- Keep the M1 constants in the global module and reference them from the lint ([K58](K58%20Move%20data%20lint%20against%20owner%20rules.md)).

## Failure checklist
- A scaled value written back into base data (double scaling on the next pass).
- HUD computing its own cooldown.
- A hero pack with a local copy of `ParryStun`.
- Tuning edits with no vault record.

## Sources
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): 2026-10-12 (+20%), 2026-10-17 audit line (x1.38), 2026-10-24 Spider-Man X cooldown (read).
- Local export `Config.lua` (base numbers living next to keys).

## Evidence limits
The number of places that apply scales in live code is unknown.

## Next exercise
Grep live scripts for `1.38`, `1.2`, `0.9` multipliers and `CooldownScale` and list every scaling site.

Related: [K Combat Systems Engineering](INDEX.md) · [K57 Data-driven move definitions](K57%20Data-driven%20move%20definitions.md) · [Cooldown clarity after rejected actions](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Cooldown%20clarity%20after%20rejected%20actions.md)
