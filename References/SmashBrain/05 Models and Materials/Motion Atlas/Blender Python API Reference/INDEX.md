---
title: "Blender Python API Reference — installed 4.4.3"
tags: [index, blender-api, official-reference]
evidence: imported-unreviewed
license: GPL-3.0-or-later
---

# Blender Python API Reference — installed 4.4.3

This archive contains **1,467 genuine `bpy.types` RNA references**, documenting **9,800 properties and 1,970 functions defined at those types' RNA levels**. It was generated from the installed Blender **4.4.3**, build `802179c51ccc`, in a separate background factory-startup process. No live Blender session, authored scene, user file, Studio instance or game was modified.

Each type page preserves real descriptions, metadata, ranges, static enum items, function parameters, inheritance and typed usage relationships. Every page has at least one own property or function. Another **2,179 inherited-only registered types** remain in the raw snapshot and are listed as exclusions; they were not turned into standalone notes merely to increase graph size.

Start with [reading and validation](READING-AND-VALIDATION.md), [license and provenance](LICENSE-AND-PROVENANCE.md), and the [subject routes](Subjects/INDEX.md). These are imported references, not 1,467 individually studied techniques. Representative conversion checks are documented in [conversion review](CONVERSION-REVIEW.md).

## Useful entry points

| Task | Reference route |
|---|---|
| Inspect animation data and current action structure | [Action](Types/Action.md), [ActionSlot](Types/ActionSlot.md), [ActionChannelbag](Types/ActionChannelbag.md), [FCurve](Types/FCurve.md), [Keyframe](Types/Keyframe.md) |
| Plan a rig or inspect a pose | [Armature](Types/Armature.md), [Bone](Types/Bone.md), [PoseBone](Types/PoseBone.md), [Constraint](Types/Constraint.md) |
| Inspect geometry and transforms | [Object](Types/Object.md), [Mesh](Types/Mesh.md), [Collection](Types/Collection.md), [Depsgraph](Types/Depsgraph.md) |
| Inspect materials and node connections | [Material](Types/Material.md), [NodeTree](Types/NodeTree.md), [NodeSocket](Types/NodeSocket.md), [NodeLinks](Types/NodeLinks.md) |
| Prepare cameras and rendering | [Camera](Types/Camera.md), [Scene](Types/Scene.md), [RenderSettings](Types/RenderSettings.md), [ViewLayer](Types/ViewLayer.md) |
| Understand UI declarations | [UILayout](Types/UILayout.md), [Operator](Types/Operator.md), [Context](Types/Context.md) |

The grouping is a retrieval aid, not an official classification. The type pages contain meaningful peer links only when RNA exposes an inheritance, pointer, collection or function-parameter relationship. This is a different purpose from the [Blender production manual archive](../Blender%20Production%20Reference/INDEX.md): the manual explains workflows, while these records describe the installed scripting interface.

## Scope and limits

The versioned official 4.4 documentation endpoint returned an access error in this session. We did not bypass that response or represent the web pages as read. The fallback was read-only RNA introspection, backed by the exact official source revision and preserved licensing. The pages link the official class URLs for later consultation, but those URLs were not individually HTTP-verified.

This is **not the entire Python API**. It does not comprehensively archive `bpy.ops`, `mathutils`, BMesh, GPU, application handlers, all Python convenience methods, Python-level `bpy_struct` behavior, third-party add-ons, or dynamic enum results. It does not test operator polling, undo, context dependencies, rendering, export or scene behavior. Where a class has no RNA base, the page says so without claiming that Python inheritance is absent.

The installed 4.4.3 API also differs from the manual archive's upstream branch. A newer manual feature may not exist in this build. Roblox import/export is another separate compatibility boundary: an API property existing in Blender does not prove that Roblox preserves it. Treat an authored Blender candidate, its export and the imported result as separate artifacts requiring their own checks.

All SMASH implementation still follows current owner rules: preserve approved locomotion and UI, use the actual rigid R6 joints, reserve target control denial for G, and use the mandated spatial non-mesh effect approach. This archive supplies tool reference; it does not authorize a live change or replace the project's visual acceptance workflow.

## Records and reproducibility

- [Manifest and every output hash](Records/manifest.json)
- [Raw RNA snapshot](Records/rna-snapshot.json)
- [Excluded inherited-only types](Records/excluded-types.json)
- [Pinned source acquisition and hashes](Records/source-acquisition.json)
- [Exact source declaration matches](Records/type-source-declarations.json)
- [Introspection warnings](Records/introspection-warnings.json)
- [Automated archive audit](Records/audit.json)
- [Generation recipe](Recipe/README.md)

The conversion is licensed under GPL-3.0-or-later. Original source files retain their own notices; this is not the manual's CC-BY-SA license. The preserved source subset has 455 textual files, with source Git blob hashes and SHA-256 receipts.

<!-- studio-symbol-retrieval -->
[Individually addressable member cards](../../Capability%20Library/Blender%20Members/INDEX.md) use the same installed 4.4.3 RNA snapshot; [documented operator calls](../../Capability%20Library/Blender%20Operators/INDEX.md) add a separate read-only factory-startup metadata extraction. Neither is a runtime behavior test.
<!-- /studio-symbol-retrieval -->
