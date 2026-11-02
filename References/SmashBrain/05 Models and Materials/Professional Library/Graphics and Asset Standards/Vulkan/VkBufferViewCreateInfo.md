---
title: "VkBufferViewCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferViewCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferViewCreateInfo - Structure specifying parameters of a newly created buffer view

## C Specification

The `VkBufferViewCreateInfo` structure is defined as:

```c
typedef struct VkBufferViewCreateInfo {
    VkStructureType            sType;
    const void*                pNext;
    VkBufferViewCreateFlags    flags;
    VkBuffer                   buffer;
    VkFormat                   format;
    VkDeviceSize               offset;
    VkDeviceSize               range;
} VkBufferViewCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `buffer` is a `VkBuffer` on which the view will be created.
  * `format` is a [VkFormat](VkFormat.md) describing the format of the data
    elements in the buffer.
  * `offset` is an offset in bytes from the base address of the buffer.
    Accesses to the buffer view from shaders use addressing that is relative
    to this starting offset.
  * `range` is a size in bytes of the buffer view.
    If `range` is equal to `VK_WHOLE_SIZE`, the range from
    `offset` to the end of the buffer is used.
    If `VK_WHOLE_SIZE` is used and the remaining size of the buffer is
    not a multiple of the [texel block size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#texel-block-size) of
    `format`, the nearest smaller multiple is used.

## Description

The buffer view has a _buffer view usage_ identifying which descriptor types
can be created from it.
This usage
can be defined by including the [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)
structure in the `pNext` chain, and specifying the `usage` value
there.
If this structure is not included, it
is equal to the [VkBufferCreateInfo](VkBufferCreateInfo.md)::`usage` value used to create
`buffer`.

### Valid Usage
  * 
    `offset` must be less than the size of `buffer`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, `range` must be
    greater than `0`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, `range` must be
    an integer multiple of the texel block size of `format`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, the number of texel
    buffer elements given by $({lfloor}`range` / (texel block
    size){rfloor} {times} (texels per block))$ where texel block size and
    texels per block are as defined in the [Compatible Formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility) table for `format`, must be less than or equal
    to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxTexelBufferElements`
  * 
    If `range` is not equal to `VK_WHOLE_SIZE`, the sum of
    `offset` and `range` must be less than or equal to the size of
    `buffer`
  * 
    If `range` is equal to `VK_WHOLE_SIZE`, the number of texel
    buffer elements given by $({lfloor}(size - `offset`) / (texel
    block size){rfloor} {times} (texels per block))$ where size is the size
    of `buffer`, and texel block size and texels per block are as
    defined in the [Compatible Formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility) table for
    `format`, must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxTexelBufferElements`
  * 
    `buffer` must have been created with at least one of the
    `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT` or
    `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT` usage flags set
  * 
    If the [buffer view usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-views-usage) contains
    `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT`, then
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `format` must contain
    `VK_FORMAT_FEATURE_UNIFORM_TEXEL_BUFFER_BIT`
  * 
    If the [buffer view usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-views-usage) contains
    `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT`, then
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `format` must contain
    `VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_BIT`
  * 
    If `buffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    If `buffer` was created with the
    `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT` usage flag set,
    `offset` must be a multiple of the effective alignment requirement
    of `format` for `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` as
    defined by
    [`minTexelBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minTexelBufferOffsetAlignment)
  * 
    If `buffer` was created with the
    `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT` usage flag set,
    `offset` must be a multiple of the effective alignment requirement
    of `format` for `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` as
    defined by
    [`minTexelBufferOffsetAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minTexelBufferOffsetAlignment)
  * 
    If the `pNext` chain includes a
    [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) structure, its
    `exportObjectType` member must be
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_TEXTURE_BIT_EXT`
  * 
    If the `pNext` chain includes a [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md),
    its `usage` must not contain any other bit than
    `VK_BUFFER_USAGE_2_UNIFORM_TEXEL_BUFFER_BIT` or
    `VK_BUFFER_USAGE_2_STORAGE_TEXEL_BUFFER_BIT`
  * 
    If the `pNext` chain includes a [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md),
    its `usage` must be a subset of the
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`usage` specified or
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)::`usage` from
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`pNext` when creating `buffer`
  * 
    If
Vulkan 1.3 is not supported and
    the [`ycbcr2plane444Formats`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcr2plane444Formats)
    feature is not enabled, `format` must not be
    `VK_FORMAT_G8_B8R8_2PLANE_444_UNORM`,
    `VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16`,
    `VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16`, or
    `VK_FORMAT_G16_B16R16_2PLANE_444_UNORM`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_VIEW_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) or [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md)
*  `flags` must be `0`
*  `buffer` must be a valid `VkBuffer` handle
*  `format` must be a valid [VkFormat](VkFormat.md) value

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, tlink:VkBufferViewCreateFlags, `VkDeviceSize`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md), [vkCreateBufferView](vkCreateBufferView.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferViewCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkFormat](VkFormat.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [vkCreateBufferView](vkCreateBufferView.md).
