---
title: "VkFrontFace"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkFrontFace

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFrontFace - Interpret polygon front-facing orientation

## C Specification

The first step of polygon rasterization is to determine whether the triangle
is _back-facing_ or _front-facing_.
This determination is made based on the sign of the (clipped or unclipped)
polygon's area computed in framebuffer coordinates.
One way to compute this area is:

a = -{1 \over 2}\sum_{i=0}^{n-1}
      x_f^i y_f^{i \oplus 1} -
      x_f^{i \oplus 1} y_f^i

where $x_f^i$ and $y_f^i$ are the $x$ and $y$
framebuffer coordinates of the [eq]##i##th vertex of the $n$-vertex
polygon (vertices are numbered starting at zero for the purposes of this
computation) and $i {oplus} 1$ is $(i {plus} 1) mod n$.

The interpretation of the sign of $a$ is determined by the
[VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`frontFace` property of
the currently active pipeline.
Possible values are:

```c
typedef enum VkFrontFace {
    VK_FRONT_FACE_COUNTER_CLOCKWISE = 0,
    VK_FRONT_FACE_CLOCKWISE = 1,
} VkFrontFace;
```

## Description

  * `VK_FRONT_FACE_COUNTER_CLOCKWISE` specifies that a triangle with
    positive area is considered front-facing.
  * `VK_FRONT_FACE_CLOCKWISE` specifies that a triangle with negative
    area is considered front-facing.

Any triangle which is not front-facing is back-facing, including zero-area
triangles.

## See Also

reflink:VK_VERSION_1_0, [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [vkCmdSetFrontFace](vkCmdSetFrontFace.md), [vkCmdSetFrontFace](vkCmdSetFrontFace.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFrontFace).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md), [vkCmdSetFrontFace](vkCmdSetFrontFace.md).
