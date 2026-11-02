---
title: "vkGetRenderingAreaGranularity"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkGetRenderingAreaGranularity

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetRenderingAreaGranularity - Returns the granularity for dynamic rendering optimal render area

## C Specification

To query the render area granularity for a render pass instance, call:

```c
void vkGetRenderingAreaGranularity(
    VkDevice                                    device,
    const VkRenderingAreaInfo*                  pRenderingAreaInfo,
    VkExtent2D*                                 pGranularity);
```

```c
void vkGetRenderingAreaGranularityKHR(
    VkDevice                                    device,
    const VkRenderingAreaInfo*                  pRenderingAreaInfo,
    VkExtent2D*                                 pGranularity);
```

## Parameters

  * `device` is the logical device that owns the render pass instance.
  * `pRenderingAreaInfo` is a pointer to a [VkRenderingAreaInfo](VkRenderingAreaInfo.md)
    structure specifying details of the render pass instance to query the
    render area granularity for.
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
    equal to the `width` of each attachment used in the render pass
    instance.
  * either the `extent`.height member in `renderArea` is a multiple
    of the vertical granularity or `offset`.y+`extent`.height is
    equal to the `height` of each attachment used in the render pass
    instance.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pRenderingAreaInfo` must be a valid pointer to a valid [VkRenderingAreaInfo](VkRenderingAreaInfo.md) structure
*  `pGranularity` must be a valid pointer to a `VkExtent2D` structure

## See Also

reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, `VkDevice`, `VkExtent2D`, [VkRenderingAreaInfo](VkRenderingAreaInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetRenderingAreaGranularity).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkRenderingAreaInfo](VkRenderingAreaInfo.md).
