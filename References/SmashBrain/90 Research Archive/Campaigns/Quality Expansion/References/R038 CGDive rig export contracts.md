---
title: "R038 — CGDive rig export contracts"
tags: [research, animation, blender, export, rigging]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Source: [CGDive — Fundamentals of Exporting Rigged Characters to Game Engines](https://www.youtube.com/watch?v=1Xm1h700uhk). Evidence: [recording](../Media/R038/reference.mp4), [contact sheet](../Media/R038/contact_sheet.jpg), [3500-second comparison](../Media/R038/3500.000s.jpg). Recording: 1280 × 720, 3765.09 seconds, reported 30 fps. Sixteen selected samples from 60–3700 seconds and one enlargement were inspected. No complete audio lesson, source rig, exporter, or game-engine project was executed. The video addresses cross-engine rig export; it is not a Roblox-specific guarantee or a current-version settings prescription.

### A successful preview is only one kind of success

The enlarged 3500-second image shows several colored humanoids in a game-engine scene beside an on-screen comparison of rig properties. The displayed checklist distinguishes animation, hierarchy, bone count, physics, and squash-and-stretch behavior. This is an unusually useful visual lesson: an exported character can satisfy one requirement while failing another. “It moves” is not a complete acceptance criterion. A rig may play a clip yet have a hierarchy unsuitable for another system, or it may preserve deformation while creating a different problem for runtime behavior.

For SMASH Universe, define the required result before exporting. Does the asset need a skeletal animation, a rigid transform sequence, or a cinematic prop path? Which joints must exist in the destination? Which motions are allowed on the root? Which parts are expected to remain rigid? These questions are part of the export contract. A map-mesh export recipe cannot be assumed to satisfy an animated character's contract simply because both use the same file extension.

### Why the isolated arm examples matter

At 60 and 200 seconds, a red forearm-and-hand shape is shown in Blender with controls near its wrist or lower end. At 400 seconds, a similar red form appears in a game-engine environment. At 600 seconds, red and blue arms are visible together, and at 800 seconds several colored versions are arranged in Blender. These samples are useful because they isolate a small subsystem. A detached arm is easier to compare than a fully dressed hero with dozens of accessories and effects.

An original export test should be equally small. Use one deliberate bend, one rotation, and one obvious scale or translation test only if that operation is part of the intended pipeline. Compare the source and destination result. If the arm points the wrong way or bends around an unexpected location, the cause is easier to identify without a complete character obscuring the hierarchy. Once the small test passes, expand to a full body and then to the production costume.

### Controls and deformation are different responsibilities

The Blender samples show control shapes and skeletal structures around the models. The engine samples show the resulting visible figures. This distinction is central to an export workflow. Animator-facing controls may be excellent for authoring while the destination expects a simpler evaluated skeleton. The final deformation must be represented in a form the destination understands. That does not imply that every Blender helper, driver, or constraint will be interpreted by the game engine.

For a new rig, document which objects are authoring controls and which joints or transforms carry the exported result. If baking is part of the chosen workflow, verify the evaluated motion after baking rather than assuming the presence of keyframes proves correctness. Compare a few diagnostic poses and a short motion interval. Do not delete or simplify the source rig as part of a first test; preserve the editable authoring version and create an explicit export result that can be compared against it.

### Shape quality through the pipeline

At 1600, 1800, 2000, and 2400 seconds, humanoid models and their skeletal arrangements appear in Blender. The colored materials simplify the forms enough to reveal limb orientation and body proportions. This is useful for detecting broad transform errors, but it is not a complete topology audit. The samples do not reveal all vertex weights or deformation behavior. A character can look correct in a standing pose while collapsing at a shoulder or hip during an extreme action.

Build an export validation pose set around the actual animation demands. For a melee hero, include the widest reach and deepest torso turn. For a flying hero, include the extended flight pose and a tucked turn. For a weapon user, verify the hand-to-prop relationship. Inspect both silhouette and surface shading in the destination. A normal or scale issue can make the imported model appear subtly different even when the skeleton seems correct. Those differences deserve diagnosis before they are hidden under dramatic lighting.

### Hierarchy and scale should be explicit

The on-screen comparison makes hierarchy a separate concern from animation playback. That distinction suggests a practical audit: record parent-child relationships and the intended root before export, then inspect the destination structure. Do not infer correctness from object names alone. A joint can have a plausible name but an unexpected parent or transform basis. Likewise, a visually correct single pose may be the result of compensating transforms that fail when another clip is applied.

Scale should be tested with a known reference, not corrected by eye after every export. The project's documented Blender-to-Roblox scale and axis conventions are project-specific assumptions to verify with a small test. They are not universal settings for every exporter. Preserve that distinction in notes so future work does not treat a historical map conversion or a different engine's tutorial as authoritative for the current character pipeline.

### A production test matrix

Create a compact matrix with rows for source pose, exported pose, destination pose, and gameplay behavior. Use columns for orientation, scale, root motion, joint hierarchy, deformation, and prop alignment. Mark each cell with an observed result rather than a general “works” label. This makes failures reviewable and prevents a visually impressive cinematic from concealing an untested assumption. The matrix should be small enough to maintain whenever the exporter, rig, or destination configuration changes.

Include an intentionally asymmetric test. A left-right mirror or axis reversal can hide inside a symmetrical pose. Raising one arm and turning the head toward that arm makes the expected result unambiguous. Include a return to neutral so that residual offsets become visible. If the destination has different interpolation or clip-boundary behavior, the return often exposes it more clearly than the middle of a broad action.

### What this reference should change in practice

The tutorial's strongest transferable idea is the separation of requirements. Do not ask only whether the animation looks smooth; ask whether the exported structure supports the intended runtime use. Do not ask only whether the skeleton is minimal; ask whether it preserves the performance and required deformation. The correct tradeoff depends on the game. A cinematic-only prop may tolerate a different structure from a character that must blend locomotion, attacks, and reactions.

The selected frames do not establish which current exporter version the project should use, nor do they authorize installing linked tools. Review current primary documentation and the existing pipeline before implementation. After a small export test passes, test the actual animation in Roblox gameplay with transitions and interruptions. This study is a guide to making the pipeline falsifiable: every important assumption should have a small, visible test whose result can be compared, recorded, and reproduced.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md)
- [Hand and weapon ownership](../../../../14%20Studio%20Production/Knowledge/Concepts/Hand%20and%20weapon%20ownership.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->
