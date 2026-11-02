---
title: "VkScreenBufferFormatPropertiesQNX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkScreenBufferFormatPropertiesQNX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkScreenBufferFormatPropertiesQNX - Structure describing the image format properties of a QNX Screen buffer

## C Specification

To obtain format properties of a QNX Screen buffer, include a
`VkScreenBufferFormatPropertiesQNX` structure in the `pNext` chain
of the `VkScreenBufferPropertiesQNX` structure passed to
`vkGetScreenBufferPropertiesQNX`.
This structure is defined as:

```c
typedef struct VkScreenBufferFormatPropertiesQNX {
    VkStructureType                  sType;
    void*                            pNext;
    VkFormat                         format;
    uint64_t                         externalFormat;
    uint64_t                         screenUsage;
    VkFormatFeatureFlags             formatFeatures;
    VkComponentMapping               samplerYcbcrConversionComponents;
    VkSamplerYcbcrModelConversion    suggestedYcbcrModel;
    VkSamplerYcbcrRange              suggestedYcbcrRange;
    VkChromaLocation                 suggestedXChromaOffset;
    VkChromaLocation                 suggestedYChromaOffset;
} VkScreenBufferFormatPropertiesQNX;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is the Vulkan format corresponding to the Screen buffer's
    format or `VK_FORMAT_UNDEFINED` if there is not an equivalent Vulkan
    format.
  * `externalFormat` is an implementation-defined external format
    identifier for use with [VkExternalFormatQNX](VkExternalFormatQNX.md).
    It must not be zero.
  * `screenUsage` is an implementation-defined external usage identifier
    for the QNX Screen buffer.
  * `formatFeatures` describes the capabilities of this external format
    when used with an image bound to memory imported from `buffer`.
  * `samplerYcbcrConversionComponents` is the component swizzle that
    should be used in [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md).
  * `suggestedYcbcrModel` is a suggested color model to use in the
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md).
  * `suggestedYcbcrRange` is a suggested numerical value range to use in
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md).
  * `suggestedXChromaOffset` is a suggested X chroma offset to use in
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md).
  * `suggestedYChromaOffset` is a suggested Y chroma offset to use in
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md).

## Description

If the QNX Screen buffer has one of the formats listed in the
[QNX Screen Format Equivalence
table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-qnx-screen-buffer-formats), then `format` must have the equivalent Vulkan format listed in
the table.
Otherwise, `format` may be `VK_FORMAT_UNDEFINED`, indicating the
QNX Screen buffer can only be used with an external format.
The `formatFeatures` member must include
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT` and should include
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT` and
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SCREEN_BUFFER_FORMAT_PROPERTIES_QNX`

### Structure Chaining
Extends the structure::
  * `VkScreenBufferPropertiesQNX`

## See Also

reflink:VK_QNX_external_memory_screen_buffer, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), tlink:VkFormatFeatureFlags, [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkScreenBufferFormatPropertiesQNX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkFormat](VkFormat.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md).
