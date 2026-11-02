---
title: "VkImageFormatProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkImageFormatProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageFormatProperties - Structure specifying an image format properties

## C Specification

The `VkImageFormatProperties` structure is defined as:

```c
typedef struct VkImageFormatProperties {
    VkExtent3D            maxExtent;
    uint32_t              maxMipLevels;
    uint32_t              maxArrayLayers;
    VkSampleCountFlags    sampleCounts;
    VkDeviceSize          maxResourceSize;
} VkImageFormatProperties;
```

## Members

  * `maxExtent` are the maximum image dimensions.
    See the [Allowed Extent Values](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extentperimagetype) section
    below for how these values are constrained by `type`.
  * `maxMipLevels` is the maximum number of mipmap levels.
    `maxMipLevels` must be equal to the number of levels in the
    complete mipmap chain based on the $`maxExtent`.width$,
    $`maxExtent`.height$, and $`maxExtent`.depth$, except
    when one of the following conditions is true, in which case it may
    instead be `1`:
    * [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)::`tiling` was
     `VK_IMAGE_TILING_LINEAR`
    * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`tiling` was
     `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`
    * the [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`pNext` chain included
     a [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md) structure with a handle
     type included in the `handleTypes` member for which mipmap image
     support is not required
    * image `format` is one of the
     [formats that require a
     sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion)
    * `flags` contains `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
  * `maxArrayLayers` is the maximum number of array layers.
    `maxArrayLayers` must be no less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxImageArrayLayers`, except when one
    of the following conditions is true, in which case it may instead be
    `1`:
    * `tiling` is `VK_IMAGE_TILING_LINEAR`
    * `tiling` is `VK_IMAGE_TILING_OPTIMAL` and `type` is
     `VK_IMAGE_TYPE_3D`
    * `format` is one of the
     [formats that require a
     sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion)
  * If `tiling` is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
    `maxArrayLayers` must not be 0.
  * `sampleCounts` is a bitmask of [VkSampleCountFlagBits](VkSampleCountFlagBits.md)
    specifying all the supported sample counts for this image as described
    [below](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-supported-sample-counts).
  * `maxResourceSize` is an upper bound on the total image size in
    bytes, inclusive of all image subresources.
    Implementations may have an address space limit on total size of a
    resource, which is advertised by this property.
    `maxResourceSize` must be at least 2^31^.

## Description

**NOTE**
There is no mechanism to query the size of an image before creating it, to
compare that size against `maxResourceSize`.
If an application attempts to create an image that exceeds this limit, the
creation will fail and `vkCreateImage` will return
`VK_ERROR_OUT_OF_DEVICE_MEMORY`.
While the advertised limit must be at least 2^31^, it may not be possible
to create an image that approaches that size, particularly for
`VK_IMAGE_TYPE_1D`.

If the combination of parameters to
[vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md) is not supported by the
implementation for use in `vkCreateImage`, then all members of
`VkImageFormatProperties` will be filled with zero.

**NOTE**
Filling `VkImageFormatProperties` with zero for unsupported formats is
an exception to the usual rule that output structures have undefined:
contents on error.
This exception was unintentional, but is preserved for backwards
compatibility.

## See Also

reflink:VK_VERSION_1_0, `VkDeviceSize`, `VkExtent3D`, [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), tlink:VkSampleCountFlags, [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageFormatProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalImageFormatPropertiesNV](VkExternalImageFormatPropertiesNV.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDeviceExternalImageFormatInfo](VkPhysicalDeviceExternalImageFormatInfo.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md).
