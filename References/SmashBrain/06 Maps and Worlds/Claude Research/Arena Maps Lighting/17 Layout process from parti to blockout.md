---
title: Layout process from parti to blockout
tags: [maps, layout, blockout, process, research, track-n]
date: 2026-10-25
---
# Layout process from parti to blockout

## Purpose
A step-by-step pipeline for a new SMASH arena (for example a future Themyscira or Hall of Justice battle map). It catches layout problems before Blender detail or Figma art is spent on them.

## Mechanism (own words)
The Level Design Book's layout and blockout chapters lay out this sequence:
1. **Experience goal and pacing:** one sentence on what the player should feel or do, broken into beats.
2. **Parti:** the single core idea or shape of the layout. Sketch 5 to 10 thumbnails in about 30 seconds each, and name the best one.
3. **Bubble diagram:** ovals for areas and lines for connections, to fix proportions and relationships. Draw at least three.
4. **Floor plan:** start big, keep it boxy (about 90 % right angles, aligned to the grid), use two or more line weights, and mark flow, spawns, landmarks and callouts.
5. **Blockout:**
   - Add a ground plane with a light grid texture, a player-scale figure, and walls about 150 to 200 % of figure height.
   - Make doorways at least twice the figure width.
   - Self-playtest with real gravity and speed; flying around the editor doesn't count.
6. **Diverge and iterate.** Most blockouts don't survive their first playtest, and the most common problem is that the space feels too big or too small.

Two Roblox showcases follow the same order:
- The Duvall Drive team began with a 2D layout and story beats, blocked out with terrain and simple parts, and was playtesting within days.
- Valorant's team kept the greybox layout fixed while the art concepts changed, and modelled the art directly over exported greybox meshes so walls and edges line up.

## Application to Smash Universe
**SMASH arena pipeline (proposal, fits the required-tools rule):**

| Step | Tool | Output | Gate |
|---|---|---|---|
| 1 Goal | text | "6-fighter brawl in a Greek cliff temple; ranged duels on the colonnade, melee scrums in the courtyard" | owner nod |
| 2 Parti | quick sketches (Figma or paper) | 5 to 10 thumbnails, one named | pick one |
| 3 Bubbles | Figma | pockets, routes, spawns, landmark tiers | every pocket has 2 or more links (note 08) |
| 4 Plan | Figma | top-down plan at 1 square = 8 studs, callout names | metrics sheet followed (note 03) |
| 5 Blockout | Studio parts in a scratch place, or Blender boxes exported | grey geometry, grid material, spawns, barrier | playtest with bots and 2+ humans |
| 6 Iterate | Studio | 2 to 3 blockout versions | checklist ([70](70%20Map%20review%20checklist.md)) passes |
| 7 Lock layout | — | blockout export + `LAYOUT.md` | owner approval |
| 8 Art | Blender (models), Figma (flat art), Studio (lighting) | models built over the locked blockout | visual acceptance |

**Notes:**
- SMASH map jobs already use `BRIEF.md` and `LAYOUT.md` per job folder (Metro186, Kahndaq196). This pipeline adds the bubble diagram and a playtested, locked blockout before builders start.
- Use a world-aligned grid texture in blockout: a MaterialVariant with a grid ColorMap at StudsPerTile 8. Flat grey loses depth and scale, and detailed textures distract (Level Design Book metrics advice).
- Place an R6 dummy figure every 50 studs or so in the blockout for scale screenshots.
- The required-tools rule (Blender for models, Figma for flat art) applies from step 8. Studio primitives in a scratch place are fine for steps 5 and 6.

## Failure checklist
- [ ] Builders started detailed meshes before a playtested blockout existed.
- [ ] No bubble diagram, and dead ends found after the art pass.
- [ ] Blockout checked only by flying the editor camera.
- [ ] A single parti, with no alternatives considered.
- [ ] The layout changed during the art pass without re-testing.

## Sources (what was read)
- The Level Design Book: [Layout](https://book.leveldesignbook.com/process/layout) (read the process sections and case studies), [Parti](https://book.leveldesignbook.com/process/layout/parti), [Blockout](https://book.leveldesignbook.com/process/blockout) (how-to and common problems).
- Roblox, [Construct the house (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/construct-the-house): 2D layout first, early playtests.
- Riot, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): greybox locked, art modelled over greybox.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (BRIEF/LAYOUT workflow), [Required tools per job](../../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md).

## Evidence limits
- This is a process proposal. Its cost in SMASH session time hasn't been measured.

## Next exercise
Run steps 1 to 4 for a hypothetical Themyscira arena on paper or in Figma, timing each step, before any Studio work.

Related: [18 Greybox playtest protocol](18%20Greybox%20playtest%20protocol.md) · [08 Lanes chokepoints and circulation](08%20Lanes%20chokepoints%20and%20circulation%20in%20FFA.md) · [65 Recipe Themyscira cliff temple](65%20Recipe%20Themyscira%20cliff%20temple.md) · [INDEX](INDEX.md)
