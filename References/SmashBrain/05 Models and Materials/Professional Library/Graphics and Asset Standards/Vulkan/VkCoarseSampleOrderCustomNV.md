---
title: "VkCoarseSampleOrderCustomNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkCoarseSampleOrderCustomNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCoarseSampleOrderCustomNV - Structure specifying parameters controlling shading rate image usage

## C Specification

The `VkCoarseSampleOrderCustomNV` structure is defined as:

```c
typedef struct VkCoarseSampleOrderCustomNV {
    VkShadingRatePaletteEntryNV        shadingRate;
    uint32_t                           sampleCount;
    uint32_t                           sampleLocationCount;
    const VkCoarseSampleLocationNV*    pSampleLocations;
} VkCoarseSampleOrderCustomNV;
```

## Members

  * `shadingRate` is a shading rate palette entry that identifies the
    fragment width and height for the combination of fragment area and
    per-pixel coverage sample count to control.
  * `sampleCount` identifies the per-pixel coverage sample count for the
    combination of fragment area and coverage sample count to control.
  * `sampleLocationCount` specifies the number of sample locations in
    the custom ordering.
  * `pSampleLocations` is a pointer to an array of
    [VkCoarseSampleLocationNV](VkCoarseSampleLocationNV.md) structures specifying the location of
    each sample in the custom ordering.

## Description

The `VkCoarseSampleOrderCustomNV` structure is used with a coverage
sample ordering type of `VK_COARSE_SAMPLE_ORDER_TYPE_CUSTOM_NV` to
specify the order of coverage samples for one combination of fragment width,
fragment height, and coverage sample count.

When using a custom sample ordering, element _j_ in `pSampleLocations`
specifies a specific pixel location and
[sample index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask) that corresponds to
[coverage index](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-multisampling-coverage-mask) _j_ in the
multi-pixel fragment.

### Valid Usage
  * 
    `shadingRate` must be a shading rate that generates fragments with
    more than one pixel
  * 
    `sampleCount` must correspond to a sample count enumerated in
    tlink:VkSampleCountFlags whose corresponding bit is set in
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`framebufferNoAttachmentsSampleCounts`
  * 
    `sampleLocationCount` must be equal to the product of
    `sampleCount`, the fragment width for `shadingRate`, and the
    fragment height for `shadingRate`
  * 
    `sampleLocationCount` must be less than or equal to the value of
    [VkPhysicalDeviceShadingRateImagePropertiesNV](VkPhysicalDeviceShadingRateImagePropertiesNV.md)::`shadingRateMaxCoarseSamples`
  * 
    The array `pSampleLocations` must contain exactly one entry for
    every combination of valid values for `pixelX`, `pixelY`, and
    `sample` in the structure `VkCoarseSampleOrderCustomNV`
### Valid Usage (Implicit)
*  `shadingRate` must be a valid `VkShadingRatePaletteEntryNV` value
*  `pSampleLocations` must be a valid pointer to an array of `sampleLocationCount` [VkCoarseSampleLocationNV](VkCoarseSampleLocationNV.md) structures
*  `sampleLocationCount` must be greater than `0`

## See Also

reflink:VK_NV_shading_rate_image, [VkCoarseSampleLocationNV](VkCoarseSampleLocationNV.md), [VkPipelineViewportCoarseSampleOrderStateCreateInfoNV](VkPipelineViewportCoarseSampleOrderStateCreateInfoNV.md), `VkShadingRatePaletteEntryNV`, [vkCmdSetCoarseSampleOrderNV](vkCmdSetCoarseSampleOrderNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCoarseSampleOrderCustomNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCoarseSampleLocationNV](VkCoarseSampleLocationNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceShadingRateImagePropertiesNV](VkPhysicalDeviceShadingRateImagePropertiesNV.md), [VkPipelineViewportCoarseSampleOrderStateCreateInfoNV](VkPipelineViewportCoarseSampleOrderStateCreateInfoNV.md), [vkCmdSetCoarseSampleOrderNV](vkCmdSetCoarseSampleOrderNV.md).
