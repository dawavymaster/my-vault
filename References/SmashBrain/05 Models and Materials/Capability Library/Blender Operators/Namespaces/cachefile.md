---
title: "Blender operators — cachefile"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# cachefile operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.cachefile.layer_add](../Operators/cachefile/layer_add.md) | Add an override layer to the archive |
| [bpy.ops.cachefile.layer_move](../Operators/cachefile/layer_move.md) | Move layer in the list, layers further down the list will overwrite data from the layers higher up |
| [bpy.ops.cachefile.layer_remove](../Operators/cachefile/layer_remove.md) | Remove an override layer from the archive |
| [bpy.ops.cachefile.open](../Operators/cachefile/open.md) | Load a cache file |
| [bpy.ops.cachefile.reload](../Operators/cachefile/reload.md) | Update objects paths list with new data from the archive |
