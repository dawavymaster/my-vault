---
title: Topology for contact and moving clearances
date: 2026-10-24
tags: [smash, modeling, topology, studio-practice]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Topology for contact and moving clearances

## Evidence boundary

A read-only inspection of installed Blender 4.4.3 confirmed subdivision, bevel, triangulation and remesh controls in its RNA metadata. [Inspection record](Sources/Blender_443_RNA_inspection.json). This verifies available properties, not the quality of a mesh produced with them. The official [Bevel API route](https://docs.blender.org/api/4.4/bpy.types.BevelModifier.html) could not be fetched directly. The production reasoning and exercise below are original guidance; no scene, object, rig or preferences were edited.

## Topology has a job

Topology should support the intended form, surface shading, movement and export. An all-quad mesh is not automatically a useful game asset. A triangulated mesh is not automatically a poor one. The question is whether the edge arrangement supports the surfaces that must remain stable and the joints or attachments that must move. Separate source-editing convenience from final runtime requirements.

For SMASH, a rigid R6 arm does not require invented elbow deformation. A physical gauntlet must preserve the silhouette around the hand and clear the torso during existing poses. A cloth accessory, if it uses an approved deforming setup, has different requirements. Mark which regions are rigid, articulated as separate parts, or actually deforming. Never add a hidden deformation system simply because another game's reference uses one.

## Planning the mesh

List the contact surfaces before adding detail. For a boot, these may be sole, toe and heel. For a grasped prop, they include the handle and hand-facing surface. For an arena wall, they include the walkable edge, hand-contact area and any opening through which the player can pass. A contact surface should have understandable geometry and predictable normal direction. Decorative detail should not silently shift the point where the animation appears to connect.

Build the main form, then inspect cross-sections at contact regions. Look for thin slivers, overlapping shells, internal faces and sudden density changes. Determine whether an opening is a real hole or merely a dark material region. A camera can reveal the difference during an orbit, while collision can reveal it during play. Keep those two forms of evidence separate.

When adding support edges, test the visible outcome. Excessively tight loops may create pinched highlights or unnecessarily dense geometry. Too few edges can flatten a rounded silhouette. The owner rejects visible facets on curved physical assets, but that does not prescribe one universal subdivision level. Choose density based on actual viewing distance, silhouette and export evidence.

## Worked exercise

Model a hypothetical armored wrist cuff as an isolated study. Establish the interior opening, exterior shell and attachment origin. Render the cuff on a neutral rigid forearm in guard, extension and recovery poses. Do not change the approved animation. If the cuff intersects the torso in guard, determine whether the shell is oversized, the attachment is wrong, or the design lacks clearance. More polygons will not solve the wrong cause.

Next inspect the underside and a strong grazing-light view. A decorative groove may cross a poorly placed pole and produce a visible star-shaped highlight. Repair the local edge flow or simplify the groove; do not hide it with dirt. Then inspect a triangulated export candidate. If its shading differs, compare the actual exported topology and normals rather than assuming the source viewport is authoritative.

Keep a small evidence sheet with the base form, wire overlay, contact cross-section and export candidate. These views answer different questions. A wireframe full of neat squares does not prove the cuff clears the hand. A beautiful material render does not prove the interior is watertight where required. A successful export does not prove attachment scale.

## Failure diagnosis and acceptance

Common failures are modeling detail into surfaces that should slide past one another, creating duplicate internal faces, assuming smooth shading changes silhouette, and retopologizing a rigid object as if it were soft skin. Another is judging topology only at rest while the actual ability exposes an unseen underside.

Accept the asset when required contact regions remain stable, intended openings remain open, curved silhouettes are sufficiently smooth, and independent export inspection preserves the result. Record the actual poses checked. BZ1 Movement Pack 322 remains the approved base for ordinary locomotion; fliers remain unchanged. No topology study authorizes replacement of those animations.

## Claude direction

“Name the rigid, articulated and deforming regions. Identify contact surfaces and required clearances. Repair geometry where it changes those relationships, then inspect the exported candidate under grazing light and in actual approved poses. Explain why each added edge is needed.”

Related: [Modifier experiments](02%20Modifier%20order%20as%20an%20evidence%20experiment.md), [Collision silhouettes](05%20Collision%20silhouettes%20for%20fair%20arenas.md), [LOD signatures](06%20LOD%20transitions%20and%20retained%20signatures.md), [Index](INDEX.md).
