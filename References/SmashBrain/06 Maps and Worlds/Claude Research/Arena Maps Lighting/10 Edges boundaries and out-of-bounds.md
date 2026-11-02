---
title: Edges, boundaries and out-of-bounds
tags: [maps, boundary, barrier, out-of-bounds, research, track-n]
date: 2026-10-25
---
# Edges, boundaries and out-of-bounds

## Purpose
Make the arena edge readable, fair and in line with the owner's rules. Understand why platform fighters treat edges as a kill mechanic and SMASH doesn't.

## Mechanism (own words)
- **Smash: blast lines.** Invisible boundaries outside the camera view; crossing one is the standard KO.
  - The lower line catches failed recoveries.
  - The upper line only KOs at enough launch speed.
  - Some stages have **walk-offs**, where the floor runs right to a side blast line.
- **Smash: why walk-offs get banned.** Permanent walk-offs and walls are among the most common reasons for a tournament ban. They create camping spots and very easy KOs, and they remove the offstage recovery game. Temporary walk-offs are tolerated.
- **Roblox (Duvall Drive):** with streaming on, Roblox put blocking geometry along the player's path and curved the road so players never saw the empty end of the world.

## Application to Smash Universe
**Owner rules:**
- The map edge is a plain animated energy barrier: ForceField material walls plus a ceiling. This is the newest line and it overrides the older styled-border lines.
- Everything stays loaded; no void at map edges.
- Kahndaq's Border191 walls sit at ±153.5 (scaled to about ±177 at 1.2x), with an escape limit in UniverseRounds.

**Design rules that follow (proposal):**
1. **No ring-outs.** SMASH KOs come from health, not blast lines, so the barrier must be a hard stop, never a death zone. Knockback into the barrier should feel like a wall hit (a wall bounce is a design option for track K).
2. **Barrier distance:** keep the barrier at least 10 studs beyond the last walkable street edge, so fighters rarely fight with their back to it. A camera pinned against the barrier sees ForceField fill the screen, which is ugly and hurts readability.
3. **Backdrop beyond the barrier:** a skyline ring (Metropolis), dunes and pyramids (Kahndaq), the Earth (Watchtower). Rendered geometry should reach the horizon, so the barrier frames a world rather than a void. See [Horizon construction that survives high viewpoints](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Horizon%20construction%20that%20survives%20high%20viewpoints.md).
4. **Ceiling:** the visible energy roof sits 30 to 40 studs above the highest roof (note 07). It's a ceiling for flyers and knockback alike.
5. **Readable barrier:** an animated ForceField reads as "you can't pass". Keep it one colour family per map and don't let it bloom (owner: no blinding glow). Atmosphere haze helps fade the far barrier walls.
6. **Out-of-bounds safety net:** a server check that teleports any fighter beyond the escape limit back to the nearest spawn already exists for Kahndaq. Every map needs one, including Watchtower's high deck (radius 210 at Y 1800), where falling off would otherwise drop you into the void.
7. **Geometry under the barrier:** the ground mesh and terrain must continue under and beyond it. A gap at the foot of the wall shows void.

## Failure checklist
- [ ] A visible void, gap or unlit edge behind the barrier from any roof.
- [ ] A barrier wall closer than 10 studs to fight space.
- [ ] A barrier that blooms or flickers brightly.
- [ ] No escape-limit check on a map.
- [ ] The barrier ceiling missing over part of the map (flyers escape).
- [ ] Knockback into the barrier that clips through or launches oddly.

## Sources (what was read)
- SmashWiki, [Blast line](https://www.ssbwiki.com/Blast_line) and [Stage legality](https://www.ssbwiki.com/Stage_legality): read the walk-off and wall ban reasoning. Fan wiki, a lead.
- Roblox, [Stream in immersion (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/stream-in-immersion): blocking geometry, winding path.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Maps section), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [Watchtower](../../SMASH%20Maps/Watchtower.md), [Energy barrier walls and ceiling as one readable boundary](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Energy%20barrier%20walls%20and%20ceiling%20as%20one%20readable%20boundary.md).

## Evidence limits
- The barrier distance figures for Metropolis and Watchtower weren't re-measured. The 10-stud buffer is a proposal.

## Next exercise
From every roof and the Watchtower deck edge, take a 360-degree set of screenshots in Studio. Flag any frame showing void, the skybox seam, or a barrier gap.

Related: [07 Verticality and floor planes](07%20Verticality%20and%20floor%20planes.md) · [52 Streaming versus Persistent](52%20Streaming%20versus%20Persistent%20under%20the%20complete-world%20rule.md) · [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [INDEX](INDEX.md)
