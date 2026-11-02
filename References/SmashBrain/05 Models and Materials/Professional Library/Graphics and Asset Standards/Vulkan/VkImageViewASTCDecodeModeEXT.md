---
title: "VkImageViewASTCDecodeModeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewASTCDecodeModeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewASTCDecodeModeEXT - Structure describing the ASTC decode mode for an image view

## C Specification

If the `pNext` chain includes a `VkImageViewASTCDecodeModeEXT`
structure, then that structure includes a parameter specifying the decode
mode for image views using ASTC compressed formats.

The `VkImageViewASTCDecodeModeEXT` structure is defined as:

```c
typedef struct VkImageViewASTCDecodeModeEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkFormat           decodeMode;
} VkImageViewASTCDecodeModeEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `decodeMode` is the intermediate format used to decode ASTC
    compressed formats.

## Description

### Valid Usage
  * 
    `decodeMode` must be one of `VK_FORMAT_R16G16B16A16_SFLOAT`,
    `VK_FORMAT_R8G8B8A8_UNORM`, or
    `VK_FORMAT_E5B9G9R9_UFLOAT_PACK32`
  * 
    If the [`decodeModeSharedExponent`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-astc-decodeModeSharedExponent) feature is not enabled,
    `decodeMode` must not be `VK_FORMAT_E5B9G9R9_UFLOAT_PACK32`
  * 
    If `decodeMode` is `VK_FORMAT_R8G8B8A8_UNORM`, the image view
    must not include blocks using any of the ASTC HDR modes
  * 
    `format` of the image view must be one of the
    [ASTC Compressed Image Formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#appendix-compressedtex-astc)

If `format` uses sRGB encoding then the `decodeMode` has no effect.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_ASTC_DECODE_MODE_EXT`
*  `decodeMode` must be a valid [VkFormat](VkFormat.md) value

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_EXT_astc_decode_mode, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewASTCDecodeModeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md).
