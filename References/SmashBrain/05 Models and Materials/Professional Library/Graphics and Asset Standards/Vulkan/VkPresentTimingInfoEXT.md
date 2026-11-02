---
title: "VkPresentTimingInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentTimingInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentTimingInfoEXT - Specifies per-present timing information

## C Specification

The `VkPresentTimingInfoEXT` structure is defined as:

```c
typedef struct VkPresentTimingInfoEXT {
    VkStructureType                sType;
    const void*                    pNext;
    VkPresentTimingInfoFlagsEXT    flags;
    uint64_t                       targetTime;
    uint64_t                       timeDomainId;
    VkPresentStageFlagsEXT         presentStageQueries;
    VkPresentStageFlagsEXT         targetTimeDomainPresentStage;
} VkPresentTimingInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkPresentTimingInfoFlagBitsEXT`
    specifying options for how to interpret the timing information.
  * `targetTime` is zero or a value specifying the target present time
    or duration, in nanoseconds, of the presentation request.
  * `timeDomainId` is the id of the time domain used to specify the
    absolute target present time and the timing results obtained in a
    subsequent [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md) call for the current
    presentation request.
  * `presentStageQueries` is zero or a valid
    tlink:VkPresentStageFlagsEXT value indicating which present stages the
    presentation engine will collect timing information for.
  * `targetTimeDomainPresentStage` is a valid
    tlink:VkPresentStageFlagsEXT specifying a single present stage used to
    interpret `targetTime`.

## Description

If `targetTime` is not zero, the implementation attempts to align the
`VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_VISIBLE_BIT_EXT` present stage of
that presentation request with the time specified in `targetTime`
according to the time domain used.
If `VK_PRESENT_TIMING_INFO_PRESENT_AT_NEAREST_REFRESH_CYCLE_BIT_EXT` is
not set in `flags`, it indicates that the application would strictly
prefer the image to not be visible before `targetTime` has lapsed.

If `targetTime` is not zero and `timeDomainId` is associated with a
`VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT` time domain,
`targetTimeDomainPresentStage` is used to specify which present stage's
time domain `targetTime` is specified for.
Otherwise, `targetTimeDomainPresentStage` is ignored.

If `presentStageQueries` is not zero, a slot in the swapchain's internal
results queue is reserved to hold the requested present timing data until
the application retrieves them.
If no slots are available, or if
[vkSetSwapchainPresentTimingQueueSizeEXT](vkSetSwapchainPresentTimingQueueSizeEXT.md) was never called, presentation
fails and returns `VK_ERROR_PRESENT_TIMING_QUEUE_FULL_EXT`.

**NOTE**
Some platforms, due to hardware or system limitations, may not be able to
accurately time `targetTime` with the actual physical event of the image
becoming visible on the display.
However, those timing capabilities may still be useful and result in
improved animation quality.

As such, the [`presentAtAbsoluteTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtAbsoluteTime)
and [`presentAtRelativeTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtRelativeTime) features
do not provide a strict guarantee regarding the completion of the
`VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_VISIBLE_BIT_EXT` present stage
relative to the `targetTime`, and implementations must strive to make
it as consistent and accurate as possible.

**NOTE**
Applications that specify an absolute present time should regularly rebase
their calculations for their next target time on the feedback from
[vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md) to compensate for accumulated precision
errors or potential clock drift.
It is recommended that when targeting the time of a vertical blanking
period, applications set
`VK_PRESENT_TIMING_INFO_PRESENT_AT_NEAREST_REFRESH_CYCLE_BIT_EXT` to
allow the implementation to compensate for small precision errors that may
cause an image to be displayed one refresh cycle later than intended.

Some implementations may not provide timing data for the
`VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_VISIBLE_BIT_EXT` present stage.
Applications should use the supported present stage nearest to it to
compute a desired target presentation time.

### Valid Usage
  * 
    If `targetTime` is not zero and `flags` does not contain
    `VK_PRESENT_TIMING_INFO_PRESENT_AT_RELATIVE_TIME_BIT_EXT`, the
    [`presentAtAbsoluteTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtAbsoluteTime) feature
    must be enabled and the `presentAtAbsoluteTimeSupported` member of
    the [VkPresentTimingSurfaceCapabilitiesEXT](VkPresentTimingSurfaceCapabilitiesEXT.md) returned by
    [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) for the surface
    associated with the swapchain must be `VK_TRUE`
  * 
    If `targetTime` is not zero and `flags` contains
    `VK_PRESENT_TIMING_INFO_PRESENT_AT_RELATIVE_TIME_BIT_EXT`, the
    [`presentAtRelativeTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtRelativeTime) feature
    must be enabled and the `presentAtRelativeTimeSupported` member of
    the [VkPresentTimingSurfaceCapabilitiesEXT](VkPresentTimingSurfaceCapabilitiesEXT.md) returned by
    [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) for the surface
    associated with the swapchain must be `VK_TRUE`
  * 
    If `timeDomainId` is associated with a
    `VK_TIME_DOMAIN_PRESENT_STAGE_LOCAL_EXT` time domain, and
    `targetTime` is not zero, `targetTimeDomainPresentStage` must
    be a single `VkPresentStageFlagsEXT` value
  * 
    `timeDomainId` must be an id previously returned by
    [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_TIMING_INFO_EXT`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkPresentTimingInfoFlagBitsEXT` values
*  If `presentStageQueries` is not `0`, `presentStageQueries` must be a valid combination of [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md) values
*  If `targetTimeDomainPresentStage` is not `0`, `targetTimeDomainPresentStage` must be a valid combination of [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md) values

## See Also

reflink:VK_EXT_present_timing, tlink:VkPresentStageFlagsEXT, tlink:VkPresentTimingInfoFlagsEXT, [VkPresentTimingsInfoEXT](VkPresentTimingsInfoEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentTimingInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md), [VkPresentTimingSurfaceCapabilitiesEXT](VkPresentTimingSurfaceCapabilitiesEXT.md), [VkPresentTimingsInfoEXT](VkPresentTimingsInfoEXT.md), [VkStructureType](VkStructureType.md), [vkGetPastPresentationTimingEXT](vkGetPastPresentationTimingEXT.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md), [vkSetSwapchainPresentTimingQueueSizeEXT](vkSetSwapchainPresentTimingQueueSizeEXT.md).
