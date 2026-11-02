---
title: "vkGetPhysicalDeviceExternalImageFormatPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceExternalImageFormatPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceExternalImageFormatPropertiesNV - Determine image capabilities compatible with external memory handle types

## C Specification

To determine the image capabilities compatible with an external memory
handle type, call:

```c
VkResult vkGetPhysicalDeviceExternalImageFormatPropertiesNV(
    VkPhysicalDevice                            physicalDevice,
    VkFormat                                    format,
    VkImageType                                 type,
    VkImageTiling                               tiling,
    VkImageUsageFlags                           usage,
    VkImageCreateFlags                          flags,
    VkExternalMemoryHandleTypeFlagsNV           externalHandleType,
    VkExternalImageFormatPropertiesNV*          pExternalImageFormatProperties);
```

## Parameters

  * `physicalDevice` is the physical device from which to query the
    image capabilities.
  * `format` is the image format, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`format`.
  * `type` is the image type, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`imageType`.
  * `tiling` is the image tiling, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`tiling`.
  * `usage` is the intended usage of the image, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`usage`.
  * `flags` is a bitmask describing additional parameters of the image,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`.
  * `externalHandleType` is either one of the bits from
    `VkExternalMemoryHandleTypeFlagBitsNV`, or 0.
  * `pExternalImageFormatProperties` is a pointer to a
    [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md) structure in which capabilities
    are returned.

## Description

If `externalHandleType` is 0,
`pExternalImageFormatProperties`->imageFormatProperties will return the
same values as a call to [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), and
the other members of `pExternalImageFormatProperties` will all be 0.
Otherwise, they are filled in as described for
[VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md).

### Valid Usage
  * 
    `externalHandleType` must not have more than one bit set

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `type` must be a valid `VkImageType` value
*  `tiling` must be a valid `VkImageTiling` value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  If `flags` is not `0`, `flags` must be a valid combination of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) values
*  If `externalHandleType` is not `0`, `externalHandleType` must be a valid combination of `VkExternalMemoryHandleTypeFlagBitsNV` values
*  `pExternalImageFormatProperties` must be a valid pointer to a [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md) structure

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

reflink:VK_NV_external_memory_capabilities, [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md), tlink:VkExternalMemoryHandleTypeFlagsNV, [VkFormat](VkFormat.md), tlink:VkImageCreateFlags, `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceExternalImageFormatPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md), [VkFormat](VkFormat.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
