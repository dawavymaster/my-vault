---
title: "FragCoord"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# FragCoord

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
FragCoord - Coordinates of the fragment

## Description

`FragCoord`::

Decorating a variable with the `FragCoord` built-in decoration will make
that variable contain the coordinates $(x,y,z,1/w)$ of the fragment
being processed.
The $(x,y)$ values are the framebuffer coordinates $(x~f~,y~f~)$ of
the fragment.
When [Sample Shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading) is enabled, the $x$ and
$y$ components of `FragCoord` reflect the location of one of the
samples corresponding to the shader invocation.
Otherwise, the $x$ and $y$ components of `FragCoord` reflect the
location of the center of the fragment.
The $z$ component of `FragCoord` is the interpolated depth value of
the primitive.
The $w$ component is the interpolated $\frac{1}{w}$.
The `Centroid` interpolation decoration is ignored, but allowed, on
`FragCoord`.

### Valid Usage
  * 
    The `FragCoord` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `FragCoord` must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `FragCoord` must be declared as a
    four-component vector of 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#FragCoord).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
