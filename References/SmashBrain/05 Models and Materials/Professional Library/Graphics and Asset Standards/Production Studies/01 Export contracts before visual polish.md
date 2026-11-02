---
title: "01 Export contracts before visual polish"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 01 Export contracts before visual polish

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Asset](../glTF/Asset.md), [Scenes](../glTF/Scenes.md), [Geometry](../glTF/Geometry.md).

An export succeeds when the intended information arrives intact, not merely when a file opens. The glTF asset, scene and geometry references describe separate responsibilities for metadata, hierarchy and primitives. They do not promise that every receiving editor supports every feature. Use that distinction to define a small export contract before polishing a full SMASH model.

List the required objects, their units, expected orientation, hierarchy, material slots, textures and animation channels. Identify the destination: an offline viewer, Blender round-trip, or the currently supported Roblox importer. Verify that destination's current behavior separately. Never infer support for a glTF extension from its presence in a source file, and never tell Claude to call a Vulkan function in Luau to solve an import limitation.

Create a compact representative probe containing one asymmetrical object, a recognizable front marker, a material seam and an intentionally named child. Export this probe with the same settings intended for the final deliverable. Check front/back, scale, pivot location, child transforms, visible surface orientation and material assignments. Record the actual observed results and the exact exporter/importer versions. This is a proposed test; no probe was made in this research batch.

For a physical Thor hammer, preserve the head-to-handle proportion, grip position and attachment relationship. A model that looks correct floating alone can still fail when held by the R6 hand. The export contract should therefore include the intended gripping transform and a reference measurement, not an arbitrary visually pleasing origin. The hammer is a physical prop; surrounding energy remains non-mesh under the project's current rules.

When a failure appears, identify the first boundary where it becomes visible. Compare source scene, exported file in an independent viewer where available, and destination import. If the file is already wrong, do not compensate by distorting the destination object. If only the destination differs, document the unsupported feature or interpretation and choose a supported representation.

Acceptance requires a repeatable export with named inputs and a recorded result. Claude should return the contract, the comparisons and unresolved mismatches. A screenshot of the final object alone is insufficient evidence that hierarchy, scale and attachments survived.

Related: [03 Tangent space seams and mirrored surfaces](03%20Tangent%20space%20seams%20and%20mirrored%20surfaces.md), [08 Animation interchange is not animation direction](08%20Animation%20interchange%20is%20not%20animation%20direction.md), [09 Hierarchy transforms and attachment ownership](09%20Hierarchy%20transforms%20and%20attachment%20ownership.md), [10 Asset validation that protects artistic intent](10%20Asset%20validation%20that%20protects%20artistic%20intent.md), [Study index](INDEX.md).
