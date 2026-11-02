---
title: Cover in a melee-first brawler
tags: [maps, cover, combat, layout, research, track-n]
date: 2026-10-25
---
# Cover in a melee-first brawler

## Purpose
Decide what cover means in a game built on M1 combos and dashes, where nobody crouches and fires. Choose shapes that break line of sight, block projectiles and create mix-ups without stalling fights.

## Mechanism (own words)
The Level Design Book splits cover into three historical roles:
- **Maneuver:** you briefly step around an obstacle while running and gunning, as in arcade shooters.
- **Tactic:** you regularly duck and wait, as in realistic shooters.
- **System:** a snap-to-cover mechanic, as in cover shooters.

It describes cover shapes along these axes:

| Axis | Options |
|---|---|
| Height | half or full |
| Width | narrow or wide |
| Solidity | hard, or soft (blocks sight but not hits, or the reverse) |
| Facing | directional or freestanding |
| Verticality | trench or raised |
| Corners | sharp or round |
| Permanence | static or breakable/moving |
| Authorship | designer-built or player-built |

Two warnings from the book: avoid repetitive waist-high "cover boxes", and remember that rounded corners give less protection. Moving cover should be slow or huge.

## Application to Smash Universe
SMASH sits firmly in **cover as maneuver**. Cover exists to:
1. Break a ranged lock-on or beam line.
2. Create a corner where a melee hero can wait for an approach (an ambush).
3. Give a "pillar dance": circling an object to bait a whiff.

**Shape rules (proposal):**
- **Pillars and statues** at least 6 wide and 7 tall, freestanding, with round or octagonal bases so circling is smooth. The Metropolis roundabout statue is the model.
- **Low walls** 3 tall, vaultable with a jump. They block ground projectiles but not jump-ins, so ranged users can't hide forever.
- **Hard corners** at alley mouths. These are the ambush points, so keep the floor clear for 10 studs around each one for dash recovery.
- **Breakables:** SMASH already has destruction on Metropolis walls, Kahndaq and Safehouse. Breakable cover works when it reads as breakable (cracked material, wood, glass) and when breaking it gives a payoff: dust, an opened line. Keep at least 60 % of cover permanent so the map stays readable through a round.
- **Soft cover:** market awnings, smoke and steam vents block vision but not hits. Use them sparingly; they can hide telegraphs, which breaks the [VFX readability hierarchy](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/36%20VFX%20readability%20hierarchy.md).
- **Density:** about one piece of cover per 15 to 25 studs of open plaza diagonal. That's enough to break beams without turning the plaza into a maze.

**Cover and hitboxes:** make collision match the visual. A visual pillar with a box collision 2 studs wider makes "I hit the air" complaints. Use Hull or Box only where the shape really is boxy (see [54](54%20Part%20settings%20collision%20fidelity%20and%20query%20flags.md)).

## Failure checklist
- [ ] Rows of identical waist-high crates.
- [ ] Cover so dense that dash recoveries end up stuck on corners.
- [ ] Breakable cover that looks identical to permanent cover.
- [ ] Soft cover (steam, banners) hiding ability wind-ups.
- [ ] Collision that doesn't match the mesh, causing ghost blocks.
- [ ] Plazas with no cover, so beam heroes dominate.

## Sources (what was read)
- The Level Design Book, [Cover](https://book.leveldesignbook.com/process/combat/cover): read the shapes taxonomy and cover-as-movement sections.
- The Level Design Book, [Map balance](https://book.leveldesignbook.com/process/combat/balance): the "cover box" warning.
- Roblox, [Assemble an asset library](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library): CollisionFidelity guidance.
- Vault: [Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md), [Metropolis](../../SMASH%20Maps/Metropolis.md).

## Evidence limits
- The density figure is a starting guess, not a measured value.
- How SMASH projectiles interact with collision was not checked in code.

## Next exercise
Count the cover pieces in the Metropolis plaza quadrants and the open diagonals between them. Compare against the 15 to 25 stud rule.

Related: [05 Sightlines and ranged versus melee balance](05%20Sightlines%20and%20ranged%20versus%20melee%20balance.md) · [12 Interactables and destructible props](12%20Interactables%20and%20destructible%20props.md) · [Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md) · [INDEX](INDEX.md)
