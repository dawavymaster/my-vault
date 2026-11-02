---
title: "VkPastPresentationTimingEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPastPresentationTimingEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPastPresentationTimingEXT - Structure containing timing information about a previously-presented image

## C Specification

The `VkPastPresentationTimingEXT` structure is defined as:

```c
typedef struct VkPastPresentationTimingEXT {
    VkStructureType           sType;
    void*                     pNext;
    uint64_t                  presentId;
    uint64_t                  targetTime;
    uint32_t                  presentStageCount;
    VkPresentStageTimeEXT*    pPresentStages;
    VkTimeDomainKHR           timeDomain;
    uint64_t                  timeDomainId;
    VkBool32                  reportComplete;
} VkPastPresentationTimingEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentId` is zero or a value that was given to a previous
    [vkQueuePresentKHR](vkQueuePresentKHR.md) command via
    [VkPresentId2KHR](VkPresentId2KHR.md)::`pPresentIds`.
  * `targetTime` is the application-provided target absolute time or
    duration of the associated presentation request in
    [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`targetTime`.
  * `presentStageCount` is a count of items contained in
    `pPresentStages`.
  * `pPresentStages` is a pointer to an array of
    `VkPresentStageTimeEXT` providing timing information for the
    presentation request associated with `presentId`.
  * `timeDomain` is the time domain used by the presentation engine to
    report times in `pPresentStages`.
  * `timeDomainId` is the id associated with `timeDomain`.
  * `reportComplete` is `VK_TRUE` if the presentation engine has
    reported all the requested results in `pPresentStages`.

## Description

When calling [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md), the implementation sets
`presentStageCount` to the number of present stages it has written
results for.
If `VK_PAST_PRESENTATION_TIMING_ALLOW_PARTIAL_RESULTS_BIT_EXT` was
specified in `VkPastPresentationTimingInfoEXT`::`flags`, the
implementation may return an incomplete report containing fewer present
stage results than were queried by the associated presentation request.
Otherwise, results for all the present stages queried by the presentation
request are written by the implementation.

Timing information for some present stages may have a time value of 0,
indicating that results for that present stage are not available.

For systems with multiple entities operating within the presentation engine,
such as multiple displays, `pPresentStages` will return timing results
for one entity which has been affected by the presentation.

`timeDomainId` may be different than the time domain that was specified
in [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`timeDomainId` if the requirements for
using this time domain could not be met at the time the presentation engine
processed the presentation request.
In such a case, the presentation engine may pick a time domain to fall back
to, if one is available, and report results in that domain.
Applications can continue to use this fallback time domain in future
[vkQueuePresentKHR](vkQueuePresentKHR.md) calls, or they can call
[vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md) to choose from the currently
supported time domains.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PAST_PRESENTATION_TIMING_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_present_timing, `VkBool32`, [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md), `VkPresentStageTimeEXT`, [VkStructureType](VkStructureType.md), [VkTimeDomainKHR](VkTimeDomainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPastPresentationTimingEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md), [VkStructureType](VkStructureType.md), [VkTimeDomainKHR](VkTimeDomainKHR.md), [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
