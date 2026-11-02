---
title: "VkAndroidHardwareBufferFormatProperties2ANDROID"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkAndroidHardwareBufferFormatProperties2ANDROID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAndroidHardwareBufferFormatProperties2ANDROID - Structure describing the image format properties of an Android hardware buffer

## C Specification

The format properties of an Android hardware buffer can be obtained by
including a `VkAndroidHardwareBufferFormatProperties2ANDROID` structure
in the `pNext` chain of the
`VkAndroidHardwareBufferPropertiesANDROID` structure passed to
`vkGetAndroidHardwareBufferPropertiesANDROID`.
This structure is defined as:

```c
typedef struct VkAndroidHardwareBufferFormatProperties2ANDROID {
    VkStructureType                  sType;
    void*                            pNext;
    VkFormat                         format;
    uint64_t                         externalFormat;
    VkFormatFeatureFlags2            formatFeatures;
    VkComponentMapping               samplerYcbcrConversionComponents;
    VkSamplerYcbcrModelConversion    suggestedYcbcrModel;
    VkSamplerYcbcrRange              suggestedYcbcrRange;
    VkChromaLocation                 suggestedXChromaOffset;
    VkChromaLocation                 suggestedYChromaOffset;
} VkAndroidHardwareBufferFormatProperties2ANDROID;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is the Vulkan format corresponding to the Android hardware
    buffer's format, or `VK_FORMAT_UNDEFINED` if there is not an
    equivalent Vulkan format.
  * `externalFormat` is an implementation-defined external format
    identifier for use with [VkExternalFormatANDROID](VkExternalFormatANDROID.md).
    It must not be zero.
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

The bits reported in `formatFeatures` must include the bits reported in
the corresponding fields of
[VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md)::`formatFeatures`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ANDROID_HARDWARE_BUFFER_FORMAT_PROPERTIES_2_ANDROID`

### Structure Chaining
Extends the structure::
  * `VkAndroidHardwareBufferPropertiesANDROID`

## See Also

reflink:VK_ANDROID_external_memory_android_hardware_buffer, reflink:VK_KHR_format_feature_flags2, reflink:VK_VERSION_1_3, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), tlink:VkFormatFeatureFlags2, [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAndroidHardwareBufferFormatProperties2ANDROID).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkComponentMapping](VkComponentMapping.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md).
