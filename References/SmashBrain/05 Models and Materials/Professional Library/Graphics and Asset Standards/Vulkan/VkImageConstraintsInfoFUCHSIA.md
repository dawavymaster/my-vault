---
title: "VkImageConstraintsInfoFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageConstraintsInfoFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageConstraintsInfoFUCHSIA - Structure of image-based buffer collection constraints

## C Specification

The `VkImageConstraintsInfoFUCHSIA` structure is defined as:

```c
typedef struct VkImageConstraintsInfoFUCHSIA {
    VkStructureType                               sType;
    const void*                                   pNext;
    uint32_t                                      formatConstraintsCount;
    const VkImageFormatConstraintsInfoFUCHSIA*    pFormatConstraints;
    VkBufferCollectionConstraintsInfoFUCHSIA      bufferCollectionConstraints;
    VkImageConstraintsInfoFlagsFUCHSIA            flags;
} VkImageConstraintsInfoFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `formatConstraintsCount` is the number of elements in
    `pFormatConstraints`.
  * `pFormatConstraints` is a pointer to an array of
    [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md) structures of size
    `formatConstraintsCount` that is used to further constrain buffer
    collection format selection for image-based buffer collections.
  * `bufferCollectionConstraints` is a
    [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md) structure used to supply
    parameters for the negotiation and allocation for buffer-based buffer
    collections.
  * `flags` is a `VkImageConstraintsInfoFlagBitsFUCHSIA` value
    specifying hints about the type of memory Sysmem should allocate for the
    buffer collection.

## Description

### Valid Usage
  * 
    All elements of `pFormatConstraints` must have at least one bit set
    in its
    [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md)::`requiredFormatFeatures`
  * 
    If `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_SAMPLED_BIT`, then
    `pFormatConstraints`->requiredFormatFeatures must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`
  * 
    If `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_STORAGE_BIT`, then
    `pFormatConstraints`->requiredFormatFeatures must contain
    `VK_FORMAT_FEATURE_STORAGE_IMAGE_BIT`
  * 
    If `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`, then
    `pFormatConstraints`->requiredFormatFeatures must contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
  * 
    If `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, then
    `pFormatConstraints`->requiredFormatFeatures must contain
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`, then
    `pFormatConstraints`->requiredFormatFeatures must contain at least
    one of `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If the [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature is enabled, and
    `pFormatConstraints`->imageCreateInfo->usage contains
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`, then
    `pFormatConstraints`->requiredFormatFeatures must contain
    `VK_FORMAT_FEATURE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_CONSTRAINTS_INFO_FUCHSIA`
*  `pNext` must be `NULL`
*  `pFormatConstraints` must be a valid pointer to an array of `formatConstraintsCount` valid [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md) structures
*  `bufferCollectionConstraints` must be a valid [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md) structure
*  If `flags` is not `0`, `flags` must be a valid combination of `VkImageConstraintsInfoFlagBitsFUCHSIA` values
*  `formatConstraintsCount` must be greater than `0`

## See Also

reflink:VK_FUCHSIA_buffer_collection, [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md), tlink:VkImageConstraintsInfoFlagsFUCHSIA, [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md), [VkStructureType](VkStructureType.md), [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageConstraintsInfoFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCollectionConstraintsInfoFUCHSIA](VkBufferCollectionConstraintsInfoFUCHSIA.md), [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md), [VkStructureType](VkStructureType.md), [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md).
