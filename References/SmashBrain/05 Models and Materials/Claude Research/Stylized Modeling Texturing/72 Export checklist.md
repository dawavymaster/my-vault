---
title: Export checklist
tags: [research, claude-campaign, track-o, checklist, export, blender, roblox, deliverable]
date: 2026-10-25
---
# Export checklist

## Purpose
The single READ-DO checklist for taking any SMASH asset from Blender to Studio. Each line links to the note that explains it. Use it on every export; tick lines in the job's REPORT.md.

## Mechanism
Checklists work when they are short, ordered by when the step happens, and cover failures that actually occurred (Track F's [Checklist design](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/28%20Checklist%20design.md)). This one is built from the vault's recorded failures (100x scale, 180° yaw, missing faces, faceted props, moderation warning, duplicate textures) plus Roblox's and Blender's documented requirements.

## Application to Smash Universe
**A. Before modelling**
- [ ] Owner rules for the hero read; version chosen and recorded ([61](61%20Choosing%20which%20version%20of%20a%20design%20to%20match.md)).
- [ ] Reference packet and ratio table made ([58](58%20Reference-matching%20protocol%20for%20props.md)).
- [ ] R6 proxy and 1-stud cube in the scene ([15](15%20Units%20scale%20and%20stud%20anchors.md)).
- [ ] Budget for the asset class written down ([26](26%20Triangle%20budgets%20by%20asset%20class.md)).

**B. Geometry**
- [ ] Silhouette renders passed review before detail ([19](19%20Silhouette-first%20blocking.md)).
- [ ] Curves read round: 24+ segments on silhouette curves, smooth shading ([25](25%20Segment%20counts%20and%20curvature%20budget.md)).
- [ ] Hard edges beveled; smooth by angle; weighted normals applied ([22](22%20Bevels%20for%20stylised%20hard%20surface.md), [23](23%20Weighted%20and%20hardened%20normals.md)).
- [ ] Watertight; no single sheets; normals outside; merged by distance; non-manifold check empty ([18](18%20Watertight%20meshes%20and%20backface%20culling.md)).
- [ ] Scale and rotation applied; no negative scale ([15](15%20Units%20scale%20and%20stud%20anchors.md)).
- [ ] Origin at the asset-type pivot ([16](16%20Pivots%20and%20origins%20by%20asset%20type.md)).
- [ ] One material per object; objects split only by material or motion ([07](07%20Draw%20calls%20and%20batching%20for%20props.md)).
- [ ] Names carry the job prefix and match the code and previous exports ([11](11%20Reimport%20and%20stable%20mesh%20names.md)).

**C. UV and texture**
- [ ] One UV map, inside 0 to 1, padding per size ([30](30%20UV%20unwrapping%20for%20stylised%20props.md), [32](32%20Edge%20padding%20and%20mip%20bleeding.md)).
- [ ] Texel density matches neighbours; map 1024 or smaller unless justified ([31](31%20Texel%20density%20for%20Roblox.md)).
- [ ] Value check in greyscale passed; no pure black or white; saturation focused ([35](35%20Value%20structure%20for%20props%20and%20weapons.md), [36](36%20Colour%20palettes%20and%20saturation%20control.md)).
- [ ] Normal maps OpenGL and Non-Color; flat is 127/127/255 ([41](41%20Normal%20maps%20on%20Roblox.md)).
- [ ] Every embedded image reviewed at 100%: no text, letters, numbers, logos, checkers or references ([44](44%20Moderation-safe%20texturing.md)).
- [ ] Map files named with reimport suffixes (`_Color`, `_Rough`, `_Normal`, `_Metal`, `_Emissive`).

**D. Validate and export**
- [ ] Validation script passes ([69](69%20Automated%20asset%20validation%20script.md)).
- [ ] Previews with backface culling: front, side, 3/4, gameplay camera, greyscale ([74](74%20Stylised%20asset%20review%20rubric.md)).
- [ ] Export with the canonical settings recorded in the manifest ([13](13%20FBX%20export%20settings%20reconciled.md)); until the axis test is run, use the job family's existing settings and its matching yaw.
- [ ] Manifest and truth.json written: sizes, pivots, materials, Roblox properties ([70](70%20Batch%20export%20with%20manifest.md)).

**E. Studio (only when the owner's session allows)**
- [ ] Edit mode, not playtesting; importer preset as recorded ([10](10%20Studio%203D%20Importer%20settings.md)).
- [ ] truth.json sizes applied; per-MeshPart yaw applied about each part's own centre; asymmetric witness checked from the front ([14](14%20Axis%20and%20yaw%20test%20matrix.md), F 32).
- [ ] CollisionFidelity, CanCollide/CanQuery, RenderFidelity, CastShadow set per asset type ([02](02%20CollisionFidelity%20decision%20guide.md), [03](03%20RenderFidelity%20DoubleSided%20and%20CastShadow.md)).
- [ ] Shared textures reused by ID; importer TextureID duplicates removed ([06](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md)).
- [ ] Studio capture in the target arena lighting, compared side by side with the reference.
- [ ] Never save or publish; remind the owner to Ctrl+S and Publish (vault rule).

**F. Record**
- [ ] Hero/map note updated; dated line in History/Timeline.md; unverified items in History/Open issues.md.

## Failure checklist
- [ ] Checklist skimmed instead of ticked.
- [ ] Lines skipped because "it's a small prop".
- [ ] Studio lines claimed done without a Studio capture.

## Sources
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md, 13 Tools and Plugins/Production Guides/Importing into Studio.md, 99 Vault Administration/Rules/INDEX.md, project CLAUDE.md (recording rules). Read.
- Roblox, Blender and Polycount sources as cited in each linked note.

## Evidence limits
The checklist itself hasn't been used on a job yet; expect to trim or reorder after the first two uses.

## Next exercise
Use it on the next prop export and note which lines caught something and which were noise.

Related: [Track O index](INDEX.md) · [Claude prompt pack for Blender modelling via MCP](73%20Claude%20prompt%20pack%20for%20Blender%20modelling%20via%20MCP.md) · [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md) · [Import and orientation sanity checks](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/32%20Import%20and%20orientation%20sanity%20checks.md)
