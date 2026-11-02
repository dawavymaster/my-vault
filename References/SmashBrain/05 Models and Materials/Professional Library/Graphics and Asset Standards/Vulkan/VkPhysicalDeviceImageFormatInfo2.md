---
title: "VkPhysicalDeviceImageFormatInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceImageFormatInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceImageFormatInfo2 - Structure specifying image creation parameters

## C Specification

The `VkPhysicalDeviceImageFormatInfo2` structure is defined as:

```c
typedef struct VkPhysicalDeviceImageFormatInfo2 {
    VkStructureType       sType;
    const void*           pNext;
    VkFormat              format;
    VkImageType           type;
    VkImageTiling         tiling;
    VkImageUsageFlags     usage;
    VkImageCreateFlags    flags;
} VkPhysicalDeviceImageFormatInfo2;
```

```c
typedef VkPhysicalDeviceImageFormatInfo2 VkPhysicalDeviceImageFormatInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
    The `pNext` chain of `VkPhysicalDeviceImageFormatInfo2` is used
    to provide additional image parameters to
    [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
  * `format` is a [VkFormat](VkFormat.md) value indicating the image format,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`format`.
  * `type` is a `VkImageType` value indicating the image type,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`imageType`.
  * `tiling` is a `VkImageTiling` value indicating the image tiling,
    corresponding to [VkImageCreateInfo](VkImageCreateInfo.md)::`tiling`.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) indicating the
    intended usage of the image, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`usage`.
  * `flags` is a bitmask of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) indicating
    additional parameters of the image, corresponding to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`flags`.

## Description

The members of `VkPhysicalDeviceImageFormatInfo2` correspond to the
arguments to [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), with
`sType` and `pNext` added for extensibility.

Only create flags representable in [VkImageCreateFlagBits](VkImageCreateFlagBits.md) are returned
in `flags`.
If the `pNext` chain includes a [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)
structure, all create flags are returned in
[VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)::`flags`.

Only usage flags representable in [VkImageUsageFlagBits](VkImageUsageFlagBits.md) are returned in
`usage`.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, all usage flags are returned in
[VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

### Valid Usage
  * 
    `tiling` must be `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT` if
    and only if the `pNext` chain includes
    [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md)
  * 
    If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT` and
    `flags` contains `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, then the
    `pNext` chain must include a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)
    structure with non-zero `viewFormatCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_IMAGE_FORMAT_INFO_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDataGraphOpticalFlowImageFormatInfoARM`, [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageStencilUsage2CreateInfoKHR](VkImageStencilUsage2CreateInfoKHR.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), `VkOpticalFlowImageFormatInfoNV`, [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md), [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md), `VkPhysicalDeviceImageViewImageFormatInfoEXT`, or [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `type` must be a valid `VkImageType` value
*  `tiling` must be a valid `VkImageTiling` value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  If `flags` is not `0`, `flags` must be a valid combination of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) values

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkFormat](VkFormat.md), tlink:VkImageCreateFlags, `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceImageFormatInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageStencilUsage2CreateInfoKHR](VkImageStencilUsage2CreateInfoKHR.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md), [VkPhysicalDeviceImageDrmFormatModifierInfoEXT](VkPhysicalDeviceImageDrmFormatModifierInfoEXT.md), [VkStructureType](VkStructureType.md), [VkVideoProfileListInfoKHR](VkVideoProfileListInfoKHR.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
