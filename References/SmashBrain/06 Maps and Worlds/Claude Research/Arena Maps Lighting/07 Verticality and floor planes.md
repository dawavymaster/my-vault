---
title: Verticality and floor planes
tags: [maps, verticality, layout, flight, research, track-n]
date: 2026-10-25
---
# Verticality and floor planes

## Purpose
Use height (roofs, balconies, stairs, drops) to add choices and drama, without building a layered maze that a third-person camera and R6 fighters can't read. Flying heroes also have to stay fair.

## Mechanism (own words)
The Level Design Book's verticality chapter makes four points.
- **Floor planes.** Group small height changes into a few distinct planes. Most maps stop at three per area (bottom, middle, top), because a fourth adds no new dynamics and overloads players.
- **Downward flow is cheap, upward flow is expensive.** Gravity makes drops easy and one-way. Going up needs stairs, ramps, ladders, jump pads or lifts, all of which take space.
- **Too much height frustrates aiming.** Competitive shooters are mostly flat for that reason. Console players especially park their camera at chest height.
- **Height as orientation.** In Halo's Chill Out, a ground fog layer in the lowest rooms helps players feel where they are vertically.

Roblox's laser-tag greybox uses a mezzanine (rise) and an outdoor drop. Peaks and valleys let the designer control who can see whom. A rise creates a feeling of advantage and a drop pushes players into quick decisions.

## Application to Smash Universe
Inputs: jump apex 10.4 studs, flyers with 3.2 to 3.8 s of flight, Zip/grapple 50 studs, and knockback that launches fighters.

**Three-plane rule for SMASH arenas (proposal):**

| Plane | Height above street | Access | Role |
|---|---|---|---|
| Street | 0 | everywhere | main brawl space |
| Ledge / mezzanine | 8 to 12 | stairs, ramps, jump from low walls, Zip | overlook and ambush |
| Roof | 25 to 45 | stairs inside buildings, Zip poles, flight | optional power position, contested |

- Every upper plane needs **at least two ways up and three ways down**. Drops are free, so add roof edges with clean drop zones below.
- **Landing zones:** a drop from 25 to 45 studs must land on a clear floor at least 10×10 studs, not on props. See [Vertical routes need readable landing and exit space](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Vertical%20routes%20need%20readable%20landing%20and%20exit%20space.md).
- **Flyers:** cap the energy-barrier ceiling at roof height + 30 to 40 studs. Flyers can then reach rooftops but can't hover out of melee reach for a whole round. The flight meter already limits them.
- **Knockback upward** into a low ceiling stalls juggles. Keep main plazas open to the sky.
- **Fog for height:** a thin, low ground haze in Gotham's lowest streets, or Batcave mist, signals "down here". Use Atmosphere and particles sparingly so readability holds (see [39](39%20Atmosphere%20recipes.md)).
- **Kahndaq:** 8 two-exit buildings and 4 roof stair flights already give a street, interior and roof structure. Check that every roof has two exits.

## Failure checklist
- [ ] More than three distinct planes in one plaza.
- [ ] A roof with a single access point, which turns into a camping spot.
- [ ] Drops that land on props or clutter.
- [ ] Barrier ceiling so high that flyers can stall out of reach.
- [ ] Juggles cut short by low overhangs in the main fight space.
- [ ] Mezzanine heights of 10 to 11 studs that need a perfect jump.

## Sources (what was read)
- The Level Design Book, [Verticality](https://book.leveldesignbook.com/process/layout/flow/verticality): read in full.
- The Level Design Book, [Chill Out (Halo 1)](https://book.leveldesignbook.com/studies/mp/chill-out): ground fog for vertical orientation, room structure.
- Roblox, [Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment): mezzanine and drop, sightline control.
- Vault: [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md) (roof flights, two-exit buildings), [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md) (flight meter).

## Evidence limits
- The plane heights are proposals based on the jump maths in note 02.
- The SMASH barrier ceiling heights on each map were not checked.

## Next exercise
List the barrier ceiling height and the highest roof for Metropolis and Kahndaq. Flag any map where the gap is over 50 studs.

Related: [02 R6 movement metrics grid](02%20R6%20movement%20metrics%20grid.md) · [10 Edges, boundaries and out-of-bounds](10%20Edges%20boundaries%20and%20out-of-bounds.md) · [13 Camping spots audit](13%20Camping%20spots%20and%20dominant%20positions%20audit.md) · [INDEX](INDEX.md)
