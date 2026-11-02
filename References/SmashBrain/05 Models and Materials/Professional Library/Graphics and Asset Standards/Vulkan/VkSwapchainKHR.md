---
title: "VkSwapchainKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSwapchainKHR - Opaque handle to a swapchain object

## C Specification

A swapchain object (a.k.a.
swapchain) provides the ability to present rendering results to a surface.
Swapchain objects are represented by `VkSwapchainKHR` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkSwapchainKHR)

```

## Description

A swapchain is an abstraction for an array of presentable images that are
associated with a surface.
The presentable images are represented by `VkImage` objects created by
the platform.
One image (which can be an array image for multiview/stereoscopic-3D
surfaces) is displayed at a time, but multiple images can be queued for
presentation.
An application renders to the image, and then queues the image for
presentation to the surface.

A native window cannot be associated with more than one non-retired
swapchain at a time.
Further, swapchains cannot be created for native windows that have a
non-Vulkan graphics API surface associated with them.

**NOTE**
The presentation engine is an abstraction for the platform's compositor or
display engine.

The presentation engine may be synchronous or asynchronous with respect to
the application and/or logical device.

Some implementations may use the device's graphics queue or dedicated
presentation hardware to perform presentation.

The presentable images of a swapchain are owned by the presentation engine.
An application can acquire use of a presentable image from the presentation
engine.
Use of a presentable image must occur only after the image is returned by
[vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), and before it is released by
[vkQueuePresentKHR](vkQueuePresentKHR.md).
This includes transitioning the image layout and rendering commands.

An application can acquire use of a presentable image with
[vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).
After acquiring a presentable image and before modifying it, the application
must use a synchronization primitive to ensure that the presentation engine
has finished reading from the image.
The application can then transition the image's layout, queue rendering
commands to it, etc.
Finally, the application presents the image with [vkQueuePresentKHR](vkQueuePresentKHR.md),
which releases the acquisition of the image.
The application can also release the acquisition of the image through
[vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md), if the image is not in use by the device,
and skip the present operation.

The presentation engine controls the order in which presentable images are
acquired for use by the application.

**NOTE**
This allows the platform to handle situations which require out-of-order
return of images after presentation.
At the same time, it allows the application to generate command buffers
referencing all of the images in the swapchain at initialization time,
rather than in its main loop.

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_KHR_swapchain, [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkBindImageMemorySwapchainInfoKHR](VkBindImageMemorySwapchainInfoKHR.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), `VkPastPresentationTimingInfoEXT`, [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md), [VkSwapchainCalibratedTimestampInfoEXT](VkSwapchainCalibratedTimestampInfoEXT.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), `vkAcquireFullScreenExclusiveModeEXT`, [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkCreateSharedSwapchainsKHR](vkCreateSharedSwapchainsKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), `vkGetLatencyTimingsNV`, [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md), `vkGetRefreshCycleDurationGOOGLE`, [vkGetSwapchainCounterEXT](vkGetSwapchainCounterEXT.md), [vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md), `vkGetSwapchainStatusKHR`, [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md), [vkGetSwapchainTimingPropertiesEXT](vkGetSwapchainTimingPropertiesEXT.md), [vkLatencySleepNV](vkLatencySleepNV.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkReleaseFullScreenExclusiveModeEXT](vkReleaseFullScreenExclusiveModeEXT.md), [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md), [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md), [vkSetLatencySleepModeNV](vkSetLatencySleepModeNV.md), `vkSetLocalDimmingAMD`, [vkSetSwapchainPresentTimingQueueSizeEXT](vkSetSwapchainPresentTimingQueueSizeEXT.md), [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md), [vkWaitForPresentKHR](vkWaitForPresentKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkBindImageMemorySwapchainInfoKHR](VkBindImageMemorySwapchainInfoKHR.md), [VkImageSwapchainCreateInfoKHR](VkImageSwapchainCreateInfoKHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md), [VkSwapchainCalibratedTimestampInfoEXT](VkSwapchainCalibratedTimestampInfoEXT.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkCreateSharedSwapchainsKHR](vkCreateSharedSwapchainsKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkGetPastPresentationTimingGOOGLE](vkGetPastPresentationTimingGOOGLE.md), [vkGetSwapchainCounterEXT](vkGetSwapchainCounterEXT.md), [vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md), [vkGetSwapchainTimeDomainPropertiesEXT](vkGetSwapchainTimeDomainPropertiesEXT.md), [vkGetSwapchainTimingPropertiesEXT](vkGetSwapchainTimingPropertiesEXT.md), [vkLatencySleepNV](vkLatencySleepNV.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkReleaseFullScreenExclusiveModeEXT](vkReleaseFullScreenExclusiveModeEXT.md), [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md), [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md), [vkSetLatencyMarkerNV](vkSetLatencyMarkerNV.md), [vkSetLatencySleepModeNV](vkSetLatencySleepModeNV.md), [vkSetSwapchainPresentTimingQueueSizeEXT](vkSetSwapchainPresentTimingQueueSizeEXT.md), [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md), [vkWaitForPresentKHR](vkWaitForPresentKHR.md).
