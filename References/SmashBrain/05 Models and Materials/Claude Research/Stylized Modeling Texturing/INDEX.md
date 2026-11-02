---
title: Track O - Stylised low-poly modelling and texturing for Roblox
tags: [index, research, claude-campaign, track-o, modeling, texturing, blender]
date: 2026-10-25
---
# Track O: Stylised low-poly modelling and texturing for Roblox

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). 74 notes on building props, weapons, costume pieces and arena assets for Smash Universe in Blender and getting them into Roblox correctly. Every note has a purpose, mechanism, SMASH application, failure checklist, sources with what was read, evidence limits and a next exercise.

Evidence states: Roblox Creator Docs and Blender manual/API pages were read in full (official). Valve's two Dota 2 workshop guides were read in full (official studio guidance). Polycount wiki pages were read (community wiki). Blizzard, Riot and Epic material came through secondary articles and summaries. 80.lv interviews are individual artists' accounts (leads). No asset was built or imported for this track; all scripts are drafts except one small Pillow composite test.

**Start here**: [Export checklist](72%20Export%20checklist.md) · [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md) · [Claude prompt pack for Blender modelling via MCP](73%20Claude%20prompt%20pack%20for%20Blender%20modelling%20via%20MCP.md) · [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md)

**Key findings**
- Roblox's documented per-mesh cap is now 20,000 triangles (accessories 4,000); SMASH's 10k is a house budget, worth keeping.
- The vault's export rule, `props_lib.export()` and Roblox's docs disagree on FBX settings; across 169 export calls the team uses -Z forward and mostly Face smoothing, with a mix of space-transform settings. The [axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md) can settle the 100x and 180° import corrections in one session.
- Studio's Reimport updates meshes in place by name and keeps fidelity settings; SMASH doesn't use it yet.
- Valve's guides give a concrete, scriptable hand-painted pipeline (AO plus clamped point-light bake in soft light) and the clearest readability rules found.
- The OG Cap heater shield ships as about seven MeshParts; a palette atlas could make it one or two.

## Roblox technical contract
- [Roblox mesh and texture limits](01%20Roblox%20mesh%20and%20texture%20limits.md): before any job; official caps versus house budgets.
- [CollisionFidelity decision guide](02%20CollisionFidelity%20decision%20guide.md): when setting collision on imported meshes.
- [RenderFidelity, DoubleSided and CastShadow](03%20RenderFidelity%20DoubleSided%20and%20CastShadow.md): when setting render properties.
- [SurfaceAppearance maps and alpha modes](04%20SurfaceAppearance%20maps%20and%20alpha%20modes.md): when using PBR maps, tinting or transparency.
- [TextureID, SurfaceAppearance or MaterialVariant](05%20TextureID%20SurfaceAppearance%20or%20MaterialVariant.md): when choosing how to colour a mesh.
- [Texture streaming, memory and duplicate asset IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md): when reusing or re-importing assets.
- [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md): when deciding to split or merge meshes.
- [Rigid accessory specs for skin pieces](08%20Rigid%20accessory%20specs%20for%20skin%20pieces.md): when sizing worn pieces.
- [Layered clothing and cages on an R6 game](09%20Layered%20clothing%20and%20cages%20on%20an%20R6%20game.md): before proposing layered clothing.
- [Studio 3D Importer settings](10%20Studio%203D%20Importer%20settings.md): when importing.
- [Reimport and stable mesh names](11%20Reimport%20and%20stable%20mesh%20names.md): when updating an imported asset.
- [glTF as an FBX alternative](12%20glTF%20as%20an%20FBX%20alternative.md): when questioning the FBX path.

## Blender export and orientation
- [FBX export settings reconciled](13%20FBX%20export%20settings%20reconciled.md): before changing export settings.
- [Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md): to run the decisive orientation experiment.
- [Units, scale and stud anchors](15%20Units%20scale%20and%20stud%20anchors.md): when setting up a scene.
- [Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md): before export.
- [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md): when shading looks wrong in Studio.
- [Watertight meshes and backface culling](18%20Watertight%20meshes%20and%20backface%20culling.md): when faces vanish.

## Modelling craft
- [Silhouette-first blocking](19%20Silhouette-first%20blocking.md): at the start of every model.
- [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md): when designing a hero's gear.
- [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md): when sizing held props.
- [Bevels for stylised hard surface](22%20Bevels%20for%20stylised%20hard%20surface.md): when finishing hard edges.
- [Weighted and hardened normals](23%20Weighted%20and%20hardened%20normals.md): when large faces shade unevenly.
- [Topology for static MeshParts](24%20Topology%20for%20static%20MeshParts.md): when cleaning a mesh.
- [Segment counts and curvature budget](25%20Segment%20counts%20and%20curvature%20budget.md): when curves facet or budgets overflow.
- [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md): when setting a budget.
- [Symmetry and mirroring workflow](27%20Symmetry%20and%20mirroring%20workflow.md): when modelling symmetric props.
- [Reusable part libraries and kitbashing](28%20Reusable%20part%20libraries%20and%20kitbashing.md): when writing or reusing helpers.
- [LOD and decimation on Roblox](29%20LOD%20and%20decimation%20on%20Roblox.md): when reducing sculpted or generated meshes.

## Texturing
- [UV unwrapping for stylised props](30%20UV%20unwrapping%20for%20stylised%20props.md): when unwrapping.
- [Texel density for Roblox](31%20Texel%20density%20for%20Roblox.md): when picking texture sizes.
- [Edge padding and mip bleeding](32%20Edge%20padding%20and%20mip%20bleeding.md): when seams show at distance.
- [Hand-painted versus PBR on Roblox](33%20Hand-painted%20versus%20PBR%20on%20Roblox.md): when choosing a texture approach.
- [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md): for the hand-painted base.
- [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md): before colouring.
- [Colour palettes and saturation control](36%20Colour%20palettes%20and%20saturation%20control.md): when picking colours.
- [Palette atlas texturing](37%20Palette%20atlas%20texturing.md): for multi-colour props in one mesh.
- [Trim sheets for SMASH maps](38%20Trim%20sheets%20for%20SMASH%20maps.md): for arena architecture.
- [Tileable textures and MaterialVariants](39%20Tileable%20textures%20and%20MaterialVariants.md): for floors, walls and terrain.
- [Normal and AO baking in Blender](40%20Normal%20and%20AO%20baking%20in%20Blender.md): when baking.
- [Normal maps on Roblox](41%20Normal%20maps%20on%20Roblox.md): when a normal map is considered.
- [Roughness and metalness for stylised metal](42%20Roughness%20and%20metalness%20for%20stylised%20metal.md): for metal props.
- [Emissive masks versus Neon](43%20Emissive%20masks%20versus%20Neon.md): for glowing parts.
- [Moderation-safe texturing](44%20Moderation-safe%20texturing.md): before any import.

## Asset recipes
- [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md)
- [Recipe - round vibranium shield](46%20Recipe%20-%20round%20vibranium%20shield.md)
- [Recipe - heater shield](47%20Recipe%20-%20heater%20shield.md)
- [Recipe - swords and blades](48%20Recipe%20-%20swords%20and%20blades.md)
- [Recipe - gadgets and utility gear](49%20Recipe%20-%20gadgets%20and%20utility%20gear.md)
- [Recipe - power rings and lanterns](50%20Recipe%20-%20power%20rings%20and%20lanterns.md)
- [Recipe - 3D emblem plates](51%20Recipe%20-%203D%20emblem%20plates.md)
- [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md)
- [Recipe - helmets, cowls and masks](53%20Recipe%20-%20helmets%20cowls%20and%20masks.md)
- [Recipe - rigid capes](54%20Recipe%20-%20rigid%20capes.md)
- [Recipe - arena props and debris](55%20Recipe%20-%20arena%20props%20and%20debris.md)
- [Recipe - modular building kit](56%20Recipe%20-%20modular%20building%20kit.md)
- [Recipe - landmark statue](57%20Recipe%20-%20landmark%20statue.md)

Read the matching recipe when building that asset type.

## Reference matching
- [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md): the ten-step protocol.
- [Orthographic reference boards in Blender](59%20Orthographic%20reference%20boards%20in%20Blender.md): when setting up reference images.
- [Proportion ratio checks](60%20Proportion%20ratio%20checks.md): to measure the model against the reference.
- [Choosing which version of a design to match](61%20Choosing%20which%20version%20of%20a%20design%20to%20match.md): before gathering references.

## How stylised studios do it
- [Studio lessons - Blizzard and Overwatch](62%20Studio%20lessons%20-%20Blizzard%20and%20Overwatch.md)
- [Studio lessons - Riot Valorant](63%20Studio%20lessons%20-%20Riot%20Valorant.md)
- [Studio lessons - Epic Fortnite](64%20Studio%20lessons%20-%20Epic%20Fortnite.md): thinnest evidence; read the limits.
- [Studio lessons - Arc System Works and outlines](65%20Studio%20lessons%20-%20Arc%20System%20Works%20and%20outlines.md): anime-style 3D and outlines on Roblox.
- [Studio lessons - Valve Dota readability](66%20Studio%20lessons%20-%20Valve%20Dota%20readability.md): the strongest official source.
- [Artist workflow patterns from 80.lv](67%20Artist%20workflow%20patterns%20from%2080.lv.md)

## Automation and Claude
- [Blender Python asset build skeleton](68%20Blender%20Python%20asset%20build%20skeleton.md): when writing a build script.
- [Automated asset validation script](69%20Automated%20asset%20validation%20script.md): the export gate.
- [Batch export with manifest](70%20Batch%20export%20with%20manifest.md): when exporting many assets.
- [Automated bake and composite pipeline](71%20Automated%20bake%20and%20composite%20pipeline.md): scripted hand-painted base.
- [Export checklist](72%20Export%20checklist.md): every export.
- [Claude prompt pack for Blender modelling via MCP](73%20Claude%20prompt%20pack%20for%20Blender%20modelling%20via%20MCP.md): copy-ready prompts.
- [Stylised asset review rubric](74%20Stylised%20asset%20review%20rubric.md): every review.

## Gaps
- No primary Blizzard, Riot or Epic talk was watched; Fortnite evidence is thin. ArtStation Learning pages were not reached (the ArtStation magazine returned 403). Polycount's texel-density, hand-painted and trim-texture pages don't exist (red links).
- Untested: whether Studio keeps custom normals; whether reimport keeps truth sizes and yaw; glTF behaviour; all scripts except the Pillow composite.
- Existing SMASH props (MjolnirHeld133, VibraniumShield116Held, lantern skin pieces) were not measured; several recipes use estimates until they are.

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [E Skins Clothing UI Craft](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md) · [Modeling and reference accuracy](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/INDEX.md) · [Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)
