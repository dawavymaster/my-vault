---
title: "VkPipelineViewportShadingRateImageStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineViewportShadingRateImageStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineViewportShadingRateImageStateCreateInfoNV - Structure specifying parameters controlling shading rate image usage

## C Specification

If the `pNext` chain of [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) includes
a `VkPipelineViewportShadingRateImageStateCreateInfoNV` structure, then
that structure includes parameters controlling the shading rate.

The `VkPipelineViewportShadingRateImageStateCreateInfoNV` structure is
defined as:

```c
typedef struct VkPipelineViewportShadingRateImageStateCreateInfoNV {
    VkStructureType                  sType;
    const void*                      pNext;
    VkBool32                         shadingRateImageEnable;
    uint32_t                         viewportCount;
    const VkShadingRatePaletteNV*    pShadingRatePalettes;
} VkPipelineViewportShadingRateImageStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `shadingRateImageEnable` specifies whether shading rate image and
    palettes are used during rasterization.
  * `viewportCount` specifies the number of per-viewport palettes used
    to translate values stored in shading rate images.
  * `pShadingRatePalettes` is a pointer to an array of
    `VkShadingRatePaletteNV` structures defining the palette for each
    viewport.
    If the shading rate palette state is dynamic, this member is ignored.

## Description

If this structure is not present, `shadingRateImageEnable` is considered
to be `VK_FALSE`, and the shading rate image and palettes are not used.

### Valid Usage
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `viewportCount` must be `0` or `1`
  * 
    `viewportCount` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`
  * 
    If `shadingRateImageEnable` is `VK_TRUE`, `viewportCount`
    must be greater than or equal to the `viewportCount` member of
    [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VIEWPORT_SHADING_RATE_IMAGE_STATE_CREATE_INFO_NV`

### Structure Chaining
Extends the structure::
  * [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)

## See Also

reflink:VK_NV_shading_rate_image, `VkBool32`, `VkShadingRatePaletteNV`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineViewportShadingRateImageStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [VkStructureType](VkStructureType.md).
