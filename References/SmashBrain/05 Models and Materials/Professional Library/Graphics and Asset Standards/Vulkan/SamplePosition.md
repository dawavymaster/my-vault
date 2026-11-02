---
title: "SamplePosition"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# SamplePosition

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
SamplePosition - Position of a shaded sample

## Description

`SamplePosition`::

Decorating a variable with the `SamplePosition` built-in decoration will
make that variable contain the sub-pixel position of the sample being
shaded.
The top left of the pixel is considered to be at coordinate $(0,0)$ and
the bottom right of the pixel is considered to be at coordinate $(1,1)$.
If the render pass has a fragment density map attachment, the variable will
instead contain the sub-fragment position of the sample being shaded.
The top left of the fragment is considered to be at coordinate $(0,0)$
and the bottom right of the fragment is considered to be at coordinate
$(1,1)$ for any fragment area.
If a fragment shader entry point's interface includes an input variable
decorated with `SamplePosition`, [Sample
Shading](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-sampleshading) is considered enabled with a `minSampleShading` value of 1.0.
If the current pipeline uses [custom sample
locations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-samplelocations) the value of any variable decorated with the `SamplePosition`
built-in decoration is poison.

### Valid Usage
  * 
    The `SamplePosition` decoration must be used only within the
    `Fragment` {ExecutionModel}
  * 
    The variable decorated with `SamplePosition` must be declared using
    the `Input` {StorageClass}
  * 
    The variable decorated with `SamplePosition` must be declared as a
    two-component vector of 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#SamplePosition).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
