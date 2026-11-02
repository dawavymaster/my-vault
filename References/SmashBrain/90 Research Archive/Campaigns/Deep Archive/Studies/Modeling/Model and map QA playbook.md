---
title: Model and map QA playbook
tags: [research, modeling, maps, qa, roblox, performance, art-direction]
date: 2026-10-14
---

# Model and map QA playbook

Related: [Smooth sculpted forms](Smooth%20sculpted%20forms%20-%20retopology%20and%20export.md) · [Existing Studio and game quality guide](../../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/Studio%20and%20game%20quality.md) · [Owner preferences](../../../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

This playbook proposes a repeatable review process for future authorized map and model work. It is a written research artifact; no map was opened, modified, imported, or playtested for this note. Technical statements are linked to current official documentation. The example tests are original production proposals, not claims about the current game's measured performance. Downloading tutorial videos or references does not authorize downloading raw assets, installing software, or replacing approved content.

## Review the right object against the right contract

Begin with a short acceptance brief. State the object's gameplay role, art direction, important viewing distances, dimensions, motion, collision behavior, and expected reuse. Name the approved reference or local note that establishes those decisions. A reviewer should be able to distinguish a deliberate stone edge from accidental low-poly faceting, or a classic Roblox arm from an unwanted rounded muscle shell. A single instruction to make everything smoother is too vague to protect the game's style.

The owner explicitly requires smooth, sculpted curved environment forms. Plants, jars, pottery, fabric, rounded rocks, dunes, coins, and jewelry should not show unintended polygon facets. Architecture keeps real structural edges. At the same time, Doomsday, Hulk, and Beast Boy retain the approved classic blocky Roblox avatar construction with clothing and accessories. Their blockiness is not a map-model QA failure. Do not apply the smooth-environment rule to their body proportions, and do not resurrect the rejected Blender avatar package while following this playbook.

Record the map-specific direction before evaluating detail. Gotham calls for a dark, gritty night environment with readable characters rather than glowing fighters. Metropolis calls for bright, optimistic art deco, animated advertising, and a monorail. Kahndaq calls for detailed, textured surroundings with gold in the palette and the owner's later corrections respected. The same technically competent asset can still be wrong for a map if its visual language, scale, or material treatment conflicts with that brief.

## Use a review order that catches expensive mistakes early

Review silhouette and function before texture polish. Then review structure and proportions, surface quality, materials, import fidelity, gameplay interaction, and performance. This order prevents a team from decorating a building whose doors are unusable or painting a jar whose outline remains visibly faceted. It also makes feedback more actionable: one failure category should point toward the part of the pipeline that can actually fix it.

For a first review, use a neutral presentation and a small number of meaningful angles. Ask whether the object reads at normal gameplay scale, whether its distinctive features survive a reduction in size, and whether its balance makes sense. A tower can have a strong silhouette without every window being individually modeled. A market stall can communicate cloth, wood, and stored goods through a few coherent material and shape groups. Detail should reinforce the reading instead of creating visual static.

For a second review, inspect the closest likely cinematic view. The owner wants ambitious camera movement, so the near side of a rooftop ornament or the underside of a bridge may become visible even if the standard gameplay camera rarely sees it. Mark those exceptional views explicitly. Do not require every unseen surface to have equal detail, but do not call an area unseen merely because a static editor screenshot misses it. Camera access is part of the asset brief.

Use three issue severities. A blocking issue prevents intended use: missing floor collision, wrong scale, an inverted important face, an invalid import, or a character unable to pass an expected route. A major issue harms the intended quality: visible facets on a hero prop, unreadable fighter silhouettes, a skyline gap, or texture stretching in a focal area. A minor issue is polish that does not undermine the principal read. Severity should reflect player impact and the accepted brief, not how quickly the reviewer noticed it.

## Check shapes under conditions that expose their weaknesses

A smoothness review needs both a silhouette test and a lighting test. The silhouette reveals angular contours; a broad side light reveals surface pinches and inconsistent normals. A textured beauty shot alone is insufficient because high-frequency color can hide defects. Blender's shading documentation distinguishes smooth face-normal treatment from flat shading, while subdivision actually changes the mesh. These distinctions explain why a model can have smooth highlights and still have an angular outline. [Blender shading](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/face/shading.html?highlight=smooth+shading).

Inspect transitions where failures concentrate: a pot's neck into its shoulder, a handle into its body, a leaf stem into its blade, a rock into the ground, a beveled corner into a flat wall, and a cloth fold into an attachment point. Check these under a rotating light or from several camera positions. If only one lighting direction looks correct, investigate normals, topology, or material settings instead of approving the asset from the flattering angle.

For modular architecture, check the kit assembled rather than reviewing pieces separately. A clean wall segment may reveal seams when repeated, or a correct individual cornice may create doubled thickness at a corner. Build a representative straight run, inside corner, outside corner, doorway, and height transition. These are proposed validation assemblies, not a demand to build the entire map twice. A small kit test often reveals a scale or pivot problem before it spreads across hundreds of placements.

Variation should not destroy construction logic. Rotating the same crate can add variety, but rotating a directional sign into unreadability does not. Scaling a decorative rock slightly may be acceptable; scaling a doorway unpredictably changes both architecture and movement. Define which dimensions can vary and which serve as interfaces. The goal is a believable collection, not random transforms applied to every duplicate.

## Evaluate material hierarchy in the actual map lighting

Group materials by their role in the player's reading. Large background areas should support navigation and character separation. Important interactive surfaces should remain legible without making every wall as bright as a special effect. Focal landmarks can carry a stronger material contrast, but the strongest contrast should still be reserved for what the current moment asks the player to notice. A visually busy map can make a well-designed attack unreadable even when its VFX is unchanged.

Use Figma for the requested flat art and graphics, including signs, emblems, advertising layouts, decorative patterns, and texture-ready color designs. Inspect those exports at the size they occupy in the game. Tiny lettering that is sharp in a full-screen design file may become noise on a distant shop sign. Keep localizable gameplay text separate where the implementation requires live text. A decorative sign texture and a functional menu label have different production needs.

Roblox's supported PBR maps are applied through the relevant material workflow; a detailed Blender shader network is not an interchangeable runtime material. Check the maps that actually arrived in Studio and examine their appearance under the destination lighting. [Roblox PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance).

The proposed material test uses one neutral light setup and one map setup. Compare a dull wall, a smooth ceramic item, a metal trim, and a cloth surface. If all four appear equally glossy, the material differences have not survived. If a gold ornament becomes a white bloom patch, the effect is overwhelming its form. If Gotham becomes unreadable, increase useful local separation and composition before assuming every character needs an emissive outline. Record the specific visibility failure so the correction remains local and intentional.

## Treat import fidelity as a measurable stage

The official Importer exposes scale units, world orientation, mesh merging, imported pivots, anchoring, and other per-object settings. Its preview allows inspection before import. These options should be recorded rather than left as unexamined defaults. [Roblox Importer](https://create.roblox.com/docs/studio/importer).

For each delivery, compare the source and imported dimensions, origin, forward direction, object count, and material assignments. The project already uses truth files because the Blender-to-Studio path has produced scale and rotation surprises. Preserve that measurement record and compare the result against it. Do not normalize every object to an arbitrary common size to make import look consistent. A small error in a repeated wall module becomes a visible gap across a long street.

General Roblox mesh specifications currently include a 20,000-triangle ceiling per individual general mesh, while avatar categories have separate limits. A map also has aggregate costs that this per-mesh ceiling cannot predict. [Roblox modeling specifications](https://create.roblox.com/docs/art/modeling/specifications).

Review the delivered evaluated mesh, not only its editable base cage. Subdivision, beveling, and other authoring operations can change the final triangle count substantially. Likewise, merging objects merely to reduce an object count can remove useful culling, collision, or editing boundaries. Choose object boundaries around meaningful production and runtime behavior, then measure the result. Avoid declaring a map optimized solely because one statistic became smaller.

## Separate visual geometry from collision intent

A stone railing may be visually detailed while using a simpler collision representation. A doorway, stair, ramp, and cover object each need a collision shape that matches their gameplay purpose. Roblox documents several collision-fidelity options; even PreciseConvexDecomposition is not a perfect one-to-one copy of the visible mesh. [Roblox collisions](https://create.roblox.com/docs/workspace/collisions), [CollisionFidelity reference](https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity).

The original QA route should test walking beside walls, moving diagonally through doorways, jumping onto ledges, landing at boundaries, and turning near protruding decorations. Repeat with representative approved character sizes and movement modes. A railing that looks thin may have collision that blocks a much larger region; a broad arch may conceal a hull across its opening. Investigate the actual collision shape rather than adding visual clutter to explain an invisible obstruction.

Review attack and camera interaction separately from walking. A surface can be visually convincing and walkable while causing projectiles, targeting, or camera obstruction logic to behave unexpectedly. Record which query or collision system is involved before changing properties. Do not set collision, touch, and query flags to the same value merely because their names all sound like interaction. The expected behavior belongs to the specific gameplay system and must be checked against its current implementation.

For props that move, verify the pivot and the complete motion envelope. A rotating gate needs clearance around its hinge; a monorail needs clearance along its route; a swinging sign should not enter a fighter's normal camera space. Use a simple volume study before adding ornamental detail. The acceptance evidence should show both a static placement and the most demanding pose, rather than claiming success from the closed or resting position alone.

## Preserve world continuity without hiding performance costs

The owner wants the environment to remain present at distance and does not want a void at map edges. That is a visual and gameplay requirement to test from every reachable viewpoint, including high jumps and cinematic cameras. It is not proof that a particular streaming setting is correct. Research should explain the tradeoff and preserve the approved behavior until a tested change is explicitly authorized.

Roblox instance streaming can load and unload Workspace content and offers model-level controls and distant representations. Its documentation also explains that extra replication foci increase workload and that persistent presence does not by itself guarantee distant physics simulation. [Roblox instance streaming](https://create.roblox.com/docs/workspace/streaming).

For a future test, identify the exact skyline, terrain, and boundary pieces that must remain visible, then record where visibility fails. A missing distant roof and a missing combat floor are different failures and should not receive the same blanket fix. Do not mark every object persistent without measuring memory and load behavior, and do not enable streaming globally as an unrequested optimization. If the existing map intentionally keeps content loaded, optimize its visible construction and materials within that contract first.

Check the owner's latest boundary direction rather than reviving a superseded design. The current note specifies a plain animated energy barrier using ForceField walls and a visible ceiling. A reviewer should test continuity at corners, floor intersections, and the upper boundary, while preserving that selected style. Elaborate decorative borders from an older preference are not automatically improvements. A clear record of the accepted version prevents the same creative decision from being repeatedly reopened.

## Measure performance in a representative scene

Use real test conditions for claims about cost. Record device class, viewport, graphics settings, player count, camera route, active effects, and whether assets are already loaded. A first visit and a warmed-up repeat can behave differently. A quiet editor view cannot stand in for a match with several fighters and overlapping abilities. Compare the same route and workload before and after a change, and retain enough evidence to explain the observed difference.

Roblox's MicroProfiler exposes frame timing and task detail, while its documentation points to the Developer Console for memory diagnosis. These tools support locating a bottleneck; a low frame rate alone does not identify the offending model. [MicroProfiler modes](https://create.roblox.com/docs/performance-optimization/microprofiler/modes), [official profiling walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler).

The proposed investigation changes one meaningful variable at a time. If hiding a foliage group changes the measured cost, examine its geometry, object count, material arrangement, and screen coverage before deciding what to simplify. If a hitch appears only during a cinematic transition, inspect loading and creation work as well as rendering. If memory grows after repeated rounds, examine lifecycle and cleanup instead of reducing every mesh. These are diagnostic directions, not conclusions about the current project.

## Turn review findings into a useful handoff

Batch related corrections. Review the complete jar family together, or the wall kit with its corner pieces, then run one representative validation pass. Assign parallel reviewers different questions: silhouette and style, import and materials, traversal and camera interaction, or performance evidence. Give them the same asset version and camera conditions so their findings can be compared. A second reviewer repeating the same flattering screenshot adds less value than a reviewer testing an unexamined failure mode.

Each issue should name the asset, location, reproducible condition, expected result, observed result, and likely pipeline stage. State whether the proposed fix changes geometry, normals, texture, placement, collision, or runtime behavior. If the cause is uncertain, keep the uncertainty visible. A report that says a jar's rim has visible corners at the closest cutscene view is more useful than one that calls the whole map low quality.

Close a batch with evidence proportional to the change: matched comparison views, dimension checks, a short traversal recording when gameplay matters, and measured profiling data when performance is claimed. Clearly separate written guidance, editor inspection, and actual gameplay testing. Keep the approved blocky-avatar exceptions intact, preserve existing control responsiveness, and avoid turning model polish into unrelated animation or balance work. The result should be a dependable review habit that raises visual quality while keeping changes understandable and reversible.
