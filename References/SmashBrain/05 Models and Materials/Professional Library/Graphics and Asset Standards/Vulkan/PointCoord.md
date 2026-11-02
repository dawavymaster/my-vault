---
title: "PointCoord"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# PointCoord

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PointCoord - Fragment coordinates in screen-space within a point primitive

## Description

`PointCoord`::

Decorating a variable with the `PointCoord` built-in decoration will make
that variable contain the coordinate of the current fragment within the
point being rasterized, normalized to the size of the point with origin in
the upper left corner of the point, as described in
[Basic Point Rasterization](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-points-basic).
If the primitive the fragment shader invocation belongs to is not a point,
then the variable decorated with `PointCoord` contains poison.

**NOTE**
Depending on how the point is rasterized, `PointCoord` may never reach
$(0,0)$ or $(1,1)$.

### Valid Usage
  * 
    The `PointCoord` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `PointCoord` must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `PointCoord` must be declared as a
    two-component vector of 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PointCoord).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
