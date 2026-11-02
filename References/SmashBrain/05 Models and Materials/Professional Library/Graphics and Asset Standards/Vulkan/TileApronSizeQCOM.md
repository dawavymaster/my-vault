---
title: "TileApronSizeQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# TileApronSizeQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
TileApronSizeQCOM - Tile apron size of a shader invocation

## Description

`TileApronSizeQCOM`::

The `TileApronSizeQCOM` decoration can be applied to a shader input
which will be filled with the width and height of the active tile's apron.
If [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading) is enabled for the
current shader invocation, and is executing in a dynamic render pass or is
executing in a subpass where
`VK_SUBPASS_DESCRIPTION_TILE_SHADING_APRON_BIT_QCOM` is included in its
`flags`, $x$ and $y$ components of `TileApronSizeQCOM`
reflect the width and height of the tile apron corresponding to the shader
invocation.
Otherwise, the $x$ and $y$ components of `TileApronSizeQCOM` are
filled with $(0,0)$.

### Valid Usage
  * 
    The `TileApronSizeQCOM` decoration must be used only within the
    `Fragment` {ExecutionModel} or `GLCompute` {ExecutionModel}
  * 
    The variable decorated with `TileApronSizeQCOM` must be declared
    using the `Input` {StorageClass}
  * 
    The variable decorated with `TileApronSizeQCOM` must be declared as
    a two-component vector of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#TileApronSizeQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
