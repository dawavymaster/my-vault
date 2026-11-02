---
title: R6 movement metrics grid
tags: [maps, metrics, r6, movement, blockout, research, track-n]
date: 2026-10-25
---
# R6 movement metrics grid

## Purpose
Turn SMASH's real movement numbers into a building grid, so jump gaps, ledges, walls and grapple anchors are sized on purpose, not by eye.

## Mechanism (own words)
The Level Design Book separates two kinds of metric:
- **Player metrics** are measured facts: speed, jump height, character size.
- **Building metrics** are chosen rules: hall width, cover height, door size.

You build a "metrics zoo" test map that shows each value, playtest it, and only then build real levels. The book also recommends world-aligned grid textures, so scale stays readable during blockout.

Roblox physics supplies the inputs:
- Default gravity is 196.2 studs/s².
- WalkSpeed is measured in studs per second.
- With UseJumpPower on, a jump applies an upward speed equal to JumpPower.
- The units page sets 1 stud = 28 cm.

For an upward speed v and gravity g:
- apex rise = v² / 2g
- air time on flat ground = 2v / g
- horizontal jump length = run speed × air time

## Application to Smash Universe
Vault inputs: JumpPower 64, walk 16, sprint 26, Q dash 16 studs in 0.2 s, Zip range 50, flight 28/38 with a 3.2 s meter. Gravity is assumed to be the default 196.2; check it in Workspace.

| Metric | Value | Building rule (proposal) |
|---|---|---|
| Jump apex (root rise) | 64² / 392.4 = **10.4 studs** | Ledges up to 9 studs are reliable climbs. Avoid 10 to 11 (frame-perfect). Walls meant to block need at least 13 |
| Air time | 2·64 / 196.2 = **0.65 s** | Landing recovery has to fit the gameplay pacing |
| Running jump at sprint | 26 × 0.65 = **17 studs** | Gaps up to 14 are safe. 15 to 18 is a skill jump. Over 20 needs dash or flight |
| Walking jump | 16 × 0.65 = 10.4 studs | Keep mandatory gaps under 8 |
| Jump plus Q dash (if usable in the air) | ~17 + 16 = **~33 studs** | Optional shortcut gaps of 25 to 30 |
| R6 height | ~5 studs (legs 2, torso 2, head 1) | Low cover 3 studs; full cover at least 7 |
| R6 width with arms | ~4 studs | Doors at least 8; combat corridors at least 14 (see [03](03%20Building%20metrics%20for%20SMASH%20arenas.md)) |
| Top of head at jump apex | 5 + 10.4 ≈ **15.5 studs** | Ceilings over fight spaces at least 18. Ceilings of 12 to 14 deliberately block jumping |
| Zip/grapple reach | 50 studs | Anchors within 40 studs of the landing, with a clear line |
| Flight distance per meter | 3.2 s × 28 to 38 ≈ **90 to 120 studs** | Energy-barrier roof at least 30 studs above the highest roof |
| Real scale | 1 stud = 28 cm, so an R6 is about 1.4 m | SMASH builds to player scale, not real scale (note 03) |

**Grid:** snap blockout to 1, 2 and 4 studs, and size major modules in multiples of 8. One jump is then about 2 modules and one second of sprint about 3, which is easy to count in screenshots. The Roblox laser-tag greybox uses 5-stud snapping and the Modern City kit uses 7.5. Pick one grid per kit and stick to it.

**Metrics zoo (proposal):** build this in a private test place, never the live game.
- Ledges at 6, 8, 9, 10, 11 and 13 studs.
- Gaps at 10, 14, 17, 20, 25 and 33 studs.
- Corridors 8, 10, 14 and 18 wide.
- Ceilings at 12, 15 and 18.
- A grapple pole every 10 studs out to 60.

Test with heavy (13/21), default (16/26) and blur (21/36) speed tiers.

## Failure checklist
- [ ] A route that needs an exact 10.4-stud ledge climb.
- [ ] Gaps sized for speedsters, with no alternative route for heavies.
- [ ] Ceilings low enough to clip a jump in an open fight space.
- [ ] Grapple anchors beyond 50 studs or without line of sight.
- [ ] Gravity or JumpPower changed later without re-measuring the zoo.

## Sources (what was read)
- The Level Design Book, [Metrics](https://book.leveldesignbook.com/process/blockout/metrics): read in full (player vs building metrics, metrics zoo, grid textures, jump-preview tools).
- Roblox docs, read from the creator-docs source:
  - Humanoid [WalkSpeed, JumpPower, JumpHeight](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
  - Workspace [Gravity](https://create.roblox.com/docs/reference/engine/classes/Workspace) (196.2)
  - [Roblox units](https://create.roblox.com/docs/physics/units) (1 stud = 28 cm)
- Roblox [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): 5-stud snap, 10-stud halls and walls.
- Roblox [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments): 7.5-stud kit.
- Vault: [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md), [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md).

## Evidence limits
- These are ideal projectile numbers. The Humanoid applies its own state handling and air control, so the real jump has to be measured in Studio.
- Whether the Q dash works in the air was not checked.

## Next exercise
Build the zoo in a scratch place. Record each ledge and gap pass rate per speed tier (10 tries each) and correct this table with measured values.

Related: [03 Building metrics for SMASH arenas](03%20Building%20metrics%20for%20SMASH%20arenas.md) · [07 Verticality and floor planes](07%20Verticality%20and%20floor%20planes.md) · [Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md) · [INDEX](INDEX.md)
