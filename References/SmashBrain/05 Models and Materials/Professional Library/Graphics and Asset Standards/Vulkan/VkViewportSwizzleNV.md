---
title: "VkViewportSwizzleNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# VkViewportSwizzleNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkViewportSwizzleNV - Structure specifying a viewport swizzle

## C Specification

The `VkViewportSwizzleNV` structure is defined as:

```c
typedef struct VkViewportSwizzleNV {
    VkViewportCoordinateSwizzleNV    x;
    VkViewportCoordinateSwizzleNV    y;
    VkViewportCoordinateSwizzleNV    z;
    VkViewportCoordinateSwizzleNV    w;
} VkViewportSwizzleNV;
```

## Members

  * `x` is a `VkViewportCoordinateSwizzleNV` value specifying the
    swizzle operation to apply to the x component of the primitive.
  * `y` is a `VkViewportCoordinateSwizzleNV` value specifying the
    swizzle operation to apply to the y component of the primitive.
  * `z` is a `VkViewportCoordinateSwizzleNV` value specifying the
    swizzle operation to apply to the z component of the primitive.
  * `w` is a `VkViewportCoordinateSwizzleNV` value specifying the
    swizzle operation to apply to the w component of the primitive.

## Description

### Valid Usage (Implicit)
*  `x` must be a valid `VkViewportCoordinateSwizzleNV` value
*  `y` must be a valid `VkViewportCoordinateSwizzleNV` value
*  `z` must be a valid `VkViewportCoordinateSwizzleNV` value
*  `w` must be a valid `VkViewportCoordinateSwizzleNV` value

## See Also

reflink:VK_NV_viewport_swizzle, [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md), `VkViewportCoordinateSwizzleNV`, [vkCmdSetViewportSwizzleNV](vkCmdSetViewportSwizzleNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkViewportSwizzleNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineViewportSwizzleStateCreateInfoNV](VkPipelineViewportSwizzleStateCreateInfoNV.md), [vkCmdSetViewportSwizzleNV](vkCmdSetViewportSwizzleNV.md).
