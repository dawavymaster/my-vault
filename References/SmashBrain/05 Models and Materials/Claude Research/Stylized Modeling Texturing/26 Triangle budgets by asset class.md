---
title: Triangle budgets by asset class
tags: [research, claude-campaign, track-o, budgets, triangles, performance]
date: 2026-10-25
---
# Triangle budgets by asset class

## Purpose
Concrete triangle and texture budgets per SMASH asset type, derived from platform limits and a scene budget, so helpers stop guessing.

## Mechanism
Budgets work top-down. Roblox suggests choosing a baseline device and staying under its measured limits; its own illustration used 1,000 draw calls and 1,000,000 triangles. A 2024 community guide recommends about 500,000 triangles and 500 draw calls in view for wide phone support, and split its map into a fixed environment share and a dynamic share for characters and effects.

Polycount's advice is to ask the lead for the number, count triangles not polygons, and remember vertex splits; its historical tables show game models ranging from 2 triangles for a billboard to 40,000+ for complex characters.

A worked SMASH scene budget (proposal): 500k triangles in view.
- Arena (fixed): 250k to 300k.
- 12 players: R6 bodies are cheap; skins plus weapons at up to about 6k each = 72k.
- Cutscene props and lobby crowds: replace arena share when active.
- Effects are non-mesh (particles, beams), which cost draw calls more than triangles.

## Application to Smash Universe
| Asset class | Tris (target / max) | Texture | Notes |
|---|---|---|---|
| Held hero weapon (Mjolnir, shield, sword) | 1,500 / 4,000 | 512 (1024 if shown in cutscene close-up) | Seen close in cutscenes |
| Small gadget (batarang, ring, grapple) | 300 / 1,500 | 256 or palette atlas | |
| Skin piece (belt, cuff, emblem plate, boot top) | 200 to 1,500 / 4,000 | Flat colour, 256, or shared palette | Lantern method: few, thin |
| Whole skin's 3D pieces combined | 2,000 to 6,000 | | Per player |
| Rigid cape | 500 / 2,000 | 512 | Thickness, not double-sided |
| Helmet or cowl piece | 1,000 / 4,000 | 512 | |
| Arena clutter (coin, rag, pot) | 50 to 600 / 1,500 | Shared atlas or trim | Reused many times |
| Arena prop (crate, barrel, lamp) | 300 to 2,000 / 4,000 | Trim sheet or 512 | |
| Modular wall/floor piece | 200 to 2,000 / 5,000 | Trim sheet + tiling | |
| Hero landmark (statue, monument) | 5,000 to 15,000 / 20,000 | 1024 | Split by material if needed |
| Cutscene-only set piece | up to 10,000 per mesh / 20,000 | 1024 | Short life, still loads |
| Skybox or backdrop meshes | 500 to 3,000 | 512 | RenderFidelity Performance |

House cap stays at 10k per object, 20k for landmarks ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)); platform cap 20k per mesh; accessories 4k ([Roblox mesh and texture limits](01%20Roblox%20mesh%20and%20texture%20limits.md)).

Owner override: the smoothness rule wins over the low end of any band. If a curved prop needs more triangles to look smooth, take them from the target band up to the max.

## Failure checklist
- [ ] A clutter item at hero-weapon budget.
- [ ] A hero weapon at clutter budget, looking faceted.
- [ ] No per-player total checked for a skin.
- [ ] Budgets measured in Blender faces.
- [ ] Arena total never summed.

## Sources
- [official] Roblox, Design for performance, https://create.roblox.com/docs/performance-optimization/design. Read: baseline device method and example numbers.
- [lead] DevForum, Real World Building and Scripting Optimization, https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146. Read via fetch summary: 500k / 500 budget and fixed/dynamic split.
- [community wiki] Polycount, Polygon Count, http://wiki.polycount.com/wiki/Polygon_Count. Read in full.
- [official] Roblox, General mesh and accessory specifications (20k, 4k). Read.

## Evidence limits
All class numbers are proposals derived from the scene budget; none is measured from SMASH arenas or approved by the owner.

## Next exercise
Sum the triangles of one existing arena (from its Blender manifest) and compare with the 250k to 300k share.

Related: [Track O index](INDEX.md) · [Roblox mesh and texture limits](01%20Roblox%20mesh%20and%20texture%20limits.md) · [Segment counts and curvature budget](25%20Segment%20counts%20and%20curvature%20budget.md) · [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md)
