---
title: "VkSamplerYcbcrModelConversion"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerYcbcrModelConversion

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSamplerYcbcrModelConversion - Color model component of a color space

## C Specification

`VkSamplerYcbcrModelConversion` defines the conversion from the source
color model to the shader color model.
Possible values are:

```c
typedef enum VkSamplerYcbcrModelConversion {
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY = 0,
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_IDENTITY = 1,
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_709 = 2,
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_601 = 3,
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_2020 = 4,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY_KHR = VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_IDENTITY_KHR = VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_IDENTITY,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_709_KHR = VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_709,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_601_KHR = VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_601,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_2020_KHR = VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_2020,
} VkSamplerYcbcrModelConversion;
```

```c
typedef VkSamplerYcbcrModelConversion VkSamplerYcbcrModelConversionKHR;

```

## Description

  * `VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY` specifies that the
    input values to the conversion are unmodified.
  * `VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_IDENTITY` specifies no
    model conversion but the inputs are range expanded as for {YCbCr}.
  * `VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_709` specifies the color
    model conversion from {YCbCr} to {RGBprime} defined in BT.709 and
    described in the "`BT.709 {YCbCr} conversion`" section of the
    [Khronos Data Format Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).
  * `VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_601` specifies the color
    model conversion from {YCbCr} to {RGBprime} defined in BT.601 and
    described in the "`BT.601 {YCbCr} conversion`" section of the
    [Khronos Data Format Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).
  * `VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_2020` specifies the color
    model conversion from {YCbCr} to {RGBprime} defined in BT.2020 and
    described in the "`BT.2020 {YCbCr} conversion`" section of the
    [Khronos Data Format Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).

In the etext:VK_SAMPLER_YCBCR_MODEL_CONVERSION_YCBCR_* color models, for the
input to the sampler {YCbCr} range expansion and model conversion:

  * the Y (Y{prime} luma) component corresponds to the G component of an RGB
    image.
  * the CB (C~B~ or "`U`" blue color difference) component corresponds to
    the B component of an RGB image.
  * the CR (C~R~ or "`V`" red color difference) component corresponds to the
    R component of an RGB image.
  * the alpha component, if present, is not modified by color model
    conversion.

These rules reflect the mapping of components after the component swizzle
operation (controlled by
[VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)::`components`).

**NOTE**
For example, a "`YUVA`" 32-bit format comprising four 8-bit components can
be implemented as `VK_FORMAT_R8G8B8A8_UNORM` with a component mapping:

  * `components`.a = `VK_COMPONENT_SWIZZLE_IDENTITY`
  * `components`.r = `VK_COMPONENT_SWIZZLE_B`
  * `components`.g = `VK_COMPONENT_SWIZZLE_R`
  * `components`.b = `VK_COMPONENT_SWIZZLE_G`

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerYcbcrModelConversion).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAndroidHardwareBufferFormatProperties2ANDROID](VkAndroidHardwareBufferFormatProperties2ANDROID.md), [VkAndroidHardwareBufferFormatPropertiesANDROID](VkAndroidHardwareBufferFormatPropertiesANDROID.md), [VkBufferCollectionPropertiesFUCHSIA](VkBufferCollectionPropertiesFUCHSIA.md), [VkNativeBufferFormatPropertiesOHOS](VkNativeBufferFormatPropertiesOHOS.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkScreenBufferFormatPropertiesQNX](VkScreenBufferFormatPropertiesQNX.md).
