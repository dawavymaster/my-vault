---
title: "VkPastPresentationTimingGOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPastPresentationTimingGOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPastPresentationTimingGOOGLE - Structure containing timing information about a previously-presented image

## C Specification

The `VkPastPresentationTimingGOOGLE` structure is defined as:

```c
typedef struct VkPastPresentationTimingGOOGLE {
    uint32_t    presentID;
    uint64_t    desiredPresentTime;
    uint64_t    actualPresentTime;
    uint64_t    earliestPresentTime;
    uint64_t    presentMargin;
} VkPastPresentationTimingGOOGLE;
```

## Members

  * `presentID` is an application-provided value that was given to a
    previous [vkQueuePresentKHR](vkQueuePresentKHR.md) command via
    [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md)::`presentID` (see below).
    It can be used to uniquely identify a previous present with the
    [vkQueuePresentKHR](vkQueuePresentKHR.md) command.
  * `desiredPresentTime` is an application-provided value that was given
    to a previous [vkQueuePresentKHR](vkQueuePresentKHR.md) command via
    [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md)::`desiredPresentTime`.
    If non-zero, it was used by the application to indicate that an image
    not be presented any sooner than `desiredPresentTime`.
  * `actualPresentTime` is the time when the image of the
    `swapchain` was actually displayed.
  * `earliestPresentTime` is the time when the image of the
    `swapchain` could have been displayed.
    This may differ from `actualPresentTime` if the application
    requested that the image be presented no sooner than
    [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md)::`desiredPresentTime`.
  * `presentMargin` is an indication of how early the
    [vkQueuePresentKHR](vkQueuePresentKHR.md) command was processed compared to how soon it
    needed to be processed, and still be presented at
    `earliestPresentTime`.

## Description

The results for a given `swapchain` and `presentID` are only
returned once from [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md).

The application can use the `VkPastPresentationTimingGOOGLE` values to
occasionally adjust its timing.
For example, if `actualPresentTime` is later than expected (e.g. one
`refreshDuration` late), the application may increase its target IPD to
a higher multiple of `refreshDuration` (e.g. decrease its frame rate
from 60Hz to 30Hz).
If `actualPresentTime` and `earliestPresentTime` are consistently
different, and if `presentMargin` is consistently large enough, the
application may decrease its target IPD to a smaller multiple of
`refreshDuration` (e.g. increase its frame rate from 30Hz to 60Hz).
If `actualPresentTime` and `earliestPresentTime` are the same, and
if `presentMargin` is consistently high, the application may delay the
start of its input-render-present loop in order to decrease the latency
between user input and the corresponding present (always leaving some margin
in case a new image takes longer to render than the previous image).
An application that desires its target IPD to always be the same as
`refreshDuration`, can also adjust features until
`actualPresentTime` is never late and `presentMargin` is
satisfactory.

## See Also

reflink:VK_GOOGLE_display_timing, [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPastPresentationTimingGOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md), [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
