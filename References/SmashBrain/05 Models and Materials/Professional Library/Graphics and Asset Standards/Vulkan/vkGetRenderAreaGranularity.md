---
title: "vkGetRenderAreaGranularity"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkGetRenderAreaGranularity

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetRenderAreaGranularity - Returns the granularity for optimal render area

## C Specification

To query the render area granularity, call:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
void vkGetRenderAreaGranularity(
    VkDevice                                    device,
    VkRenderPass                                renderPass,
    VkExtent2D*                                 pGranularity);
```

## Parameters

  * `device` is the logical device that owns the render pass.
  * `renderPass` is a handle to a render pass.
  * `pGranularity` is a pointer to a `VkExtent2D` structure in which
    the granularity is returned.

## Description

The conditions leading to an optimal `renderArea` are:

  * the `offset`.x member in `renderArea` is a multiple of the
    `width` member of the returned `VkExtent2D` (the horizontal
    granularity).
  * the `offset`.y member in `renderArea` is a multiple of the
    `height` member of the returned `VkExtent2D` (the vertical
    granularity).
  * either the `extent`.width member in `renderArea` is a multiple
    of the horizontal granularity or `offset`.x+`extent`.width is
    equal to the `width` of the `framebuffer` in the
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md).
  * either the `extent`.height member in `renderArea` is a multiple
    of the vertical granularity or `offset`.y+`extent`.height is
    equal to the `height` of the `framebuffer` in the
    [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md).

Subpass dependencies are not affected by the render area, and apply to the
entire image subresources attached to the framebuffer as specified in the
description of [automatic layout
transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-layout-transitions).
Similarly, pipeline barriers are valid even if their effect extends outside
the render area.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `renderPass` must be a valid `VkRenderPass` handle
*  `pGranularity` must be a valid pointer to a `VkExtent2D` structure
*  `renderPass` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkExtent2D`, `VkRenderPass`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetRenderAreaGranularity).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderPassBeginInfo](VkRenderPassBeginInfo.md).
