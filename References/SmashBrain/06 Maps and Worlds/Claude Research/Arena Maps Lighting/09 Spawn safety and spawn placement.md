---
title: Spawn safety and spawn placement
tags: [maps, spawns, fairness, layout, research, track-n]
date: 2026-10-25
---
# Spawn safety and spawn placement

## Purpose
Put spawns where a fighter gets a moment to orient, has more than one way out, and can't be farmed. Contact should still come quickly.

## Mechanism (own words)
- **Roblox's laser-tag greybox:**
  - Central spawn rooms sit at opposite ends.
  - Each spawn has **two exits**; one would become a bottleneck.
  - Spawns give cover from the nearest cross lane.
  - Spawns scattered near heavy combat make a game much harder.
- **Halo's Chill Out study:** spawn logic blocks respawns near enemy-held rooms. High-level teams use this to herd respawns into weak rooms, so spawn rules are part of map control.

## Application to Smash Universe
SMASH spawns give a 2.5 s hidden ForceField (`SpawnProtection`). Late joiners can enter an FFA in progress, and spawn selection already avoids nearby bots ([Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)).

**Rules (proposal):**
1. **Protection radius:** 2.5 s × 26 studs/s ≈ 65 studs. A spawn should be at least 70 studs (walking distance) from the centre of the nearest focal pocket. Protection then runs out just as the fighter reaches the action, not in the middle of it.
2. **Sightline shield:** no spawn should be visible from a pocket or a roof more than 80 studs away along a clear line. Use a building corner or wall as a spawn "porch".
3. **Two exits** from every spawn porch, leading to different routes.
4. **Facing:** spawn facing the arena centre, as Gotham already does. Arriving facing a wall is disorienting.
5. **Count:** at least player count + 2. FFA's 6 slots need 8 or more spawn points, so the selector has choices. Watchtower has 8 and Safehouse 10; Metropolis has only 2 listed, which is a gap worth checking. Kahndaq has 4.
6. **Spawn selection logic:** prefer the spawn that maximises the minimum distance to living enemies and isn't in any enemy's camera view. That's a code concern for track K; the map only needs to supply enough good candidates.
7. **Keep the area clear:** the owner rule for Metropolis already says keep spawns open and the monorail at least 21 studs away. Apply it to every map: nothing within 8 studs of a spawn pad that could snag movement.
8. **Lighting cue:** a subtle, consistent floor marker or light at spawn porches helps orientation after a respawn. Avoid bright neon (owner: no blinding white).

## Failure checklist
- [ ] Fewer spawn points than players + 2.
- [ ] A spawn visible from a roof or long lane.
- [ ] A spawn with a single exit.
- [ ] A spawn inside a focal pocket, so protection expires mid-fight or the spawner gets farmed.
- [ ] A spawn facing a wall.
- [ ] Props or monorail pillars within 8 studs of a spawn pad.

## Sources (what was read)
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): spawn zone section.
- The Level Design Book, [Chill Out (Halo 1)](https://book.leveldesignbook.com/studies/mp/chill-out): competitive meta and spawn blocking.
- Vault: [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md), [Metropolis](../../SMASH%20Maps/Metropolis.md), [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Safehouse](../../SMASH%20Maps/Safehouse.md), [Spawn approaches that reveal choices before exposure](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Spawn%20approaches%20that%20reveal%20choices%20before%20exposure.md).

## Evidence limits
- The Metropolis spawn count comes from the map note (two listed). The live place may have more; it wasn't checked.

## Next exercise
Read-only Studio query: list every spawn part per map, its distance to the nearest pocket centre, and whether a raycast from the nearest roof reaches it. Write the results to a table.

Related: [01 Arena size versus player count](01%20Arena%20size%20versus%20player%20count.md) · [13 Camping spots audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
