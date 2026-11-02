---
title: "VkPastPresentationTimingPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPastPresentationTimingPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPastPresentationTimingPropertiesEXT - Structure containing details about a swapchain past presentation activity

## C Specification

The `VkPastPresentationTimingPropertiesEXT` structure is defined as:

```c
typedef struct VkPastPresentationTimingPropertiesEXT {
    VkStructureType                 sType;
    void*                           pNext;
    uint64_t                        timingPropertiesCounter;
    uint64_t                        timeDomainsCounter;
    uint32_t                        presentationTimingCount;
    VkPastPresentationTimingEXT*    pPresentationTimings;
} VkPastPresentationTimingPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `timingPropertiesCounter` is a 64-bit unsigned integer set by the
    implementation to the current value of the swapchain's internal timing
    properties counter.
  * `timeDomainsCounter` is a 64-bit unsigned integer set by the
    implementation to the current value of the swapchain's internal time
    domains list counter.
  * `presentationTimingCount` is an integer related to the number of
    [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md) structures available or queried, as
    described below.
  * `pPresentationTimings` is `NULL` or a pointer to an array of
    [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md) structures.

## Description

When calling [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md), if
`pPresentationTimings` is `NULL`, then the number of available timing
records for the given `swapchain` is returned in
`presentationTimingCount`.
Otherwise, `presentationTimingCount` must specify the number of
elements in the `pPresentationTimings` array, and on return is
overwritten with the number of structures actually written to
`pPresentationTimings`.

If `VK_PAST_PRESENTATION_TIMING_ALLOW_PARTIAL_RESULTS_BIT_EXT` is
specified in `VkPastPresentationTimingInfoEXT`::`flags`,
[vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md) may return incomplete results,
containing only information for a subset of the requested present stages.
Further calls to [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md) will keep providing
all available results for a previously incomplete entry until it is
complete.

The implementation must return a [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md) for
every [vkQueuePresentKHR](vkQueuePresentKHR.md) referencing `swapchain` where a non-zero
[VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`presentStageQueries` was specified and at
least one present stage has available results.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PAST_PRESENTATION_TIMING_PROPERTIES_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_present_timing, [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md), [VkStructureType](VkStructureType.md), [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPastPresentationTimingPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPastPresentationTimingEXT](VkPastPresentationTimingEXT.md), [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md), [VkStructureType](VkStructureType.md), [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
