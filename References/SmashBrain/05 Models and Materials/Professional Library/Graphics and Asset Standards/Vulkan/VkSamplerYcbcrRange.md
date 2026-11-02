---
title: "VkSamplerYcbcrRange"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerYcbcrRange

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSamplerYcbcrRange - Range of encoded values in a color space

## C Specification

The `VkSamplerYcbcrRange` enum describes whether color components are
encoded using the full range of numerical values or whether values are
reserved for headroom and foot room.
`VkSamplerYcbcrRange` is defined as:

```c
typedef enum VkSamplerYcbcrRange {
    VK_SAMPLER_YCBCR_RANGE_ITU_FULL = 0,
    VK_SAMPLER_YCBCR_RANGE_ITU_NARROW = 1,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_RANGE_ITU_FULL_KHR = VK_SAMPLER_YCBCR_RANGE_ITU_FULL,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_RANGE_ITU_NARROW_KHR = VK_SAMPLER_YCBCR_RANGE_ITU_NARROW,
} VkSamplerYcbcrRange;
```

```c
typedef VkSamplerYcbcrRange VkSamplerYcbcrRangeKHR;

```

## Description

  * `VK_SAMPLER_YCBCR_RANGE_ITU_FULL` specifies that the full range of
    the encoded values are valid and interpreted according to the ITU "`full
    range`" quantization rules.
  * `VK_SAMPLER_YCBCR_RANGE_ITU_NARROW` specifies that headroom and foot
    room are reserved in the numerical range of encoded values, and the
    remaining values are expanded according to the ITU "`narrow range`"
    quantization rules.

The formulae for these conversions are described in the
[Sampler {YCbCr} Range
Expansion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-sampler-YCbCr-conversion-rangeexpand) section of the [Image Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures) chapter.

No range modification takes place if `ycbcrModel` is
`VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY`; the `ycbcrRange`
field of [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md) is ignored in this case.

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerYcbcrRange).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md).
