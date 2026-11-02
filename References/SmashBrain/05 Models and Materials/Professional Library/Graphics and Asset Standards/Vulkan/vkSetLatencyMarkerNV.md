---
title: "vkSetLatencyMarkerNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkSetLatencyMarkerNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkSetLatencyMarkerNV - Pass in marker for timing info

## C Specification

An application can provide timestamps at various stages of its frame
generation work by calling:

```c
void vkSetLatencyMarkerNV(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    const VkSetLatencyMarkerInfoNV*             pLatencyMarkerInfo);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to capture timestamps on.
  * `pSetLatencyMarkerInfo` is a pointer to a
    `VkSetLatencyMarkerInfoNV` structure specifying the parameters of
    the marker to set.

## Description

At the beginning and end of simulation and render threads and beginning and
end of [vkQueuePresentKHR](vkQueuePresentKHR.md) calls, `vkSetLatencyMarkerNV` can be
called to provide timestamps for the application's reference.
These timestamps are returned with a call to `vkGetLatencyTimingsNV`
alongside driver provided timestamps at various points of interest with
regards to latency within the application.
As an exception to the normal rules for objects which are externally
synchronized, the swapchain passed to `vkSetLatencyMarkerNV` may be
simultaneously used by other threads in calls to functions other than
[vkDestroySwapchainKHR](vkDestroySwapchainKHR.md).
Access to the swapchain data associated with this extension must be atomic
within the implementation.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pLatencyMarkerInfo` must be a valid pointer to a valid `VkSetLatencyMarkerInfoNV` structure
*  `swapchain` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_NV_low_latency2, `VkDevice`, `VkSetLatencyMarkerInfoNV`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetLatencyMarkerNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
