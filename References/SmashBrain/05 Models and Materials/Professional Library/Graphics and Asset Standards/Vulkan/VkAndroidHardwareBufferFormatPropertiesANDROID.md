---
title: "VkAndroidHardwareBufferFormatPropertiesANDROID"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkAndroidHardwareBufferFormatPropertiesANDROID

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAndroidHardwareBufferFormatPropertiesANDROID - Structure describing the image format properties of an Android hardware buffer

## C Specification

To obtain format properties of an Android hardware buffer, include a
`VkAndroidHardwareBufferFormatPropertiesANDROID` structure in the
`pNext` chain of the `VkAndroidHardwareBufferPropertiesANDROID`
structure passed to `vkGetAndroidHardwareBufferPropertiesANDROID`.
This structure is defined as:

```c
typedef struct VkAndroidHardwareBufferFormatPropertiesANDROID {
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
} VkAndroidHardwareBufferFormatPropertiesANDROID;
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

If the Android hardware buffer has one of the formats listed in the
[Format Equivalence
table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-formats), then `format` must have the equivalent Vulkan format listed in
the table.
Otherwise, `format` may be `VK_FORMAT_UNDEFINED`, indicating the
Android hardware buffer can only be used with an external format.

The `formatFeatures` member must include
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT` and at least one of
`VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT` or
`VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT`, and should include
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT` and
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`.

**NOTE**
The `formatFeatures` member only indicates the features available when
using an
[external-format
image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats) created from the Android hardware buffer.
Images from Android hardware buffers with a format other than
`VK_FORMAT_UNDEFINED` are subject to the format capabilities obtained
from [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), and
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) with appropriate parameters.
These sets of features are independent of each other, e.g. the external
format will support sampler {YCbCr} conversion even if the non-external
format does not, and rendering directly to the external format will not be
supported even if the non-external format does support this.

Android hardware buffers with the same external format must have the same
support for `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT`,
`VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT`,
`VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT`,
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`,
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT`,
and
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`
in `formatFeatures`.
Other format features may differ between Android hardware buffers that have
the same external format.
This allows applications to use the same `VkSamplerYcbcrConversion`
object (and samplers and pipelines created from them) for any Android
hardware buffers that have the same external format.

If `format` is not `VK_FORMAT_UNDEFINED`, then the value of
`samplerYcbcrConversionComponents` must be valid when used as the
`components` member of [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md) with
that format.
If `format` is `VK_FORMAT_UNDEFINED`, all members of
`samplerYcbcrConversionComponents` must be the
[identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings).

Implementations may not always be able to determine the color model,
numerical range, or chroma offsets of the image contents, so the values in
`VkAndroidHardwareBufferFormatPropertiesANDROID` are only suggestions.
Applications should treat these values as sensible defaults to use in the
absence of more reliable information obtained through some other means.
If the underlying physical device is also usable via OpenGL ES with the
{GLregistry}/OES/OES_EGL_image_external.txt[`GL_OES_EGL_image_external`]
extension, the implementation should suggest values that will produce
similar sampled values as would be obtained by sampling the same external
image via `samplerExternalOES` in OpenGL ES using equivalent sampler
parameters.

**NOTE**
Since
{GLregistry}/OES/OES_EGL_image_external.txt[`GL_OES_EGL_image_external`]
does not require the same sampling and conversion calculations as Vulkan
does, achieving identical results between APIs may not be possible on some
implementations.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ANDROID_HARDWARE_BUFFER_FORMAT_PROPERTIES_ANDROID`

### Structure Chaining
Extends the structure::
  * `VkAndroidHardwareBufferPropertiesANDROID`

## See Also

reflink:VK_ANDROID_external_memory_android_hardware_buffer, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), tlink:VkFormatFeatureFlags, [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAndroidHardwareBufferFormatPropertiesANDROID).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
