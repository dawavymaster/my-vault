---
title: "TileOffsetQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# TileOffsetQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
TileOffsetQCOM - Tile offset of a shader invocation

## Description

`TileOffsetQCOM`::

The `TileOffsetQCOM` decoration can be applied to a shader input which
will be filled with the framebuffer coordinates of the active tile.
When [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading) is enabled, for
the current shader invocation $x$ and $y$ components of
`TileOffsetQCOM` reflect the framebuffer integer coordinates of the
top-left texel of the tile corresponding to the shader invocation.
Otherwise, the $x$ and $y$ components of `TileOffsetQCOM` are
filled with $(0,0)$.

### Valid Usage
  * 
    The `TileOffsetQCOM` decoration must be used only within the
    `Fragment` {ExecutionModel} or `GLCompute` {ExecutionModel}
  * 
    The variable decorated with `TileOffsetQCOM` must be declared using
    the `Input` {StorageClass}
  * 
    The variable decorated with `TileOffsetQCOM` must be declared as a
    two-component vector of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#TileOffsetQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
