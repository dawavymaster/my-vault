---
title: "Destruction spectacle and its budget"
tags: [research, battlegrounds, genre, destruction, performance, vfx-limits, deep-dive]
date: 2026-10-25
---
# Destruction spectacle and its budget

**Purpose.** Record how the genre uses destruction and what its patch notes reveal about the performance cost, so SMASH's CityDestruction stays fun and affordable. Read this before adding destruction to any ability or map.

## Mechanism, in my words
- **Destruction is a headline feature.** JJS's game description says its destruction was inspired by "Combat Mayhem"; JJS's 4th M1 "will cause destruction"; HBG patches mention moves that "destroy pillars" and "destroy tiles"; TSB's KJ update fixed Build Mode not clearing destruction parts.
- **It is also the genre's recurring performance problem.** JJS's V1.83 notes say destruction "has been completely rewritten from the ground up"; the next hotfix (V1.83.1) says "brought back old destruction" under Performance; V1.83.2 added "universal limits to visual effects" and hid other players' effects when out of range in Creator Clash. TSB's KJ notes fixed "a lag bug that was creating millions of unnecessary things". HBG added a low-graphics option (v2.8).
- **Players get settings:** JJS has screen shake and flashing-light toggles; HBG added "less screenshake" and "low GFX".

So destruction is expected, but every leader has had to cap it, roll it back or give players a way to reduce it.

## Application to Smash Universe
SMASH's [Destruction](../../SMASH%20Systems/Destruction.md) already caps fine bricks (FINE_LIMIT 9000 alive, FINE_PER_PART 320) and resets dirty maps after a match. Owner rules: craters and cracks clear fast; nothing lingers.
- **Proposals:** (1) add a global VFX budget like JJS's "universal limits": a cap on simultaneous emitters and beams per client, with distance culling for other players' effects; (2) add a "reduce effects" setting (fewer debris pieces, no screen shake) for low-end phones; (3) measure brick counts during a 6-bot round before adding destruction to more abilities.
- Hand the measurement to the performance specialist route (studio-performance-evidence skill, Track K for networking).

## Failure checklist
- [ ] Destruction makes the server or low-end clients stutter during fights.
- [ ] Debris stays long enough to block movement or hide threats.
- [ ] A rewrite ships without a rollback path (JJS had to roll back within one hotfix).
- [ ] There is no player setting to reduce effects.

## Sources
- JJS description (Combat Mayhem inspiration), platform data: https://www.roblox.com/games/9391468976
- JJS Update Log V1.83, V1.83.1, V1.83.2: https://jujutsu-shenanigans.fandom.com/wiki/Update_Log
- JJS Settings (screen shake, flashing lights): https://jujutsu-shenanigans.fandom.com/wiki/Settings
- TSB KJ update notes (lag bug, build mode destruction): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- HBG update log (v1.3 less screenshake, v1.7 pillars, v2.8 low GFX, v3.9 tiles): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- SMASH: [Destruction](../../SMASH%20Systems/Destruction.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

## Evidence limits
Patch notes don't explain why destruction was rolled back; "performance" is the category label.

## Next exercise
Capture MicroProfiler and instance counts during a 6-bot FFA round on Metropolis with heavy destruction, using the studio-performance-evidence workflow, and record peak brick count against FINE_LIMIT.

Related: [Track G index](INDEX.md) · [34 Interactables](34%20Environmental%20interactables%20and%20wall%20combos.md) · [39 Settings](39%20Expected%20settings%20and%20accessibility%20toggles.md) · [42 VFX readability](42%20VFX%20and%20camera%20readability%20conventions.md)
