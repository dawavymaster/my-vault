---
title: "VkNativeBufferFormatPropertiesOHOS"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkNativeBufferFormatPropertiesOHOS

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkNativeBufferFormatPropertiesOHOS - Structure describing the image format properties of an Open Harmony OS native buffer

## C Specification

To obtain format properties of an Open Harmony OS native buffer, include a
`VkNativeBufferFormatPropertiesOHOS` structure in the `pNext` chain
of the `VkNativeBufferPropertiesOHOS` structure passed to
`vkGetNativeBufferPropertiesOHOS`.
The `VkNativeBufferFormatPropertiesOHOS` structure is defined as:

```c
typedef struct VkNativeBufferFormatPropertiesOHOS {
    VkStructureType                  sType;
    void*                            pNext;
    VkFormat                         format;
    uint64_t                         externalFormat;
    VkFormatFeatureFlags             formatFeatures;
    VkComponentMapping               samplerYcbcrConversionComponents;
    VkSamplerYcbcrModelConversion    suggestedYcbcrModel;
    VkSamplerYcbcrRange              suggestedYcbcrRange;
    VkChromaLocation                 suggestedXChromaOffset;
    VkChromaLocation                 suggestedYChromaOffset;
} VkNativeBufferFormatPropertiesOHOS;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is the Vulkan format corresponding to the Open Harmony OS
    native buffer's format, or `VK_FORMAT_UNDEFINED` if there is not an
    equivalent Vulkan format.
  * `externalFormat` is an implementation-defined external format
    identifier for use with [VkExternalFormatOHOS](VkExternalFormatOHOS.md).
  * `formatFeatures` describes the capabilities of this external format
    when used with an image bound to memory imported from `buffer`.
  * `samplerYcbcrConversionComponents` represents a set of
    [VkComponentSwizzle](VkComponentSwizzle.md).
  * `suggestedYcbcrModel` represents the color model.
  * `suggestedYcbcrRange` represents the numerical value range.
  * `suggestedXChromaOffset` represents the X chroma offset.
  * `suggestedYChromaOffset` represents the Y chroma offset.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_NATIVE_BUFFER_FORMAT_PROPERTIES_OHOS`

### Structure Chaining
Extends the structure::
  * `VkNativeBufferPropertiesOHOS`

## See Also

reflink:VK_OHOS_external_memory, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), tlink:VkFormatFeatureFlags, [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkNativeBufferFormatPropertiesOHOS).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkComponentSwizzle](VkComponentSwizzle.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkFormat](VkFormat.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md).
