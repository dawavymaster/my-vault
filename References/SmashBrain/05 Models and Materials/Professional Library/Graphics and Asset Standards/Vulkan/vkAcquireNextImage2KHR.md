---
title: "vkAcquireNextImage2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkAcquireNextImage2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAcquireNextImage2KHR - Retrieve the index of the next available presentable image

## C Specification

To acquire an available presentable image to use, and retrieve the index of
that image, call:

```c
VkResult vkAcquireNextImage2KHR(
    VkDevice                                    device,
    const VkAcquireNextImageInfoKHR*            pAcquireInfo,
    uint32_t*                                   pImageIndex);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `pAcquireInfo` is a pointer to a [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md)
    structure containing parameters of the acquire.
  * `pImageIndex` is a pointer to a `uint32_t` value specifying the
    index of the next image to use.

## Description

If the `swapchain` has been created with the
`VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR` flag, the image
whose index is returned in `pImageIndex` will be fully backed by memory
before this call returns to the application.

### Valid Usage
  * 
    If [forward progress](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#swapchain-acquire-forward-progress) cannot be
    guaranteed for the `surface` used to create `swapchain`, the
    `timeout` member of `pAcquireInfo` must not be `UINT64_MAX`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pAcquireInfo` must be a valid pointer to a valid [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md) structure
*  `pImageIndex` must be a valid pointer to a `uint32_t` value

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUBOPTIMAL_KHR`
* `VK_SUCCESS`
* `VK_TIMEOUT`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT`
* `VK_ERROR_OUT_OF_DATE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAcquireNextImage2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAcquireNextImageInfoKHR](VkAcquireNextImageInfoKHR.md), [VkResult](VkResult.md).
