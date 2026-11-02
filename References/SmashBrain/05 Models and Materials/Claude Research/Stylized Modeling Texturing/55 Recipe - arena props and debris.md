---
title: Recipe - arena props and debris
tags: [research, claude-campaign, track-o, recipe, environment, props, debris]
date: 2026-10-25
---
# Recipe - arena props and debris

## Purpose
Build arena props (crates, barrels, lamps, pots, jars, carpets, coins, rubble) that look sculpted and storytelling-rich, cost little, and don't interfere with combat movement.

## Mechanism
Roblox's curriculum: props carry storytelling and context; include enough geometry to recognise a prop from its silhouette and no more; reuse the kit's trim sheet for cohesion; distinctive marks become noticeable when a prop repeats; pivots go where the prop is placed (floor props at the bottom, wall props at the back). Shedu (80.lv) adds production habits: geometry only where it changes the silhouette, hidden faces removed, decimate complex shapes, triangulate for engines, check normals, scale, origins and non-manifold geometry.

Owner direction for Kahndaq (2026-10-11): props must be smooth and sculpted, never faceted (jars, pots, statues, fabric, coins, jewellery, rocks); visible carpets, rags, coins and jewellery on the ground; everything properly positioned and reviewed in Studio; fire is animated (non-mesh VFX).

## Application to Smash Universe
**Kit approach**: 3 to 5 variants per prop type, reused and rotated, recoloured with `Color` or TintMask. All variants share one trim or palette texture.

| Prop | Build | Tris | Collision |
|---|---|---|---|
| Clay jar / pot | `lathe()` profile, 32 segments, lip bevel, smooth | 400 to 1,200 | Hull (or none if decorative) |
| Crate | Beveled box with plank trim from the trim sheet | 100 to 400 | Box |
| Barrel | Lathe staves profile, 24 to 32 segments, two hoop rings | 400 to 900 | Hull |
| Lamp / brazier | Lathe + bowl; flame is VFX | 600 to 1,500 | Hull |
| Carpet / rag | Subdivided plane with gentle displacement, solidify 0.02, smooth | 100 to 400 | None |
| Coin pile | One 16-segment coin reused in a small scattered cluster mesh | 300 to 1,000 per cluster | None |
| Rubble chunk | Sculpted or displaced, decimated, smooth shading | 200 to 800 | Hull |
| Statue (small) | Sculpt, decimate; or composed primitives | 2,000 to 6,000 | Hull |

**Gameplay rules**
- Non-collidable clutter (CanCollide, CanQuery off) where players fight; clutter must never snag knockback.
- Keep large props off key lanes; Track N/G cover arena layout.
- Destructibles (if any) need pre-split pieces; not covered here.

**Texture**: arena trim sheet or palette atlas; hand-painted light baked softly into unique props only if they're focal.

## Failure checklist
- [ ] Faceted jars or rocks (owner rejection pattern).
- [ ] Each clutter piece imported as a unique asset.
- [ ] Clutter collidable in combat space.
- [ ] Repeated distinctive marks (same crack on every jar).
- [ ] Flame meshes.
- [ ] Props floating or sunk (not positioned and reviewed in Studio).

## Sources
- [official] Roblox, Develop polished assets (design props), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets. Read.
- [official] Roblox, Assemble an asset library (CanCollide, CastShadow, fidelity settings), https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library. Read.
- [lead] 80.lv, Shedu Toro & Spirits, https://80.lv/articles/toro-spirits-making-a-hand-painted-prop-in-blender-and-3d-coat. Read via fetch.
- [vault] Owner preferences 2026-10-11 (Kahndaq notes). Read.

## Evidence limits
Triangle ranges are proposals; existing Kahndaq props (`Blender/Kahndaq195`, `Kahndaq196`) were not measured.

## Next exercise
Sum the triangle counts in Kahndaq196's manifest per prop type and compare with this table.

Related: [Track O index](INDEX.md) · [CollisionFidelity decision guide](02%20CollisionFidelity%20decision%20guide.md) · [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md) · [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md)
