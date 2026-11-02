---
title: "vkReleaseSwapchainImagesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkReleaseSwapchainImagesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkReleaseSwapchainImagesKHR - Release previously acquired but unused images

## C Specification

To release images previously acquired through
[vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md) or
[vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), call:

```c
VkResult vkReleaseSwapchainImagesKHR(
    VkDevice                                    device,
    const VkReleaseSwapchainImagesInfoKHR*      pReleaseInfo);
```

```c
VkResult vkReleaseSwapchainImagesEXT(
    VkDevice                                    device,
    const VkReleaseSwapchainImagesInfoKHR*      pReleaseInfo);
```

## Parameters

  * `device` is the device associated with
    [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md)::`swapchain`.
  * `pReleaseInfo` is a pointer to a
    [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md) structure containing parameters of
    the release.

## Description

Only images that are not in use by the device can be released.

Releasing images is a read-only operation that will not affect the content
of the released images.
Upon reacquiring the image, the image contents and its layout will be the
same as they were prior to releasing it.
However, if a mechanism other than Vulkan is used to modify the platform
window associated with the swapchain, the content of all presentable images
in the swapchain becomes undefined:.

**NOTE**
This functionality is useful during swapchain recreation, where acquired
images from the old swapchain can be released instead of presented.

### Valid Usage
  * 
    Feature [`swapchainMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-swapchainMaintenance1)
    must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pReleaseInfo` must be a valid pointer to a valid [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, `VkDevice`, [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkReleaseSwapchainImagesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkReleaseSwapchainImagesInfoKHR](VkReleaseSwapchainImagesInfoKHR.md), [VkResult](VkResult.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).
