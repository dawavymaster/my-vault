---
title: "VkImageViewSlicedCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewSlicedCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewSlicedCreateInfoEXT - Specify the subset of 3D slices of an image view

## C Specification

The range of 3D slices for the created image view can be restricted to a
subset of the parent image's Z range by adding a
`VkImageViewSlicedCreateInfoEXT` structure to the `pNext` chain of
[VkImageViewCreateInfo](VkImageViewCreateInfo.md).

The `VkImageViewSlicedCreateInfoEXT` structure is defined as:

```c
typedef struct VkImageViewSlicedCreateInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           sliceOffset;
    uint32_t           sliceCount;
} VkImageViewSlicedCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sliceOffset` is the Z-offset for the first 3D slice accessible to
    the image view.
  * `sliceCount` is the number of 3D slices accessible to the image
    view.

## Description

When this structure is chained to [VkImageViewCreateInfo](VkImageViewCreateInfo.md) the
`sliceOffset` field is treated as a Z-offset for the sliced view and
`sliceCount` specifies the range.
Shader accesses using a Z coordinate of 0 will access the depth slice
corresponding to `sliceOffset` in the image, and in a shader, the
maximum in-bounds Z coordinate for the view is $`sliceCount` - 1$.

A sliced 3D view must only be used with a single mip level.
The slice coordinates are integer coordinates within the
`subresourceRange`.baseMipLevel used to create the image view.

The effective view depth is equal to `extent`.depth used to create the
`image` for this view adjusted by `subresourceRange`.baseMipLevel as
specified in [Image Mip Level Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing).

Shader access to this image view is only affected by
`VkImageViewSlicedCreateInfoEXT` if it uses a descriptor of type
`VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`.
For access using any other descriptor type, the contents of
`VkImageViewSlicedCreateInfoEXT` are ignored; instead, `sliceOffset`
is treated as being equal to 0, and `sliceCount` is treated as being
equal to `VK_REMAINING_3D_SLICES_EXT`.

### Valid Usage
  * 
    `sliceOffset` must be less than the effective view depth as
    specified in [Image Mip Level Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing)
  * 
    If `sliceCount` is not `VK_REMAINING_3D_SLICES_EXT`, it must be
    non-zero and $`sliceOffset` {plus} `sliceCount`$ must be
    less than or equal to the effective view depth as specified in
    [Image Mip Level Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing)
  * 
    `image` must have been created with `imageType` equal to
    `VK_IMAGE_TYPE_3D`
  * 
    `viewType` must be `VK_IMAGE_VIEW_TYPE_3D`
  * 
    The image view must reference exactly 1 mip level
  * 
    The [imageSlicedViewOf3D](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageSlicedViewOf3D) feature must
    be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_SLICED_CREATE_INFO_EXT`

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_EXT_image_sliced_view_of_3d, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewSlicedCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md).
