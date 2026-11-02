---
title: Valorant readability pipeline
tags: [maps, readability, pipeline, art-direction, competitive, research, track-n]
date: 2026-10-25
---
# Valorant readability pipeline

## Purpose
Borrow the process a competitive studio uses to stop environment art from damaging gameplay, and map each step onto SMASH's Blender, Figma and Studio workflow.

## Mechanism (own words)
Riot's post on the art of VALORANT map environments (by an environment artist on the team) describes this pipeline:
1. **Concept:** the leads and concept artists set a "blue-sky" look and story, then concept specific callout locations against the greybox.
2. **Greybox:** level designers build and playtest it for months before art starts.
3. **Art blockout:** simple architectural shapes, because the layout can still change. Artists often export greybox meshes and model over them so walls and edges match, especially in high-traffic areas.
4. **Art production:** textures, paint, shaders and detail, with **weekly playtests** to check feel, bugs, collision and areas that look too busy or compete with agents.

Readability rules from the post:
- Neighbouring materials stay close in value; avoid excess contrast and darkness.
- Interiors are not too dark, so characters read.
- Gameplay clarity beats artistic goals.
- Most detail sits above player height.
- Lighting brightens dark areas and spotlights important spots (plant sites, common peeks).
- Callouts are short and colour-coded.
- Rich storytelling goes outside the playable space.

Production details:
- Buildings use tiling textures and trim sheets; key props get custom textures.
- Instancing (many identical props rendered as one) and data on texture memory and draw calls drive optimisation.

A contract artist who worked on two maps describes building art with almost no deviation from the blockout, to protect competitive integrity. That's a portfolio page, so treat it as a lead.

## Application to Smash Universe
| Valorant step | SMASH equivalent (proposal) |
|---|---|
| Months of greybox playtests | At least 2 blockout playtests with bots and humans ([18](18%20Greybox%20playtest%20protocol.md)) before Blender detail |
| Model over exported greybox | Export the Studio blockout as FBX or OBJ into Blender. Builders snap walls to it, and `truth.json` keeps sizes honest |
| Weekly art playtests | After each builder delivery, a short in-game fight capture, not just stills |
| Detail above head height | Facade ornament, signs and deco trims above 8 studs. Keep 0 to 8 studs simple and collision-honest |
| Interiors not too dark | Gotham alleys and the Batcave meet the value bands ([33](33%20Value%20structure%20fighter%20versus%20background.md)) |
| Lights on key spots | Pockets and spawn porches get motivated light boosts ([36](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md)) |
| Storytelling outside play space | Skyline ads, distant Bat-Signal, Kahndaq pyramids: rich detail past the barrier |
| Tiling + trim sheets | Shared trim SurfaceAppearances across building kits ([47](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md)) |
| Instancing | One MeshId per repeated prop ([51](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md)) |

## Failure checklist
- [ ] Art built before the layout passed playtests.
- [ ] Art geometry drifting from the blockout: walls moved, lanes narrowed.
- [ ] Ornament at fighter height that snags or adds noise.
- [ ] Dark interiors where agents, here heroes, disappear.
- [ ] Storytelling props cluttering the fight band instead of the backdrop.

## Sources (what was read)
- Riot Games, [The Art of VALORANT Map Environments](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/): read via a summary fetch. Official developer source.
- Lead: [perilinear ArtStation, Fracture environment art](https://perilinear.artstation.com/projects/XgJYEY), contractor statement seen only in search results.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (Blender builder pipeline, truth.json).

## Evidence limits
- The source covers a competitive shooter. SMASH is a casual brawler, so the strictness can be relaxed for FFA, but the readability rules still hold.

## Next exercise
For one Metropolis quadrant, mark the 0 to 8 stud band in screenshots and list every ornament or prop that adds noise or snags in it.

Related: [17 Layout process](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [33 Value structure](33%20Value%20structure%20fighter%20versus%20background.md) · [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [INDEX](INDEX.md)
