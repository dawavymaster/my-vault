---
title: Art and World Production — Second Pass
date: 2026-10-24
tags: [smash, research, art, world, vfx, audio]
type: research-index
related: [../../Art VFX and Audio/INDEX.md]
implementation_tested: false
---

# Art and World Production — Second Pass

This batch adds **18 production studies and 12,883 body words**, with concrete diagnosis, authored exercises, failure cases and review prompts. Counts exclude this index, source records and validation files. It extends the [first art, VFX and audio pass](../../../../../03%20VFX/Studio%20Practice/Art%20VFX%20and%20Audio/INDEX.md). It is a useful completed batch, not a claim that the whole vault has grown tenfold or that model weights have been trained.

## Find the study by the defect

| Production problem | Study |
|---|---|
| Mesh detail misses the real contact or moving clearance | [01 Topology for contact and moving clearances](01%20Topology%20for%20contact%20and%20moving%20clearances.md) |
| Modifier changes fix one angle and break another | [02 Modifier order as an evidence experiment](02%20Modifier%20order%20as%20an%20evidence%20experiment.md) |
| Bakes show projection leaks, skew or contaminated detail | [03 Bake cages and skew triage](03%20Bake%20cages%20and%20skew%20triage.md) |
| Baked shadow remains after a mechanical assembly moves | [04 Moving assemblies and ambient occlusion](04%20Moving%20assemblies%20and%20ambient%20occlusion.md) |
| Visible openings and physical traversal disagree | [05 Collision silhouettes for fair arenas](05%20Collision%20silhouettes%20for%20fair%20arenas.md) |
| Reduced detail removes character or landmark identity | [06 LOD transitions and retained signatures](06%20LOD%20transitions%20and%20retained%20signatures.md) |
| Modular pieces look good alone but cannot form a reliable set | [07 Modular kits as connection grammars](07%20Modular%20kits%20as%20connection%20grammars.md) |
| Reused architecture repeats exactly the same story | [08 Reuse without repeated stories](08%20Reuse%20without%20repeated%20stories.md) |
| Terrain becomes unrelated decorative color patches | [09 Biome identity and terrain transitions](09%20Biome%20identity%20and%20terrain%20transitions.md) |
| A deliberate held pose looks dead or artificially twitchy | [10 Environment motion around still combatants](10%20Environment%20motion%20around%20still%20combatants.md) |
| Repeated panels and trim textures fail at corners or interfaces | [11 Reusable panels and trim interfaces](11%20Reusable%20panels%20and%20trim%20interfaces.md) |
| An effect appears as noise without gathering, flow or release | [12 VFX formation as directed energy transport](12%20VFX%20formation%20as%20directed%20energy%20transport.md) |
| Flipbook frames jump, drift or repeat without progression | [13 Flipbook keys erosion and loops](13%20Flipbook%20keys%20erosion%20and%20loops.md) |
| An effect succeeds for the owner but hides information from others | [14 Perspective-specific VFX dialects](14%20Perspective-specific%20VFX%20dialects.md) |
| Cutscene spectacle conceals source, contact or physical scale | [15 Cutscene effects with visible cause and scale](15%20Cutscene%20effects%20with%20visible%20cause%20and%20scale.md) |
| Contact effects float, flip or fail on slopes and moving surfaces | [16 Surface-aware effect contact and grounding](16%20Surface-aware%20effect%20contact%20and%20grounding.md) |
| Foley ignores actual animation states and surface identity | [17 Material foley and action state rhythms](17%20Material%20foley%20and%20action%20state%20rhythms.md) |
| Audio warnings are audible but communicate the wrong distance | [18 Audible distance versus guaranteed warning](18%20Audible%20distance%20versus%20guaranteed%20warning.md) |

## What was actually inspected

The source set contains **13 evidence records**: ten newly read primary source bodies, one retrieved Valve body excerpt whose direct page was incomplete, one Roblox documentation body retained from the first pass, and one local Blender metadata inspection. Exact source URLs, statuses and note assignments are in [manifest.json](manifest.json).

Three downloaded still images were actually inspected:

- [Tsushima finished-game image](Sources/Tsushima_Featured.jpg), from Joanna Wang's PlayStation article. Composition observations are in study 10. It is a still image, not evidence that its motion was watched.
- [VALORANT muzzle-flash concept sheet](Sources/VALORANT_Muzzle_Concepts.jpg), from Sean Marino's arsenal article. Perspective observations are in study 14. This is concept work, not final gameplay verification.
- [VALORANT Frenzy evolution sheet](Sources/VALORANT_Frenzy_Evolution.jpg), from the same article. Three side-view iterations show a shift toward simpler angular contours and broader planes. This limited still-image observation does not establish runtime readability or animation quality.

The [Blender 4.4.3 inspection record](Sources/Blender_443_RNA_inspection.json) confirms selected modifier property metadata through a read-only background process. No modifier outcome, bake, mesh, rig, animation or material was tested. The inspection does not establish a successful art workflow.

**Zero video playback, zero audio audition, zero live-game edits and zero installations** are claimed in this batch. Proposed acceptance tests still require execution. Sources that could not be opened or downloaded are listed separately in the manifest and do not count as read studies.

## Project-specific boundaries

Use the current project rules before implementation. BZ1 Movement Animation Pack 322 remains the base for ordinary walk/run and fliers remain unchanged. R6 limbs remain rigid. Eclipse is the animation/camera route, VFX Forge the effects route, Blender the physical modeling route and Figma the flat-art route, subject to verifying available operations before acting.

Effects use non-mesh spatial presentation outside the explicit Green Lantern construct exception. Physical props and sets are separate permitted modeling work. These studies do not change approved avatars, roster, Theme089/Inked Steel or current combat semantics. The research contains no E-RIDE work.

Retrieve only the relevant defect study and its peers for a task. Require reference evidence, a concrete implementation plan, incremental visual checks and an honest final evidence report. Reading every note before every small change wastes context and does not substitute for observing the result.

## Records

- [Source and output manifest](manifest.json)
- [Validation report](validation.json)
- [Read-only Blender inspection script](Sources/inspect_blender_api.py)

Related: [First-pass art, VFX and audio](../../../../../03%20VFX/Studio%20Practice/Art%20VFX%20and%20Audio/INDEX.md), [Modeling and materials](../../../../../05%20Models%20and%20Materials/Development%20Studies/Modeling%20and%20materials/INDEX.md), [Audio knowledge](../../../../../12%20Audio%20and%20Voice/Development%20Studies/Audio/INDEX.md), [Movement Pack 322](../../../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md).
