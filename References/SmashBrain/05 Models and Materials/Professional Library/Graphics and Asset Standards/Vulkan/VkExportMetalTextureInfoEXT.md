---
title: "VkExportMetalTextureInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkExportMetalTextureInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportMetalTextureInfoEXT - Structure that identifies a VkImage, VkImageView, or VkBufferView object and corresponding Metal MTLTexture object

## C Specification

To export a Metal `MTLTexture` object underlying a `VkImage`,
`VkImageView`, or `VkBufferView` object, include a
`VkExportMetalTextureInfoEXT` structure in the `pNext` chain of the
`pMetalObjectsInfo` parameter of a `vkExportMetalObjectsEXT` call.

The `VkExportMetalTextureInfoEXT` structure is defined as:

```c
typedef struct VkExportMetalTextureInfoEXT {
    VkStructureType          sType;
    const void*              pNext;
    VkImage                  image;
    VkImageView              imageView;
    VkBufferView             bufferView;
    VkImageAspectFlagBits    plane;
    MTLTexture_id            mtlTexture;
} VkExportMetalTextureInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `image` is dlink:VK_NULL_HANDLE or a `VkImage`.
  * `imageView` is dlink:VK_NULL_HANDLE or a `VkImageView`.
  * `bufferView` is dlink:VK_NULL_HANDLE or a `VkBufferView`.
  * `plane` specifies the plane of a multi-planar `VkImage` or
    `VkImageView`.
  * `mtlTexture` is the Metal `id<MTLTexture>` object underlying the
    `VkImage`, `VkImageView`, or `VkBufferView` object in
    `image`, `imageView`, or `bufferView`, respectively, at the
    plane indicated in `plane`.
    The implementation will return the `MTLTexture` in this member, or it
    will return `NULL` if no `MTLTexture` could be found underlying the
    `VkImage`, `VkImageView`, or `VkBufferView` object, at the
    plane indicated in `plane`.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_METAL_TEXTURE_INFO_EXT`
*  If `image` is not dlink:VK_NULL_HANDLE, `image` must be a valid `VkImage` handle
*  If `imageView` is not dlink:VK_NULL_HANDLE, `imageView` must be a valid `VkImageView` handle
*  If `bufferView` is not dlink:VK_NULL_HANDLE, `bufferView` must be a valid `VkBufferView` handle
*  `plane` must be a valid [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value
*  Each of `bufferView`, `image`, and `imageView` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * `VkExportMetalObjectsInfoEXT`

## See Also

reflink:VK_EXT_metal_objects, `VkBufferView`, `VkImage`, [VkImageAspectFlagBits](VkImageAspectFlagBits.md), `VkImageView`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportMetalTextureInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkStructureType](VkStructureType.md).
