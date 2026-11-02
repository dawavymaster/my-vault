---
title: Recipe - 3D emblem plates
tags: [research, claude-campaign, track-o, recipe, emblem, skins, moderation]
date: 2026-10-25
---
# Recipe - 3D emblem plates

## Purpose
Turn hero emblems (Superman's S-shield, the bat, the lantern symbol, Wonder Woman's W, Cap's star) into clean 3D plates, because the project's contracts forbid letters and logos in textures.

## Mechanism
The Skins327 and Absolute326 contracts state that the S, the W and the bat symbol must be 3D mesh pieces on the chest, not printed. Track E gives sizing: emblem plates up to about 70% of torso front width, under 0.08 stud thick, slight bevel ([What earns a 3D piece](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/18%20What%20earns%20a%203D%20piece.md)). Track E 19 covers the rule itself; this note covers the build.

An emblem plate has three parts: a **backing shape** (the shield, diamond, oval or circle), the **symbol** (the letter-like or animal shape) as a raised inlay, and an optional **rim**. Raised geometry lets each colour be its own surface with real edge light; the alternative is one plate with a palette atlas.

## Application to Smash Universe
**Build steps**
1. Trace the emblem outline from the owner's reference as a 2D curve (Blender Bezier curve, or point lists for `outline_extrude()`). Simplify to the essential shape; small serifs and hairlines vanish on a 2-stud torso.
2. Backing: extrude 0.03 to 0.05 stud; bevel 0.008 to 0.012 stud, 1 to 2 segments.
3. Symbol: boolean-free approach: extrude the symbol outline separately 0.015 to 0.025 stud and sit it on the backing (or inset the backing faces and extrude). Avoid booleans that create n-gons and slivers; if booleans are used, clean up and triangulate.
4. Curvature: R6 torso front is flat, so plates can be flat; on curved pieces (shield dish), conform with a Shrinkwrap modifier before applying.
5. Combine as one mesh with a palette atlas (backing colour, symbol colour, rim colour) to save draw calls, or keep two meshes if code recolours the symbol per skin.
6. Origin at the torso-front centre offset recorded in the manifest.
7. Budget 200 to 1,200 tris depending on curve complexity; curves at 24+ segments where they form outlines.

**Checks**
- Readability at 64 px tall character capture: the symbol must be recognisable.
- Front view only shows the emblem the right way round (mirror check; letter-like shapes reveal mirroring immediately).
- No texture contains the letter shape; the texture is flat colour cells only.

## Failure checklist
- [ ] Emblem printed in the Shirt template or a texture.
- [ ] Mirrored symbol (S reversed) after import.
- [ ] Thicker than about 0.08 stud (reads as armour).
- [ ] Hairline details that alias at distance.
- [ ] Boolean leftovers (n-gons, slivers) shading badly.

## Sources
- [vault] Blender/Skins327/CONTRACT.md and Absolute326 contract reference in E 18 (emblems as 3D pieces). Read.
- [vault] E 18 What earns a 3D piece (sizes); E 19 Emblems symbols and the no-text rule. Read E 18; E 19 index entry.
- [vault] 99 Vault Administration/Rules/INDEX.md (moderation). Read.

## Evidence limits
Thickness values come from Track E's estimates, which that note marks as unmeasured against the approved lantern models.

## Next exercise
Measure an approved lantern skin's emblem plate (Skin089 WhiteLanternSuperman) in a read-only Studio pass and replace the estimates here and in E 18.

Related: [Track O index](INDEX.md) · [Emblems symbols and the no-text rule](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/19%20Emblems%20symbols%20and%20the%20no-text%20rule.md) · [Moderation-safe texturing](44%20Moderation-safe%20texturing.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md)
