---
title: "VkImageFormatProperties2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkImageFormatProperties2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageFormatProperties2 - Structure specifying an image format properties

## C Specification

The `VkImageFormatProperties2` structure is defined as:

```c
typedef struct VkImageFormatProperties2 {
    VkStructureType            sType;
    void*                      pNext;
    VkImageFormatProperties    imageFormatProperties;
} VkImageFormatProperties2;
```

```c
typedef VkImageFormatProperties2 VkImageFormatProperties2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
    The `pNext` chain of `VkImageFormatProperties2` is used to allow
    the specification of additional capabilities to be returned from
    [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
  * `imageFormatProperties` is a [VkImageFormatProperties](VkImageFormatProperties.md) structure
    in which capabilities are returned.

## Description

If the combination of parameters to
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) is not supported by the
implementation for use in `vkCreateImage`, then all members of
`imageFormatProperties` will be filled with zero.

**NOTE**
Filling `imageFormatProperties` with zero for unsupported formats is an
exception to the usual rule that output structures have undefined: contents
on error.
This exception was unintentional, but is preserved for backwards
compatibility.
This exception only applies to `imageFormatProperties`, not `sType`,
`pNext`, or any structures chained from `pNext`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_FORMAT_PROPERTIES_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkAndroidHardwareBufferUsageANDROID](VkAndroidHardwareBufferUsageANDROID.md), `VkExternalImageFormatProperties`, [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md), [VkHostImageCopyDevicePerformanceQuery](VkHostImageCopyDevicePerformanceQuery.md), [VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md), `VkNativeBufferUsageOHOS`, [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md), `VkSubsampledImageFormatPropertiesEXT`, or [VkTextureLODGatherFormatPropertiesAMD](VkTextureLODGatherFormatPropertiesAMD.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkImageFormatProperties](VkImageFormatProperties.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageFormatProperties2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferUsageANDROID](VkAndroidHardwareBufferUsageANDROID.md), [VkFilterCubicImageViewImageFormatPropertiesEXT](VkFilterCubicImageViewImageFormatPropertiesEXT.md), [VkHostImageCopyDevicePerformanceQuery](VkHostImageCopyDevicePerformanceQuery.md), [VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md), [VkImageFormatProperties](VkImageFormatProperties.md), [VkSamplerYcbcrConversionImageFormatProperties](VkSamplerYcbcrConversionImageFormatProperties.md), [VkStructureType](VkStructureType.md), [VkTextureLODGatherFormatPropertiesAMD](VkTextureLODGatherFormatPropertiesAMD.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
