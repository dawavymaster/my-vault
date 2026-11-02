---
title: "vkCopyMemoryToImage"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCopyMemoryToImage

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCopyMemoryToImage - Copy data from host memory into an image

## C Specification

To copy data from host memory to an image object, call:

```c
VkResult vkCopyMemoryToImage(
    VkDevice                                    device,
    const VkCopyMemoryToImageInfo*              pCopyMemoryToImageInfo);
```

```c
VkResult vkCopyMemoryToImageEXT(
    VkDevice                                    device,
    const VkCopyMemoryToImageInfo*              pCopyMemoryToImageInfo);
```

## Parameters

  * `device` is the device which owns
    `pCopyMemoryToImageInfo`->dstImage.
  * `pCopyMemoryToImageInfo` is a pointer to a
    [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md) structure describing the copy parameters.

## Description

This command is functionally similar to [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md),
except it is executed on the host and reads from host memory instead of a
buffer.
The memory of `pCopyMemoryToImageInfo`->dstImage is accessed by the host
as if [coherent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-coherent).

**NOTE**
Because queue submissions [automatically make host memory visible to the device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-host-writes), there would not be a
need for a memory barrier before using the results of this copy operation on
the device.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCopyMemoryToImageInfo` must be a valid pointer to a valid [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_MEMORY_MAP_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCopyMemoryToImage).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md), [VkResult](VkResult.md), [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md).
