---
title: "VkSamplerYcbcrConversionCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerYcbcrConversionCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSamplerYcbcrConversionCreateInfo - Structure specifying the parameters of the newly created conversion

## C Specification

The `VkSamplerYcbcrConversionCreateInfo` structure is defined as:

```c
typedef struct VkSamplerYcbcrConversionCreateInfo {
    VkStructureType                  sType;
    const void*                      pNext;
    VkFormat                         format;
    VkSamplerYcbcrModelConversion    ycbcrModel;
    VkSamplerYcbcrRange              ycbcrRange;
    VkComponentMapping               components;
    VkChromaLocation                 xChromaOffset;
    VkChromaLocation                 yChromaOffset;
    VkFilter                         chromaFilter;
    VkBool32                         forceExplicitReconstruction;
} VkSamplerYcbcrConversionCreateInfo;
```

```c
typedef VkSamplerYcbcrConversionCreateInfo VkSamplerYcbcrConversionCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is the format of the image from which color information
    will be retrieved.
  * `ycbcrModel` describes the color matrix for conversion between color
    models.
  * `ycbcrRange` describes whether the encoded values have headroom and
    foot room, or whether the encoding uses the full numerical range.
  * `components` applies a _swizzle_ based on [VkComponentSwizzle](VkComponentSwizzle.md)
    enums prior to range expansion and color model conversion.
  * `xChromaOffset` describes the
    [sample location](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction) associated with
    downsampled chroma components in the x dimension.
    `xChromaOffset` has no effect for formats in which chroma components
    are not downsampled horizontally.
  * `yChromaOffset` describes the
    [sample location](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction) associated with
    downsampled chroma components in the y dimension.
    `yChromaOffset` has no effect for formats in which the chroma
    components are not downsampled vertically.
  * `chromaFilter` is the filter for chroma reconstruction.
  * `forceExplicitReconstruction` can be used to ensure that
    reconstruction is done explicitly, if supported.

## Description

**NOTE**
Setting `forceExplicitReconstruction` to `VK_TRUE` may have a
performance penalty on implementations where explicit reconstruction is not
the default mode of operation.

If `format` supports
`VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT`
the `forceExplicitReconstruction` value behaves as if it were
`VK_TRUE`.

If the `pNext` chain includes a [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure
with non-zero `externalFormat` member, the sampler {YCbCr} conversion
object represents an _external format conversion_, and `format` must be
`VK_FORMAT_UNDEFINED`.
Such conversions must only be used to sample image views with a matching
[external
format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats).
When creating an external format conversion, the value of `components`
is ignored.

### Valid Usage
  * 
    If an external format conversion is being created, `format` must be
    `VK_FORMAT_UNDEFINED`
  * 
    If an external format conversion is not being created,
    `format` must represent unsigned normalized values (i.e. the format
    must be a etext:UNORM format)
  * 
    The [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion must support
    `VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT` or
    `VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT`
  * 
    If the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion do not support
    `VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT`, `xChromaOffset`
    and `yChromaOffset` must not be
    `VK_CHROMA_LOCATION_COSITED_EVEN` if the corresponding components
    are [downsampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction)
  * 
    If the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion do not support
    `VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT`, `xChromaOffset`
    and `yChromaOffset` must not be `VK_CHROMA_LOCATION_MIDPOINT`
    if the corresponding components are [downsampled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction)
  * 
    If the format has a etext:_422 or etext:_420 suffix, then
    `components`.g must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the format has a etext:_422 or etext:_420 suffix, then
    `components`.a must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings),
    `VK_COMPONENT_SWIZZLE_ONE`, or `VK_COMPONENT_SWIZZLE_ZERO`
  * 
    If the format has a etext:_422 or etext:_420 suffix, then
    `components`.r must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings) or
    `VK_COMPONENT_SWIZZLE_B`
  * 
    If the format has a etext:_422 or etext:_420 suffix, then
    `components`.b must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings) or
    `VK_COMPONENT_SWIZZLE_R`
  * 
    If the format has a etext:_422 or etext:_420 suffix, and if either
    `components`.r or `components`.b is the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings), both
    values must be the identity swizzle
  * 
    If `ycbcrModel` is not
    `VK_SAMPLER_YCBCR_MODEL_CONVERSION_RGB_IDENTITY`, then
    `components`.r, `components`.g, and `components`.b must
    correspond to components of the `format`; that is,
    `components`.r, `components`.g, and `components`.b must not
    be `VK_COMPONENT_SWIZZLE_ZERO` or `VK_COMPONENT_SWIZZLE_ONE`,
    and must not correspond to a component containing zero or one as a
    consequence of [component substitution](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#images-component-substitution)
  * 
    If `ycbcrRange` is `VK_SAMPLER_YCBCR_RANGE_ITU_NARROW`, then the
    R, G, and B components obtained by applying the `component` swizzle
    to `format` must each have a bit-depth greater than or equal to 8
  * 
    If the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion do not support
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`
    `forceExplicitReconstruction` must be `VK_FALSE`
  * 
    If the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion do not support
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`,
    `chromaFilter` must not be `VK_FILTER_LINEAR`
  * 
    If the `pNext` chain includes a
    `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM` structure, and
    if the [`ycbcrDegamma`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcrDegamma) feature is not
    enabled, then
    `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM`::`enableYDegamma`
    must be `VK_FALSE`
  * 
    If the `pNext` chain includes a
    `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM` structure, and
    if the [`ycbcrDegamma`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcrDegamma) feature is not
    enabled, then
    `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM`::`enableCbCrDegamma`
    must be `VK_FALSE`
  * 
    If the `pNext` chain includes a
    `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM` structure,
    `format` must be a format with 8-bit R, G, and B components

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_YCBCR_CONVERSION_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), or `VkSamplerYcbcrConversionYcbcrDegammaCreateInfoQCOM`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `ycbcrModel` must be a valid [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md) value
*  `ycbcrRange` must be a valid [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md) value
*  `components` must be a valid [VkComponentMapping](VkComponentMapping.md) structure
*  `xChromaOffset` must be a valid `VkChromaLocation` value
*  `yChromaOffset` must be a valid `VkChromaLocation` value
*  `chromaFilter` must be a valid `VkFilter` value

If `chromaFilter` is `VK_FILTER_NEAREST`, chroma samples are
reconstructed to luma component resolution using nearest-neighbor sampling.
Otherwise, chroma samples are reconstructed using interpolation.
More details can be found in [the
description of sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-sampler-YCbCr-conversion) in the [Image
Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures) chapter.

## See Also

reflink:VK_KHR_sampler_ycbcr_conversion, reflink:VK_VERSION_1_1, `VkBool32`, `VkChromaLocation`, [VkComponentMapping](VkComponentMapping.md), `VkFilter`, [VkFormat](VkFormat.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md), [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md), [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerYcbcrConversionCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkComponentSwizzle](VkComponentSwizzle.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkExternalFormatQNX](VkExternalFormatQNX.md), [VkFormat](VkFormat.md), [VkSamplerYcbcrModelConversion](VkSamplerYcbcrModelConversion.md), [VkSamplerYcbcrRange](VkSamplerYcbcrRange.md), [VkStructureType](VkStructureType.md), [vkCreateSamplerYcbcrConversion](vkCreateSamplerYcbcrConversion.md).
