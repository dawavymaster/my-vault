---
title: "VkImageFormatConstraintsInfoFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageFormatConstraintsInfoFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageFormatConstraintsInfoFUCHSIA - Structure image-based buffer collection constraints

## C Specification

The `VkImageFormatConstraintsInfoFUCHSIA` structure is defined as:

```c
typedef struct VkImageFormatConstraintsInfoFUCHSIA {
    VkStructureType                         sType;
    const void*                             pNext;
    VkImageCreateInfo                       imageCreateInfo;
    VkFormatFeatureFlags                    requiredFormatFeatures;
    VkImageFormatConstraintsFlagsFUCHSIA    flags;
    uint64_t                                sysmemPixelFormat;
    uint32_t                                colorSpaceCount;
    const VkSysmemColorSpaceFUCHSIA*        pColorSpaces;
} VkImageFormatConstraintsInfoFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure
  * `imageCreateInfo` is the [VkImageCreateInfo](VkImageCreateInfo.md) used to create a
    `VkImage` that is to use memory from the
    `VkBufferCollectionFUCHSIA`
  * `requiredFormatFeatures` is a bitmask of
    [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) specifying required features of the
    buffers in the buffer collection
  * `flags` is reserved for future use
  * `sysmemPixelFormat` is a `PixelFormatType` value from the
    `fuchsia.sysmem/image_formats.fidl` FIDL interface
  * `colorSpaceCount` is the element count of `pColorSpaces`
  * `pColorSpaces` is a pointer to an array of
    `VkSysmemColorSpaceFUCHSIA` structs of size `colorSpaceCount`

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_FORMAT_CONSTRAINTS_INFO_FUCHSIA`
*  `pNext` must be `NULL`
*  `imageCreateInfo` must be a valid [VkImageCreateInfo](VkImageCreateInfo.md) structure
*  `requiredFormatFeatures` must be a valid combination of [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md) values
*  `flags` must be `0`
*  `pColorSpaces` must be a valid pointer to an array of `colorSpaceCount` valid `VkSysmemColorSpaceFUCHSIA` structures
*  `colorSpaceCount` must be greater than `0`

## See Also

reflink:VK_FUCHSIA_buffer_collection, tlink:VkFormatFeatureFlags, [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkImageCreateInfo](VkImageCreateInfo.md), tlink:VkImageFormatConstraintsFlagsFUCHSIA, [VkStructureType](VkStructureType.md), `VkSysmemColorSpaceFUCHSIA`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageFormatConstraintsInfoFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).
