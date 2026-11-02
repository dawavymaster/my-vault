---
title: "vkGetPhysicalDeviceImageFormatProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceImageFormatProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceImageFormatProperties - Lists physical device's image format capabilities

## C Specification

To query additional capabilities specific to image types, call:

WARNING: This functionality is superseded by vkGetPhysicalDeviceImageFormatProperties2. See Legacy Functionality for more information.

```c
VkResult vkGetPhysicalDeviceImageFormatProperties(
    VkPhysicalDevice                            physicalDevice,
    VkFormat                                    format,
    VkImageType                                 type,
    VkImageTiling                               tiling,
    VkImageUsageFlags                           usage,
    VkImageCreateFlags                          flags,
    VkImageFormatProperties*                    pImageFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    image capabilities.
  * `format` is a [VkFormat](VkFormat.md) value specifying the image format,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`format`.
  * `type` is a `VkImageType` value specifying the image type,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`imageType`.
  * `tiling` is a `VkImageTiling` value specifying the image tiling,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`tiling`.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) specifying the
    intended usage of the image, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`usage`.
  * `flags` is a bitmask of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) specifying
    additional parameters of the image, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`.
  * `pImageFormatProperties` is a pointer to a
    [VkImageFormatProperties](VkImageFormatProperties.md) structure in which capabilities are
    returned.

## Description

The `format`, `type`, `tiling`, `usage`, and `flags`
parameters correspond to parameters that would be consumed by
`vkCreateImage` (as members of [VkImageCreateInfo](VkImageCreateInfo.md)).

If `format` is not a supported image format, or if the combination of
`format`, `type`, `tiling`, `usage`, and `flags` is not
supported for images, then `vkGetPhysicalDeviceImageFormatProperties`
returns `VK_ERROR_FORMAT_NOT_SUPPORTED`.

The limitations on an image format that are reported by
`vkGetPhysicalDeviceImageFormatProperties` have the following property:
if `usage1` and `usage2` of type tlink:VkImageUsageFlags are such that
the bits set in `usage1` are a subset of the bits set in `usage2`, and
`flags1` and `flags2` of type tlink:VkImageCreateFlags are such that
the bits set in `flags1` are a subset of the bits set in `flags2`,
then the limitations for `usage1` and `flags1` must be no more strict
than the limitations for `usage2` and `flags2`, for all values of
`format`, `type`, and `tiling`.

If the [`hostImageCopy`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-hostImageCopy) feature is supported,
and:

    * `usage` includes `VK_IMAGE_USAGE_SAMPLED_BIT`, and
    * `flags` does not include any of
     `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
     `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
     `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`

Then the result of calls to `vkGetPhysicalDeviceImageFormatProperties`
with identical parameters except for the inclusion of
`VK_IMAGE_USAGE_HOST_TRANSFER_BIT` in `usage` must be identical.

### Valid Usage
  * 
    `tiling` must not be `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `type` must be a valid `VkImageType` value
*  `tiling` must be a valid `VkImageTiling` value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  If `flags` is not `0`, `flags` must be a valid combination of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) values
*  `pImageFormatProperties` must be a valid pointer to a [VkImageFormatProperties](VkImageFormatProperties.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_FORMAT_NOT_SUPPORTED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkFormat](VkFormat.md), tlink:VkImageCreateFlags, [VkImageFormatProperties](VkImageFormatProperties.md), `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceImageFormatProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageFormatProperties](VkImageFormatProperties.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
