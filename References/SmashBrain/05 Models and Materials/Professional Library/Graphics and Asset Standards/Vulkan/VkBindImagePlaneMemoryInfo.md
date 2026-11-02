---
title: "VkBindImagePlaneMemoryInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindImagePlaneMemoryInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBindImagePlaneMemoryInfo - Structure specifying how to bind an image plane to memory

## C Specification

In order to bind _planes_ of a _disjoint image_, add a
`VkBindImagePlaneMemoryInfo` structure to the `pNext` chain of
[VkBindImageMemoryInfo](VkBindImageMemoryInfo.md).

The `VkBindImagePlaneMemoryInfo` structure is defined as:

```c
typedef struct VkBindImagePlaneMemoryInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkImageAspectFlagBits    planeAspect;
} VkBindImagePlaneMemoryInfo;
```

```c
typedef VkBindImagePlaneMemoryInfo VkBindImagePlaneMemoryInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `planeAspect` is a [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value specifying the
    aspect of the disjoint image plane to bind.

## Description

### Valid Usage
  * 
    If the image's `tiling` is `VK_IMAGE_TILING_LINEAR` or
    `VK_IMAGE_TILING_OPTIMAL`, then `planeAspect` must be a single
    valid [multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bit
  * 
    If the image's `tiling` is
    `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then `planeAspect`
    must be a single valid _memory plane_ for the image (that is,
    `planeAspect` must specify a plane index that is less than the
    [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierPlaneCount`
    associated with the image's `format` and
    `VkImageDrmFormatModifierPropertiesEXT`::`drmFormatModifier`)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_IMAGE_PLANE_MEMORY_INFO`
*  `planeAspect` must be a valid [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md)

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindImagePlaneMemoryInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkStructureType](VkStructureType.md).
