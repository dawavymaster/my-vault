---
title: "vkCopyImageToImage"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCopyImageToImage

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCopyImageToImage - Copy image data using the host

## C Specification

To copy data from an image object to another image object using the host,
call:

```c
VkResult vkCopyImageToImage(
    VkDevice                                    device,
    const VkCopyImageToImageInfo*               pCopyImageToImageInfo);
```

```c
VkResult vkCopyImageToImageEXT(
    VkDevice                                    device,
    const VkCopyImageToImageInfo*               pCopyImageToImageInfo);
```

## Parameters

  * `device` is the device which owns
    `pCopyImageToImageInfo`->srcImage and
    `pCopyImageToImageInfo`->dstImage.
  * `pCopyImageToImageInfo` is a pointer to a
    [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md) structure describing the copy parameters.

## Description

This command is functionally similar to `vkCmdCopyImage2`, except it is
executed on the host.
The memory of `pCopyImageToImageInfo`->srcImage and
`pCopyImageToImageInfo`->dstImage is accessed by the host as if
[coherent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-coherent).

**NOTE**
If the device has written to the memory of
`pCopyImageToImageInfo`->srcImage, it is not automatically made
available to the host.
Before this copy command can be called, a memory barrier for this image
must have been issued on the device with the second
[synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) including
`VK_PIPELINE_STAGE_HOST_BIT` and `VK_ACCESS_HOST_READ_BIT`.

Because queue submissions [automatically make host memory visible to the device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-host-writes), there would not be a
need for a memory barrier before using the results of this copy operation in
`pCopyImageToImageInfo`->dstImage on the device.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCopyImageToImageInfo` must be a valid pointer to a valid [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md) structure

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

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCopyImageToImage).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkResult](VkResult.md).
