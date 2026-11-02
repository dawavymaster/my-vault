---
title: "vkReleaseFullScreenExclusiveModeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkReleaseFullScreenExclusiveModeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkReleaseFullScreenExclusiveModeEXT - Release full-screen exclusive mode from a swapchain

## C Specification

To release exclusive full-screen access from a swapchain, call:

```c
VkResult vkReleaseFullScreenExclusiveModeEXT(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to release exclusive full-screen access
    from.

## Description

**NOTE**
Applications will not be able to present to `swapchain` after this call
until exclusive full-screen access is reacquired.
This is usually useful to handle when an application is minimized or
otherwise intends to stop presenting for a time.

### Valid Usage
  * 
    `swapchain` must not be in the retired state
  * 
    `swapchain` must be a swapchain created with a
    `VkSurfaceFullScreenExclusiveInfoEXT` structure, with
    `fullScreenExclusive` set to
    `VK_FULL_SCREEN_EXCLUSIVE_APPLICATION_CONTROLLED_EXT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `swapchain` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_full_screen_exclusive, `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkReleaseFullScreenExclusiveModeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md).
