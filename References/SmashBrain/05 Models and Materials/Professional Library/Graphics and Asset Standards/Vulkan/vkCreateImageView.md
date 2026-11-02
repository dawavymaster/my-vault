---
title: "vkCreateImageView"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateImageView

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateImageView - Create an image view from an existing image

## C Specification

To create an image view, call:

```c
VkResult vkCreateImageView(
    VkDevice                                    device,
    const VkImageViewCreateInfo*                pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkImageView*                                pView);
```

## Parameters

  * `device` is the logical device that creates the image view.
  * `pCreateInfo` is a pointer to a [VkImageViewCreateInfo](VkImageViewCreateInfo.md)
    structure containing parameters to be used to create the image view.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pView` is a pointer to a `VkImageView` handle in which the
    resulting image view object is returned.

## Description

### Valid Usage
  * 
    `device` must support at least one queue family with one of the
    `VK_QUEUE_VIDEO_ENCODE_BIT_KHR`,
    `VK_QUEUE_VIDEO_DECODE_BIT_KHR`,
    `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` capabilities
  * 
    [VkImageViewCreateInfo](VkImageViewCreateInfo.md)::`image` must have been created from
    `device`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkImageViewCreateInfo](VkImageViewCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pView` must be a valid pointer to a `VkImageView` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkImageView`, [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateImageView).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkResult](VkResult.md).
