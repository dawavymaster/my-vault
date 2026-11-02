---
title: "Blender operators — sound"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# sound operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.sound.bake_animation](../Operators/sound/bake_animation.md) | Update the audio animation cache |
| [bpy.ops.sound.mixdown](../Operators/sound/mixdown.md) | Mix the scene's audio to a sound file |
| [bpy.ops.sound.open](../Operators/sound/open.md) | Load a sound file |
| [bpy.ops.sound.open_mono](../Operators/sound/open_mono.md) | Load a sound file as mono |
| [bpy.ops.sound.pack](../Operators/sound/pack.md) | Pack the sound into the current blend file |
| [bpy.ops.sound.unpack](../Operators/sound/unpack.md) | Unpack the sound to the samples filename |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.sound.update_animation_flags` | Update animation flags | Sparse description below four words and no parameter description at least four words; namespace row only. |
