---
title: "VkPipelineViewportCoarseSampleOrderStateCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc"
license: "CC-BY-4.0"
---

# VkPipelineViewportCoarseSampleOrderStateCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/primsrast.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineViewportCoarseSampleOrderStateCreateInfoNV - Structure specifying parameters controlling sample order in coarse fragments

## C Specification

If the `pNext` chain of [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md) includes
a `VkPipelineViewportCoarseSampleOrderStateCreateInfoNV` structure, then
that structure includes parameters controlling the order of coverage samples
in fragments larger than one pixel.

The `VkPipelineViewportCoarseSampleOrderStateCreateInfoNV` structure is
defined as:

```c
typedef struct VkPipelineViewportCoarseSampleOrderStateCreateInfoNV {
    VkStructureType                       sType;
    const void*                           pNext;
    VkCoarseSampleOrderTypeNV             sampleOrderType;
    uint32_t                              customSampleOrderCount;
    const VkCoarseSampleOrderCustomNV*    pCustomSampleOrders;
} VkPipelineViewportCoarseSampleOrderStateCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sampleOrderType` specifies the mechanism used to order coverage
    samples in fragments larger than one pixel.
  * `customSampleOrderCount` specifies the number of custom sample
    orderings to use when ordering coverage samples.
  * `pCustomSampleOrders` is a pointer to an array of
    `customSampleOrderCount` [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md)
    structures, each structure specifying the coverage sample order for a
    single combination of fragment area and coverage sample count.

## Description

If this structure is not present, `sampleOrderType` is considered to be
`VK_COARSE_SAMPLE_ORDER_TYPE_DEFAULT_NV`.

If `sampleOrderType` is `VK_COARSE_SAMPLE_ORDER_TYPE_CUSTOM_NV`, the
coverage sample order used for any combination of fragment area and coverage
sample count not enumerated in `pCustomSampleOrders` will be identical
to that used for `VK_COARSE_SAMPLE_ORDER_TYPE_DEFAULT_NV`.

If the pipeline was created with
`VK_DYNAMIC_STATE_VIEWPORT_COARSE_SAMPLE_ORDER_NV`, the contents of this
structure (if present) are ignored, and the coverage sample order is instead
specified by [vkCmdSetCoarseSampleOrderNV](vkCmdSetCoarseSampleOrderNV.md).

### Valid Usage
  * 
    If `sampleOrderType` is not
    `VK_COARSE_SAMPLE_ORDER_TYPE_CUSTOM_NV`,
    `customSampleOrderCount` must be `0`
  * 
    The array `pCustomSampleOrders` must not contain two structures
    with matching values for both the `shadingRate` and
    `sampleCount` members
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_VIEWPORT_COARSE_SAMPLE_ORDER_STATE_CREATE_INFO_NV`
*  `sampleOrderType` must be a valid [VkCoarseSampleOrderTypeNV](VkCoarseSampleOrderTypeNV.md) value
*  If `customSampleOrderCount` is not `0`, `pCustomSampleOrders` must be a valid pointer to an array of `customSampleOrderCount` valid [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md) structures

### Structure Chaining
Extends the structure::
  * [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md)

## See Also

reflink:VK_NV_shading_rate_image, [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md), [VkCoarseSampleOrderTypeNV](VkCoarseSampleOrderTypeNV.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineViewportCoarseSampleOrderStateCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCoarseSampleOrderCustomNV](VkCoarseSampleOrderCustomNV.md), [VkCoarseSampleOrderTypeNV](VkCoarseSampleOrderTypeNV.md), [VkPipelineViewportStateCreateInfo](VkPipelineViewportStateCreateInfo.md), [VkStructureType](VkStructureType.md), [vkCmdSetCoarseSampleOrderNV](vkCmdSetCoarseSampleOrderNV.md).
