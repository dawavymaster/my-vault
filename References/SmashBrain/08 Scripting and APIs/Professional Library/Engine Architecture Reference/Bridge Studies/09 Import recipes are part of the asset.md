---
title: "09 Import recipes are part of the asset"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 09 Import recipes are part of the asset

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's import-process guide separates source assets, import settings, and generated internal resources. It explains that source changes trigger reimport and that import metadata matters to version control. Roblox does not use Godot's hidden import folder or ResourceLoader API, but the production distinction transfers directly to Blender exports and platform uploads.

## Original SMASH exercise

Take a character prop from Blender source to the reviewed Roblox representation. Record the source scene, selected objects, transform convention, export settings, exported file hash, import settings, destination ownership, and resulting platform asset identity. A filename alone cannot tell a reviewer whether scale was applied or whether the correct object collection was exported.

Create two exports from the same source with intentionally different scale or axis settings. Import them into an isolated review context and compare bounding dimensions, orientation, attachment placement, and silhouette. Expected behavior is not that both “look roughly okay”; the pipeline should detect which recipe matches the agreed contract and identify the mismatch in the other.

Then change a material or animation dependency without changing the mesh filename. The evidence receipt should invalidate or update the relevant review instead of inheriting approval from the previous export. Preserve the original source and recipe so the accepted result can be reproduced after a tool restart or on another machine.

## Modeling quality and reference accuracy

A reproducible import pipeline makes artistic iteration safer, but it does not determine whether the model matches the reference. Use matched cameras, named landmarks, silhouette comparisons, and measured proportions for the requested subject. Record when a reference view is uncertain or perspective-distorted. Do not let an automated alignment hide a wrong proportion by applying arbitrary nonuniform scale.

For textures and VFX, document which channels and dependencies the target engine actually supports. A Blender material preview can rely on nodes that do not survive an export. The review must inspect the target representation rather than certifying it from the source render alone. Likewise, a valid asset upload is not proof that permissions or runtime availability are correct for every participant.

## Acceptance and Claude prompt

A pass reproduces the accepted export from its recipe, detects the deliberate transform mismatch, and binds review evidence to the exact imported revision. It separates geometric checks, material checks, permission checks, and visual judgment. No raw asset packs or new integrations are required by this exercise.

“Trace this asset from Blender scene through export recipe and import result. Produce a compact manifest and a matched-camera comparison. Intentionally vary one scale or axis setting in an isolated fixture to prove the check detects it. Preserve source files and approval identity; never call a source preview proof of the final target-engine result.”

Source: [Godot 4.7 reference](../Reference/tutorials/assets_pipeline/import_process.md). Review scope: Full source page read: import cache, reimport options, metadata, and exported-resource access.

Related: [Bridge index](INDEX.md) · [10 Retargeting requires more than matching bone names](10%20Retargeting%20requires%20more%20than%20matching%20bone%20names.md) · [13 Reproducible source differs from generated cache](13%20Reproducible%20source%20differs%20from%20generated%20cache.md) · [Library index](../INDEX.md).
