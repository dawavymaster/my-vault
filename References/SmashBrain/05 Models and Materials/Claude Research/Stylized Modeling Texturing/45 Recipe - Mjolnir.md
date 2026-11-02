---
title: Recipe - Mjolnir
tags: [research, claude-campaign, track-o, recipe, weapon, thor, blender]
date: 2026-10-25
---
# Recipe - Mjolnir

## Purpose
A complete, ordered build recipe for a stylised Mjolnir (or any Thor-skin hammer variant) as a Roblox MeshPart set, from reference to export.

## Mechanism
Mjolnir is a short-handled war hammer: a rectangular head (often with tapered or beveled faces and carved knotwork or Celtic patterns depending on the version), a short cylindrical handle wrapped in leather, a pommel and a wrist strap loop. Its identity read is the heavy brick head over a stubby handle. The recipe follows the general order: reference, blockout, silhouette pass, secondary forms, bevels, UV, texture, validate, export.

The current base costume keeps its existing hammer (MjolnirHeld133); OG Thor reuses it (Skins327 `OGThor/src/build.py`). A new hammer is needed only when the owner asks for a version-specific one (classic comics, film, a skin), so the first step is checking which version is wanted ([Choosing which version of a design to match](61%20Choosing%20which%20version%20of%20a%20design%20to%20match.md)).

## Application to Smash Universe
**1. Reference packet**: front, side and top images of the chosen version; note head length L, head height H, head depth D, handle length, handle diameter, pommel size, strap length. Convert to ratios against head length ([Proportion ratio checks](60%20Proportion%20ratio%20checks.md)).

**2. Blockout (primitives, R6 proxy present)**:
- Head: box L x H x D. Start L about 1.1 to 1.3 studs if the reference has no other cue ([Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md)).
- Handle: cylinder, 12 sides for now, length from ratio, diameter about 0.3 stud.
- Pommel: short cylinder or flattened sphere.
- Strap: a torus segment or bent tube.
- Origin at grip centre; +Y along the handle toward the head ([Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md)).
- Silhouette renders (front, side, 3/4, gameplay camera, 64 px test).

**3. Secondary forms**: face taper or inset panels (inset faces 0.05 to 0.08 stud), side bosses, handle collar, grip wrap (a spiral band via `tube()` along a helix, or stacked slightly offset rings).

**4. Finish**: handle and pommel to 24 segments (owner rule); bevel the head (about 3% of H, 2 segments, angle-limited); smooth by angle 35°; weighted normals; apply.

**5. Budget**: target 1,500 tris, max 4,000. Split into objects only by material: `TH_Mjolnir_Head` (metal), `TH_Mjolnir_Grip` (leather), `TH_Mjolnir_Strap` (leather). Or one mesh with a palette or painted atlas.

**6. UV and texture**: unwrap; straighten head faces; stack mirrored halves of the head; 512 map. Value plan: head light-mid, bosses mid, grip dark, strap mid-dark. Hybrid texture: AO and soft light-map composite, painted edge highlights on the head rims, roughness map with polished edges ([Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md), [Roughness and metalness for stylised metal](42%20Roughness%20and%20metalness%20for%20stylised%20metal.md)). Knotwork either painted or as a normal map; never letters or runes that read as text (moderation).

**7. Validate and export**: run the validation script, render front/side/3/4/gameplay with backface culling, export with the canonical settings, write the manifest. Lightning is non-mesh VFX, not part of the model.

## Failure checklist
- [ ] Head too small for R6, reads as a mallet.
- [ ] Handle under 24 segments, faceted.
- [ ] Pivot at head centre.
- [ ] Runes that look like letters.
- [ ] Lightning modelled as mesh.
- [ ] Built when the existing base hammer should have been reused.

## Sources
- [vault] Blender/Skins327/OGThor/src/build.py (Mjolnir retained from base costume). Read lines 1 to 3 and 101.
- [vault] Owner preferences (smooth rule 2026-10-11; non-mesh VFX 2026-10-17; no text in textures). Read.
- Method sources are those cited in the linked notes (Roblox specs, Blender manual, Valve guides, Polycount).

## Evidence limits
No Mjolnir was built for this note. Proportions must come from the chosen reference; the starting sizes are placeholders.

## Next exercise
Build the blockout and silhouette renders only, and compare with the existing MjolnirHeld133 captured from Studio.

Related: [Track O index](INDEX.md) · [Silhouette-first blocking](19%20Silhouette-first%20blocking.md) · [Recipe - swords and blades](48%20Recipe%20-%20swords%20and%20blades.md) · [Claude prompt pack for Blender modelling via MCP](73%20Claude%20prompt%20pack%20for%20Blender%20modelling%20via%20MCP.md)
