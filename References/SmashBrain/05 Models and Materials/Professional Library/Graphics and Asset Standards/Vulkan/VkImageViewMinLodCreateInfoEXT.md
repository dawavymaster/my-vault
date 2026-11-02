---
title: "VkImageViewMinLodCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewMinLodCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewMinLodCreateInfoEXT - Structure describing the minimum LOD of an image view

## C Specification

The `VkImageViewMinLodCreateInfoEXT` structure is defined as:

```c
typedef struct VkImageViewMinLodCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    float              minLod;
} VkImageViewMinLodCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `minLod` is the value to clamp the minimum LOD accessible by this
    `VkImageView`.

## Description

If the `pNext` chain includes a `VkImageViewMinLodCreateInfoEXT`
structure, then that structure includes a parameter specifying a value to
clamp the minimum LOD value during [Image
Level(s) Selection](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-image-level-selection), [Texel Gathering](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-gather) and
[Integer Texel Coordinate
Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-integer-coordinate-operations).

If the image view contains `VkImageViewMinLodCreateInfoEXT` and it is
used as part of a sampling operation:

$minLodFloat~imageView~ = `minLod`$

otherwise:

$minLodFloat~imageView~ = 0.0$

An integer variant of this parameter is also defined for sampling operations
which access integer mipmap levels:

$minLodInteger~imageView~ = {lfloor}minLodFloat~imageView~{rfloor}$

### Valid Usage
  * 
    If the [`minLod`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-minLod) feature is not enabled,
    `minLod` must be `0.0`
  * 
    `minLod` must be less than or equal to the index of the last mipmap
    level accessible to the view

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_MIN_LOD_CREATE_INFO_EXT`

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_EXT_image_view_min_lod, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewMinLodCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md).
