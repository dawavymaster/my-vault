---
title: "VkBufferCollectionPropertiesFUCHSIA"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferCollectionPropertiesFUCHSIA

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferCollectionPropertiesFUCHSIA - Structure specifying the negotiated format chosen by Sysmem

## C Specification

The `VkBufferCollectionPropertiesFUCHSIA` structure is defined as:

```c
typedef struct VkBufferCollectionPropertiesFUCHSIA {
    VkStructureType                  sType;
    void*                            pNext;
    uint32_t                         memoryTypeBits;
    uint32_t                         bufferCount;
    uint32_t                         createInfoIndex;
    uint64_t                         sysmemPixelFormat;
    VkFormatFeatureFlags             formatFeatures;
    VkSysmemColorSpaceFUCHSIA        sysmemColorSpaceIndex;
    VkComponentMapping               samplerYcbcrConversionComponents;
    VkSamplerYcbcrModelConversion    suggestedYcbcrModel;
    VkSamplerYcbcrRange              suggestedYcbcrRange;
    VkChromaLocation                 suggestedXChromaOffset;
    VkChromaLocation                 suggestedYChromaOffset;
} VkBufferCollectionPropertiesFUCHSIA;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure
  * `memoryTypeBits` is a bitmask containing one bit set for every
    memory type which the buffer collection can be imported as buffer
    collection
  * `bufferCount` is the number of buffers in the collection
  * `createInfoIndex` as described in [Sysmem chosen create infos](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sysmem-chosen-create-infos)
  * `sysmemPixelFormat` is the Sysmem `PixelFormatType` as defined in
    `fuchsia.sysmem/image_formats.fidl`
  * `formatFeatures` is a bitmask of [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md)
    shared by the buffer collection
  * `sysmemColorSpaceIndex` is a `VkSysmemColorSpaceFUCHSIA` struct
    specifying the color space
  * `samplerYcbcrConversionComponents` is a [VkComponentMapping](VkComponentMapping.md)
    structure specifying the component mapping
  * `suggestedYcbcrModel` is a [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md) value
    specifying the suggested {YCbCr} model
  * `suggestedYcbcrRange` is a [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md) value
    specifying the suggested {YCbCr} range
  * `suggestedXChromaOffset` is a `VkChromaLocation` value
    specifying the suggested X chroma offset
  * `suggestedYChromaOffset` is a `VkChromaLocation` value
    specifying the suggested Y chroma offset

## Description

`sysmemColorSpace` is only set for image-based buffer collections where
the constraints were specified using [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md) in
a call to [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md).

For image-based buffer collections, `createInfoIndex` will identify both
the [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md)::`pImageCreateInfos` element and
the [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md)::`pFormatConstraints` element
chosen by Sysmem when [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md) was
called.
The value of `sysmemColorSpaceIndex` will be an index to one of the
color spaces provided in the
[VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md)::`pColorSpaces` array.

The implementation must have `formatFeatures` with all bits set that
were set in
[VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md)::`requiredFormatFeatures`, by
the call to [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md), at
`createInfoIndex` (other bits could be set as well).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_COLLECTION_PROPERTIES_FUCHSIA`
*  `pNext` must be `NULL`

## See Also

reflink:VK_FUCHSIA_buffer_collection, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), tlink:VkFormatFeatureFlags, [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md), `VkSysmemColorSpaceFUCHSIA`, [vkGetBufferCollectionPropertiesFUCHSIA](vkGetBufferCollectionPropertiesFUCHSIA.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferCollectionPropertiesFUCHSIA).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkFormatFeatureFlagBits](VkFormatFeatureFlagBits.md), [VkImageConstraintsInfoFUCHSIA](VkImageConstraintsInfoFUCHSIA.md), [VkImageFormatConstraintsInfoFUCHSIA](VkImageFormatConstraintsInfoFUCHSIA.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md), [vkGetBufferCollectionPropertiesFUCHSIA](vkGetBufferCollectionPropertiesFUCHSIA.md), [vkSetBufferCollectionImageConstraintsFUCHSIA](vkSetBufferCollectionImageConstraintsFUCHSIA.md).
