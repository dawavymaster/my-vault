---
title: Transparency overdraw and foliage
tags: [roblox, performance, transparency, overdraw, foliage, research, track-n]
date: 2026-10-25
---
# Transparency overdraw and foliage

## Purpose
Avoid the hidden GPU cost of layered semi-transparent surfaces (glass, foliage cards, banners, haze cards, window panes, ForceField barriers) in SMASH maps. This matters most in fights where VFX particles already layer transparency on top.

## Mechanism (own words)
- **What overdraw is.** When several semi-transparent objects overlap on screen, the engine draws the same pixels several times. That's **high transparency overdraw**, and it costs a lot.
- **Roblox's example.** In the laser-tag tutorial, a planter's overlapping leaves cause hundreds of thousands of overdrawn pixels. The fix is to review where transparent objects stack, especially over large screen areas.
- **Design rule.** Roblox's performance guide says to avoid Transparency values other than 0 (visible) and 1 (invisible) where possible, and to take particular care with partial transparency.
- **Double cost.** `DoubleSided` (for leaf cards) renders both faces, which doubles cost. Use it only where needed.
- **Particles don't batch.** Particles are transparency-heavy too and don't batch well. Changing emitter properties at runtime hurts a lot.

## Application to Smash Universe
SMASH-specific transparency sources:
- ForceField energy barrier walls and ceiling (owner rule).
- Metropolis glass curtain walls.
- Gotham rain particles and steam.
- Kahndaq dust and souk shade cloth.
- Batcave mist.
- Hero VFX (non-mesh particles, beams, trails): the biggest and most important layer.

**Budget rule (proposal):** the environment should spend at most **2 overlapping transparent layers** over any large area of the gameplay view. That leaves the remaining headroom for hero VFX, which must win.

| Element | Rule |
|---|---|
| Energy barrier | One wall layer. Make sure the camera never looks through two barrier walls at once (corners) over large screen areas. Keep the ceiling barrier high so it's a thin strip at the top of the view, not a full-screen layer |
| Glass facades | Opaque, reflective glass material (low roughness, Transparency 0) instead of see-through panes. See-through only at street-level shopfronts |
| Foliage | Opaque cutout textures where possible. Avoid stacking more than 2 leaf cards deep in camera views of fight pockets. Edge foliage CastShadow off ([54](54%20Part%20settings%20collision%20fidelity%20and%20query%20flags.md)) |
| Rain (Gotham) | A modest number of large streak particles near the camera rather than dense rain everywhere. Ideally one emitter attached to the camera region (client-side) instead of map-wide emitters |
| Steam, mist, haze cards | Prefer Atmosphere for distance haze (it costs no particle overdraw). Use particle mist only in small, specific spots below head height |
| Banners and cloth | Opaque |

**Interaction with VFX:** track D's readability hierarchy puts hero telegraphs first. A Gotham alley full of steam and rain plus a G ultimate's particles can hit both a performance and a readability failure. Test the worst case: 6 fighters with ultimates in the densest pocket.

## Failure checklist
- [ ] See-through glass on whole skyscrapers.
- [ ] The camera looking through two barrier walls or barrier plus ceiling across most of the screen.
- [ ] Dense map-wide rain or dust emitters.
- [ ] Foliage cards stacked 3+ deep in the camera's view of a fight.
- [ ] Partial transparency used for decoration that could be opaque.
- [ ] Worst-case fight never tested in the densest pocket.

## Sources (what was read)
- Roblox, [Optimize your experience](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience): the delete layered transparencies section.
- Roblox, [Design for performance](https://create.roblox.com/docs/performance-optimization/design): the transparency rule.
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): high transparency overdraw, particles.
- Roblox, [Assemble an asset library](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library): DoubleSided.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (barrier), track F [VFX readability hierarchy](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/36%20VFX%20readability%20hierarchy.md).

## Evidence limits
- The 2-layer budget is a proposal.
- Overdraw wasn't measured; Roblox doesn't expose an overdraw counter in the docs read. Use frame time comparisons instead.

## Next exercise
In a test copy, MicroProfile frame time in a Gotham alley with rain on vs off and with 6 ultimate VFX playing. Record the difference.

Related: [56 Shadow and light budgets](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [10 Edges boundaries](10%20Edges%20boundaries%20and%20out-of-bounds.md) · [INDEX](INDEX.md)
