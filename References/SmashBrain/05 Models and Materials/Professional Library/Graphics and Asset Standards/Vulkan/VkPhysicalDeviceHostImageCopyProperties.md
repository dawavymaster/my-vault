---
title: "VkPhysicalDeviceHostImageCopyProperties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceHostImageCopyProperties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceHostImageCopyProperties - Structure enumerating image layouts supported by an implementation for host memory copies

## C Specification

The `VkPhysicalDeviceHostImageCopyProperties` structure is defined as:

```c
typedef struct VkPhysicalDeviceHostImageCopyProperties {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           copySrcLayoutCount;
    VkImageLayout*     pCopySrcLayouts;
    uint32_t           copyDstLayoutCount;
    VkImageLayout*     pCopyDstLayouts;
    uint8_t            optimalTilingLayoutUUID[VK_UUID_SIZE];
    VkBool32           identicalMemoryTypeRequirements;
} VkPhysicalDeviceHostImageCopyProperties;
```

```c
typedef VkPhysicalDeviceHostImageCopyProperties VkPhysicalDeviceHostImageCopyPropertiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

:anchor-prefix: extension-
  * `copySrcLayoutCount` is an integer related to the number of image
    layouts for host copies from images available or queried, as described
    below.
  * `pCopySrcLayouts` is a pointer to an array of [VkImageLayout](VkImageLayout.md) in
    which supported image layouts for use with host copy operations from
    images are returned.
  * `copyDstLayoutCount` is an integer related to the number of image
    layouts for host copies to images available or queried, as described
    below.
  * `pCopyDstLayouts` is a pointer to an array of [VkImageLayout](VkImageLayout.md) in
    which supported image layouts for use with host copy operations to
    images are returned.
  * `optimalTilingLayoutUUID` is an array of `VK_UUID_SIZE`
    `uint8_t` values representing a universally unique identifier for the
    implementation's swizzling layout of images created with
    `VK_IMAGE_TILING_OPTIMAL`.
  * `identicalMemoryTypeRequirements` indicates that specifying the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` flag in
    [VkImageCreateInfo](VkImageCreateInfo.md)::`usage` does not affect the memory type
    requirements of the image.

If the `VkPhysicalDeviceHostImageCopyProperties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

If `pCopyDstLayouts` is `NULL`, then the number of image layouts that
are supported in [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md)::`dstImageLayout` and
[VkCopyImageToImageInfo](VkCopyImageToImageInfo.md)::`dstImageLayout` is returned in
`copyDstLayoutCount`.
Otherwise, `copyDstLayoutCount` must be set by the application to the
number of elements in the `pCopyDstLayouts` array, and on return is
overwritten with the number of values actually written to
`pCopyDstLayouts`.
If the value of `copyDstLayoutCount` is less than the number of image
layouts that are supported, at most `copyDstLayoutCount` values will be
written to `pCopyDstLayouts`.
The implementation must include the `VK_IMAGE_LAYOUT_GENERAL` image
layout in `pCopyDstLayouts`.
If the [`unifiedImageLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayouts) feature
is supported, the implementation must include all the image layouts that
are interchangeable with `VK_IMAGE_LAYOUT_GENERAL` in
`pCopyDstLayouts`.

If `pCopySrcLayouts` is `NULL`, then the number of image layouts that
are supported in [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md)::`srcImageLayout` and
[VkCopyImageToImageInfo](VkCopyImageToImageInfo.md)::`srcImageLayout` is returned in
`copySrcLayoutCount`.
Otherwise, `copySrcLayoutCount` must be set by the application to the
number of elements in the `pCopySrcLayouts` array, and on return is
overwritten with the number of values actually written to
`pCopySrcLayouts`.
If the value of `copySrcLayoutCount` is less than the number of image
layouts that are supported, at most `copySrcLayoutCount` values will be
written to `pCopySrcLayouts`.
The implementation must include the `VK_IMAGE_LAYOUT_GENERAL` image
layout in `pCopySrcLayouts`.
If the [`unifiedImageLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayouts) feature
is supported, the implementation must include all the image layouts that
are interchangeable with `VK_IMAGE_LAYOUT_GENERAL` in
`pCopySrcLayouts`.

The `optimalTilingLayoutUUID` value can be used to ensure compatible
data layouts when using the `VK_HOST_IMAGE_COPY_MEMCPY_BIT` flag in
[vkCopyMemoryToImage](vkCopyMemoryToImage.md) and [vkCopyImageToMemory](vkCopyImageToMemory.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_HOST_IMAGE_COPY_PROPERTIES`
*  If `copySrcLayoutCount` is not `0`, and `pCopySrcLayouts` is not `NULL`, `pCopySrcLayouts` must be a valid pointer to an array of `copySrcLayoutCount` [VkImageLayout](VkImageLayout.md) values
*  If `copyDstLayoutCount` is not `0`, and `pCopyDstLayouts` is not `NULL`, `pCopyDstLayouts` must be a valid pointer to an array of `copyDstLayoutCount` [VkImageLayout](VkImageLayout.md) values

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, `VkBool32`, [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceHostImageCopyProperties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkStructureType](VkStructureType.md), [vkCopyImageToMemory](vkCopyImageToMemory.md), [vkCopyMemoryToImage](vkCopyMemoryToImage.md).
