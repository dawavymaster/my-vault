---
title: "vkGetPhysicalDeviceSparseImageFormatProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSparseImageFormatProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSparseImageFormatProperties - Retrieve properties of an image format applied to sparse images

## C Specification

`vkGetPhysicalDeviceSparseImageFormatProperties` returns an array of
`VkSparseImageFormatProperties`.
Each element describes properties for one set of image aspects that are
bound simultaneously for a `VkImage` created with the provided image
creation parameters.
This is usually one element for each aspect in the image, but for
interleaved depth/stencil images there is only one element describing the
combined aspects.

WARNING: This functionality is superseded by vkGetPhysicalDeviceSparseImageFormatProperties2. See Legacy Functionality for more information.

```c
void vkGetPhysicalDeviceSparseImageFormatProperties(
    VkPhysicalDevice                            physicalDevice,
    VkFormat                                    format,
    VkImageType                                 type,
    VkSampleCountFlagBits                       samples,
    VkImageUsageFlags                           usage,
    VkImageTiling                               tiling,
    uint32_t*                                   pPropertyCount,
    VkSparseImageFormatProperties*              pProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    sparse image format properties.
  * `format` is the image format.
  * `type` is the dimensionality of the image.
  * `samples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value specifying the
    number of samples per texel.
  * `usage` is a bitmask describing the intended usage of the image.
  * `tiling` is the tiling arrangement of the texel blocks in memory.
  * `pPropertyCount` is a pointer to an integer related to the number of
    sparse format properties available or queried, as described below.
  * `pProperties` is either `NULL` or a pointer to an array of
    `VkSparseImageFormatProperties` structures.

## Description

If `pProperties` is `NULL`, then the number of sparse format properties
available is returned in `pPropertyCount`.
Otherwise, `pPropertyCount` must point to a variable set by the
application to the number of elements in the `pProperties` array, and on
return the variable is overwritten with the number of structures actually
written to `pProperties`.
If `pPropertyCount` is less than the number of sparse format properties
available, at most `pPropertyCount` structures will be written.

If `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT` is not supported for the given
arguments, `pPropertyCount` will be zero upon return, and no data will
be written to `pProperties`.

Multiple aspects are returned for depth/stencil images that are implemented
as separate planes by the implementation.
The depth and stencil data planes each have unique
`VkSparseImageFormatProperties` data.

Depth/stencil images with depth and stencil data interleaved into a single
plane will return a single `VkSparseImageFormatProperties` structure
with the `aspectMask` set to `VK_IMAGE_ASPECT_DEPTH_BIT` |
`VK_IMAGE_ASPECT_STENCIL_BIT`.

### Valid Usage
  * 
    `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value that is
    set in [VkImageFormatProperties](VkImageFormatProperties.md)::`sampleCounts` returned by
    [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)
    or [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
    with `format`, `type`, `tiling`, and `usage` equal to
    those in this command

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `type` must be a valid `VkImageType` value
*  `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  `tiling` must be a valid `VkImageTiling` value
*  `pPropertyCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPropertyCount` is not `0`, and `pProperties` is not `NULL`, `pProperties` must be a valid pointer to an array of `pPropertyCount` `VkSparseImageFormatProperties` structures

## See Also

reflink:VK_VERSION_1_0, [VkFormat](VkFormat.md), `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkPhysicalDevice](VkPhysicalDevice.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), `VkSparseImageFormatProperties`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSparseImageFormatProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageFormatProperties](VkImageFormatProperties.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceSparseImageFormatProperties2](vkGetPhysicalDeviceSparseImageFormatProperties2.md).
