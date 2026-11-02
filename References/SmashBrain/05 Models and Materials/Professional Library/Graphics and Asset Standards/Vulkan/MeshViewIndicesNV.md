---
title: "MeshViewIndicesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# MeshViewIndicesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
MeshViewIndicesNV - Indices of views processed by a mesh or task shader

## Description

`MeshViewIndicesNV`::

Decorating a variable with the `MeshViewIndicesNV` built-in decoration
will make that variable contain the mesh view indices.
The mesh view indices is an array of values where each element holds the
view number of one of the views being processed by the current mesh or task
shader invocations.
The values of array elements with indices greater than or equal to
`MeshViewCountNV` are poison.
If the value of `MeshViewIndicesNV`[i] is $j$, then any outputs
decorated with `PerViewNV` will take on the value of array element
$i$ when processing primitives for view index $j$.

### Valid Usage
  * 
    The `MeshViewIndicesNV` decoration must be used only within the
    `MeshNV` or `TaskNV` {ExecutionModel}
  * 
    The variable decorated with `MeshViewIndicesNV` must be declared
    using the `Input` {StorageClass}
  * 
    The variable decorated with `MeshViewIndicesNV` must be declared as
    an array of scalar 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#MeshViewIndicesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
