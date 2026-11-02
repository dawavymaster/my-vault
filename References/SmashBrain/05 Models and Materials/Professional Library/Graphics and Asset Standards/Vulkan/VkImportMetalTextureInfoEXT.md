---
title: "VkImportMetalTextureInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMetalTextureInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMetalTextureInfoEXT - Structure that identifies Metal MTLTexture objects to use when creating a VkImage.

## C Specification

To import one or more existing Metal `MTLTexture` objects to underlie a
`VkImage` object, include one or more `VkImportMetalTextureInfoEXT`
structures in the `pNext` chain of the [VkImageCreateInfo](VkImageCreateInfo.md) structure
in a `vkCreateImage` command.

The `VkImportMetalTextureInfoEXT` structure is defined as:

```c
typedef struct VkImportMetalTextureInfoEXT {
    VkStructureType          sType;
    const void*              pNext;
    VkImageAspectFlagBits    plane;
    MTLTexture_id            mtlTexture;
} VkImportMetalTextureInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `plane` specifies the plane of the `VkImage` that the
    `id<MTLTexture>` object should be attached to.
  * `mtlTexture` is the Metal `id<MTLTexture>` object that is to
    underlie the `VkImage` plane.

## Description

The `pNext` chain must include one `VkImportMetalTextureInfoEXT`
structure for each plane in the `VkImage`.
The application must ensure that the configuration of the Metal
`id<MTLTexture>` objects is compatible with the configuration of the
`VkImage`.
Failure to do so results in undefined: behavior.

**NOTE**
Due to `id<MTLTexture>` already being backed by memory, images created with
`VkImportMetalTextureInfoEXT` in the `pNext` of the
[VkImageCreateInfo](VkImageCreateInfo.md) will be treated as bound to a VkDeviceMemory.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_METAL_TEXTURE_INFO_EXT`
*  `plane` must be a valid [VkImageAspectFlagBits](VkImageAspectFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_EXT_metal_objects, [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMetalTextureInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).
