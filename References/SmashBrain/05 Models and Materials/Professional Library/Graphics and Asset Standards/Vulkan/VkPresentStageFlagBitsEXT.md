---
title: "VkPresentStageFlagBitsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentStageFlagBitsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentStageFlagBitsEXT - Bitmask specifying stages of the image presentation process

## C Specification

Presenting an image to the user typically involves multiple stages.
Bits which can be set to specify present stages are:

```c
typedef enum VkPresentStageFlagBitsEXT {
    VK_PRESENT_STAGE_QUEUE_OPERATIONS_END_BIT_EXT = 0x00000001,
    VK_PRESENT_STAGE_REQUEST_DEQUEUED_BIT_EXT = 0x00000002,
    VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_OUT_BIT_EXT = 0x00000004,
    VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_VISIBLE_BIT_EXT = 0x00000008,
} VkPresentStageFlagBitsEXT;
```

## Description

  * `VK_PRESENT_STAGE_QUEUE_OPERATIONS_END_BIT_EXT` marks the end of the
    set of queue operations enqueued by [vkQueuePresentKHR](vkQueuePresentKHR.md) on the
    provided `VkQueue` for a presentation request.
  * `VK_PRESENT_STAGE_REQUEST_DEQUEUED_BIT_EXT` is the stage after which
    the presentation request has been dequeued from the swapchain's internal
    presentation request queue, if any, as specified by the present mode
    associated with that request.
  * `VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_OUT_BIT_EXT` is the stage after
    which data for the first pixel of the presentation request associated
    with the image has left the presentation engine for a display hardware.
  * `VK_PRESENT_STAGE_IMAGE_FIRST_PIXEL_VISIBLE_BIT_EXT` is the stage
    after which a display hardware has made the first pixel visible for the
    presentation request associated with the image to be presented.

**NOTE**
The set of queue operations delimited by
`VK_PRESENT_STAGE_QUEUE_OPERATIONS_END_BIT_EXT` includes the wait for
the semaphores specified in [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pWaitSemaphores`,
if any, and any work implicitly enqueued by the implementation.

## See Also

reflink:VK_EXT_present_timing, tlink:VkPresentStageFlagsEXT

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentStageFlagBitsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
