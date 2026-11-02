---
title: Building metrics for SMASH arenas
tags: [maps, metrics, blockout, camera, research, track-n]
date: 2026-10-25
---
# Building metrics for SMASH arenas

## Purpose
One shared size sheet for doors, corridors, stairs, cover, props and ceilings, so every map builder (Blender, Studio or helper agents) produces spaces that work with SMASH's camera and fighters.

## Mechanism (own words)
Building metrics are designer choices that a team writes down so everyone builds to them.
- **The Level Design Book:**
  - Halls at least twice the player's width.
  - Doors narrower than halls, so the frame reads.
  - Stairs at roughly 30 to 35 degrees, with landings every 12 to 16 steps.
- **Joel Burgess (Skyrim and Fallout kits):**
  - One uniform door frame for the whole game.
  - Never narrower than two character widths.
  - Gameplay measurements decided before kit art begins.
- **Roblox's laser-tag greybox:** every doorway and hall is at least 10 studs wide and every wall at least 10 tall, so two players can pass and the camera can move.

Game spaces should *feel* right at the player's scale. Copying real-world proportions makes levels feel too big and complicated.

## Application to Smash Universe
SMASH uses an over-the-shoulder camera with zoom 6.5 to 11.5 studs and a starting pitch of -8 degrees. That pushes sizes above the Roblox tutorial minimums.

| Element | SMASH value (proposal) | Why |
|---|---|---|
| Door / gate | 8 wide × 12 tall, one frame for every map | Two R6 fighters pass; a jump through doesn't clip the head |
| Combat corridor or alley | at least 14 wide | The camera at 11.5 back needs side room; two fighters can circle |
| Traversal-only passage | 10 wide | The Roblox minimum; no fights expected here |
| Plaza (focal pocket) | 60 to 100 across | Room for a 6-player scramble and G ultimates |
| Ceiling over a fight space | at least 18 | The head reaches about 15.5 at jump apex (note 02) |
| Low "friction" ceiling | 12 to 14 | Deliberately stops jumping, Chill Out style (note 26) |
| Stairs | 1-stud risers, 1.5 to 2-stud treads (about 30 to 34 degrees) | Readable climb, no step-snag on R6 |
| Ramp | 30 degrees or less on main routes | Walking animation stays believable |
| Low cover / ledge | 3 studs | Hides legs but not torso; can be vaulted |
| Full cover / line-of-sight block | at least 7 tall, 6 wide | Hides a whole R6, including from camera-height views |
| Street props (benches, bins) | 2.5 studs or lower, outside main lanes | Avoids movement snags (see [Clutter clusters](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md)) |
| Roof-edge lip | 1 stud | Edge reads clearly without blocking knockback |
| Wall between lanes | at least 13 tall | Above jump reach, so it really separates the lanes |

**Camera clearance:** with zoom up to 11.5, keep a space about 12 studs behind the fighter and 6 to either side free of tall geometry wherever fights are common. Otherwise the camera collides and pops in (see [04](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md)).

**Scale words for prompts:** "doorway" always means 8×12, "alley" means 14 to 18 wide, and "plaza" means 60 to 100 across. Helpers then build to the same sizes without guessing.

## Failure checklist
- [ ] Real-world-sized doors (about 3 studs) on a meshed building, so fighters can't fit.
- [ ] Door sizes that differ between maps, which breaks animations and AI.
- [ ] Main alleys under 12 studs, where the camera pops in constantly.
- [ ] Decorative props in a lane that catch the Q dash.
- [ ] Stairs with 2-stud risers that make R6 fighters hop.

## Sources (what was read)
- The Level Design Book: [Metrics](https://book.leveldesignbook.com/process/blockout/metrics) (architecture table and advice) and [Modular kit design](https://book.leveldesignbook.com/process/blockout/metrics/modular).
- Joel Burgess, [Skyrim's Modular Approach to Level Design (GDC 2013 write-up)](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html): read the sections on the uniform door frame, the two-character-width minimum and fixing gameplay measurements early.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): 10-stud halls and walls.
- Vault: [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md) (zoom 6.5 to 11.5).

## Evidence limits
These sizes are untested proposals. The camera clearance figure comes from geometric reasoning, not a measured collision rate.

## Next exercise
In the metrics zoo, fight bots in 10, 14 and 18-stud alleys and count camera pop-ins per minute. Pick the narrowest width with fewer than one pop per minute.

Related: [02 R6 movement metrics grid](02%20R6%20movement%20metrics%20grid.md) · [04 Camera clearance](04%20Camera%20clearance%20for%20over-the-shoulder%20fighting.md) · [Clearance envelopes for walking turning and dashing](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Clearance%20envelopes%20for%20walking%20turning%20and%20dashing.md) · [INDEX](INDEX.md)
