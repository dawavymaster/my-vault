---
title: "VkSamplerCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc"
license: "CC-BY-4.0"
---

# VkSamplerCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/samplers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSamplerCreateInfo - Structure specifying parameters of a newly created sampler

## C Specification

The `VkSamplerCreateInfo` structure is defined as:

```c
typedef struct VkSamplerCreateInfo {
    VkStructureType         sType;
    const void*             pNext;
    VkSamplerCreateFlags    flags;
    VkFilter                magFilter;
    VkFilter                minFilter;
    VkSamplerMipmapMode     mipmapMode;
    VkSamplerAddressMode    addressModeU;
    VkSamplerAddressMode    addressModeV;
    VkSamplerAddressMode    addressModeW;
    float                   mipLodBias;
    VkBool32                anisotropyEnable;
    float                   maxAnisotropy;
    VkBool32                compareEnable;
    VkCompareOp             compareOp;
    float                   minLod;
    float                   maxLod;
    VkBorderColor           borderColor;
    VkBool32                unnormalizedCoordinates;
} VkSamplerCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkSamplerCreateFlagBits](VkSamplerCreateFlagBits.md) describing
    additional parameters of the sampler.
  * `magFilter` is a `VkFilter` value specifying the magnification
    filter to apply to lookups.
  * `minFilter` is a `VkFilter` value specifying the minification
    filter to apply to lookups.
  * `mipmapMode` is a `VkSamplerMipmapMode` value specifying the
    mipmap filter to apply to lookups.
  * `addressModeU` is a `VkSamplerAddressMode` value specifying the
    [wrapping operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-wrapping-operation) used when the $i$
    coordinate used to sample the image would be out of bounds.
  * `addressModeV` is a `VkSamplerAddressMode` value specifying the
    [wrapping operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-wrapping-operation) used when the $j$
    coordinate used to sample the image would be out of bounds.
  * `addressModeW` is a `VkSamplerAddressMode` value specifying the
    [wrapping operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-wrapping-operation) used when the $k$
    coordinate used to sample the image would be out of bounds.
    If `unnormalizedCoordinates` is `VK_TRUE`, `addressModeW` is
    ignored.
  *  `mipLodBias` is the bias to be added to
    mipmap LOD calculation and bias provided by image sampling functions in
    SPIR-V, as described in the [LOD
    Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-level-of-detail-operation) section.
  *  `anisotropyEnable` is `VK_TRUE` to
    enable anisotropic filtering, as described in the
    [Texel Anisotropic Filtering](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-texel-anisotropic-filtering)
    section, or `VK_FALSE` otherwise.
  * `maxAnisotropy` is the anisotropy value clamp used by the sampler
    when `anisotropyEnable` is `VK_TRUE`.
    If `anisotropyEnable` is `VK_FALSE`, `maxAnisotropy` is
    ignored.
  * `compareEnable` is `VK_TRUE` to enable comparison against a
    reference value during lookups, or `VK_FALSE` otherwise.
    * Note: Some implementations will default to shader state if this member
     does not match.
  * `compareOp` is a [VkCompareOp](VkCompareOp.md) value specifying the comparison
    operator to apply to fetched data before filtering as described in the
    [Depth Compare Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-depth-compare-operation) section.
  * `minLod` is used to clamp the [minimum of the computed LOD value](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-level-of-detail-operation).
  * `maxLod` is used to clamp the [maximum of the computed LOD value](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-level-of-detail-operation).
    To avoid clamping the maximum value, set `maxLod` to the constant
    `VK_LOD_CLAMP_NONE`.
  * `borderColor` is a [VkBorderColor](VkBorderColor.md) value specifying the
    predefined border color to use.
  *  `unnormalizedCoordinates`
    controls whether to use unnormalized or normalized texel coordinates to
    address texels of the image.
    When `unnormalizedCoordinates` is `VK_TRUE`, the range of the
    image coordinates used to lookup the texel is in the range of zero to
    the image size in each dimension.
    When `unnormalizedCoordinates` is `VK_FALSE`, the range of image
    coordinates is zero to one.
When `unnormalizedCoordinates` is `VK_TRUE`, images the sampler is
used with in the shader have the following requirements:
    * The `viewType` must be either `VK_IMAGE_VIEW_TYPE_1D` or
     `VK_IMAGE_VIEW_TYPE_2D`.
    * The image view must have a single layer and a single mip level.
When `unnormalizedCoordinates` is `VK_TRUE`, image built-in
functions in the shader that use the sampler have the following
requirements:
    * The functions must not use projection.
    * The functions must not use offsets.

## Description

**NOTE**
### Mapping of OpenGL to Vulkan Filter Modes
`magFilter` values of `VK_FILTER_NEAREST` and `VK_FILTER_LINEAR`
directly correspond to `GL_NEAREST` and `GL_LINEAR` magnification
filters.
`minFilter` and `mipmapMode` combine to correspond to the similarly
named OpenGL minification filter of `GL_minFilter_MIPMAP_mipmapMode`
(e.g. `minFilter` of `VK_FILTER_LINEAR` and `mipmapMode` of
`VK_SAMPLER_MIPMAP_MODE_NEAREST` correspond to
`GL_LINEAR_MIPMAP_NEAREST`).

There are no Vulkan filter modes that directly correspond to OpenGL
minification filters of `GL_LINEAR` or `GL_NEAREST`, but they can be
emulated using `VK_SAMPLER_MIPMAP_MODE_NEAREST`, `minLod` = 0, and
`maxLod` = 0.25, and using `minFilter` = `VK_FILTER_LINEAR` or
`minFilter` = `VK_FILTER_NEAREST`, respectively.

Note that using a `maxLod` of zero would cause
[magnification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-texel-filtering) to always be performed, and the
`magFilter` to always be used.
This is valid, just not an exact match for OpenGL behavior.
Clamping the maximum LOD to 0.25 allows the ${lambda}$ value to be
non-zero and minification to be performed, while still always rounding down
to the base level.
If the `minFilter` and `magFilter` are equal, then using a
`maxLod` of zero also works.

The maximum number of sampler objects which can be simultaneously created
on a device is implementation-dependent and specified by the
[`maxSamplerAllocationCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSamplerAllocationCount) member
of the [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md) structure.

**NOTE**
For historical reasons, if `maxSamplerAllocationCount` is exceeded, some
implementations may return `VK_ERROR_TOO_MANY_OBJECTS`.
Exceeding this limit will result in undefined: behavior, and an application
should not rely on the use of the returned error code in order to identify
when the limit is reached.

Since `VkSampler` is a non-dispatchable handle type, implementations
may return the same handle for sampler state vectors that are identical.
In such cases, all such objects would only count once against the
`maxSamplerAllocationCount` limit.

When this structure is used to write a descriptor via
[vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md), applications can give the descriptor a
debug name in a similar way to naming an object, via the
[VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) structure.
However, as there is no actual object, [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md)
must be passed via the `pNext` chain of this structure, with a
`objectType` of `VK_OBJECT_TYPE_UNKNOWN` and a `objectHandle` of
dlink:VK_NULL_HANDLE.
The name is attached to the unique set of descriptor bits written by the
implementation, and writing the same bits again with new debug info may
rename the original descriptor.

**NOTE**
Implementations are not prevented from returning the same bits for different
descriptors.
This can result in multiple different samplers mapping to the same name.

[VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md) can also be chained in the same way
when defining an embedded sampler via
[VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), naming the embedded sampler.

### Valid Usage
  * 
    The absolute value of `mipLodBias` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxSamplerLodBias`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`samplerMipLodBias`
    is `VK_FALSE`, `mipLodBias` must be zero
  * 
    `maxLod` must be greater than or equal to `minLod`
  * 
    If the [`samplerAnisotropy`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerAnisotropy) feature
    is not enabled, `anisotropyEnable` must be `VK_FALSE`
  * 
    If `anisotropyEnable` is `VK_TRUE`, `maxAnisotropy` must be
    between `1.0` and
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxSamplerAnisotropy`, inclusive
  * 
    If [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) is enabled
    and the [potential format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#potential-format-features) of the
    sampler {YCbCr} conversion do not support
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT`,
    `minFilter` and `magFilter` must be equal to the sampler
    {YCbCr} conversion's `chromaFilter`
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`, `minFilter` and
    `magFilter` must be equal
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`, `mipmapMode`
    must be `VK_SAMPLER_MIPMAP_MODE_NEAREST`
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`, `minLod` and
    `maxLod` must be zero
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`, `addressModeU`
    and `addressModeV` must each be either
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE` or
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_BORDER`
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`,
    `anisotropyEnable` must be `VK_FALSE`
  * 
    If `unnormalizedCoordinates` is `VK_TRUE`, `compareEnable`
    must be `VK_FALSE`
  * 
    If any of `addressModeU`, `addressModeV` or `addressModeW`
    are `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_BORDER`, `borderColor`
    must be a valid [VkBorderColor](VkBorderColor.md) value
  * 
    If [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) is enabled,
    `addressModeU`, `addressModeV`, and `addressModeW` must be
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`, `anisotropyEnable`
    must be `VK_FALSE`, and `unnormalizedCoordinates` must be
    `VK_FALSE`
  * 
    If [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) is enabled
    and the `pNext` chain includes a
    `VkSamplerReductionModeCreateInfo` structure, then the sampler
    reduction mode must be `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`
  * 
    If the [`samplerFilterMinmax`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerFilterMinmax)
    feature is not enabled and the `pNext` chain includes a
    `VkSamplerReductionModeCreateInfo` structure, then the sampler
    reduction mode must be `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`
  * 
    If the [`samplerMirrorClampToEdge`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-samplerMirrorClampToEdge) feature is not enabled, and if the
    ``VK_KHR_sampler_mirror_clamp_to_edge`` extension is not enabled,
    `addressModeU`, `addressModeV` and `addressModeW` must not
    be `VK_SAMPLER_ADDRESS_MODE_MIRROR_CLAMP_TO_EDGE`
  * 
    If `compareEnable` is `VK_TRUE`, `compareOp` must be a
    valid [VkCompareOp](VkCompareOp.md) value
  * 
    If either `magFilter` or `minFilter` is
    `VK_FILTER_CUBIC_EXT`, `anisotropyEnable` must be
    `VK_FALSE`
  * 
    If
    the `VK_EXT_filter_cubic` extension is not enabled and
    either `magFilter` or `minFilter` is `VK_FILTER_CUBIC_IMG`,
    the `reductionMode` member of `VkSamplerReductionModeCreateInfo`
    must be `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`
  * 
    If `compareEnable` is `VK_TRUE`, the `reductionMode` member
    of `VkSamplerReductionModeCreateInfo` must be
    `VK_SAMPLER_REDUCTION_MODE_WEIGHTED_AVERAGE`
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `minFilter` and `magFilter` must be equal
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `mipmapMode` must be `VK_SAMPLER_MIPMAP_MODE_NEAREST`
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `minLod` and `maxLod` must be zero
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `addressModeU` and `addressModeV` must each be either
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE` or
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_BORDER`
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `anisotropyEnable` must be `VK_FALSE`
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `compareEnable` must be `VK_FALSE`
  * 
    If `flags` includes `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT`, then
    `unnormalizedCoordinates` must be `VK_FALSE`
  * 
    If the [`nonSeamlessCubeMap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nonSeamlessCubeMap) feature
    is not enabled, `flags` must not include
    `VK_SAMPLER_CREATE_NON_SEAMLESS_CUBE_MAP_BIT_EXT`
  * 
    If `borderColor` is one of `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`, then a
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md) must be included in the
    `pNext` chain
  * 
    If the [`customBorderColors`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-customBorderColors) feature
    is not enabled, `borderColor` must not be
    `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`
  * 
    If `borderColor` is one of `VK_BORDER_COLOR_FLOAT_CUSTOM_EXT` or
    `VK_BORDER_COLOR_INT_CUSTOM_EXT`, and
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md)::`format` is not
    `VK_FORMAT_UNDEFINED`,
    [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md)::`customBorderColor`
    must be within the range of values representable in `format`
  * 
    The maximum number of samplers with custom border colors which can be
    simultaneously created on a device is implementation-dependent and
    specified by the [`maxCustomBorderColorSamplers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxCustomBorderColorSamplers) member of the
    `VkPhysicalDeviceCustomBorderColorPropertiesEXT` structure
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`, the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay) feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then `minFilter`
    and `magFilter` must be `VK_FILTER_NEAREST`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then `mipmapMode`
    must be `VK_SAMPLER_MIPMAP_MODE_NEAREST`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then `minLod` and
    `maxLod` must be zero
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then
    `addressModeU` and `addressModeV` must each be either
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE` or
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_BORDER`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, and if
    `addressModeU` or `addressModeV` is
    `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_BORDER`, then `borderColor`
    must be `VK_BORDER_COLOR_FLOAT_TRANSPARENT_BLACK`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then
    `anisotropyEnable` must be `VK_FALSE`
  * 
    If `flags` includes
    `VK_SAMPLER_CREATE_IMAGE_PROCESSING_BIT_QCOM`, then
    `compareEnable` must be `VK_FALSE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SAMPLER_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), `VkSamplerBlockMatchWindowCreateInfoQCOM`, [VkSamplerBorderColorComponentMappingCreateInfoEXT](VkSamplerBorderColorComponentMappingCreateInfoEXT.md), `VkSamplerCubicWeightsCreateInfoQCOM`, [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md), [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md), `VkSamplerReductionModeCreateInfo`, or [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkSamplerCreateFlagBits](VkSamplerCreateFlagBits.md) values
*  `magFilter` must be a valid `VkFilter` value
*  `minFilter` must be a valid `VkFilter` value
*  `mipmapMode` must be a valid `VkSamplerMipmapMode` value
*  `addressModeU` must be a valid `VkSamplerAddressMode` value
*  `addressModeV` must be a valid `VkSamplerAddressMode` value
*  `addressModeW` must be a valid `VkSamplerAddressMode` value

## See Also

reflink:VK_VERSION_1_0, `VkBool32`, [VkBorderColor](VkBorderColor.md), [VkCompareOp](VkCompareOp.md), [VkDescriptorMappingSourceConstantOffsetEXT](VkDescriptorMappingSourceConstantOffsetEXT.md), [VkDescriptorMappingSourceIndirectIndexArrayEXT](VkDescriptorMappingSourceIndirectIndexArrayEXT.md), [VkDescriptorMappingSourceIndirectIndexEXT](VkDescriptorMappingSourceIndirectIndexEXT.md), [VkDescriptorMappingSourcePushIndexEXT](VkDescriptorMappingSourcePushIndexEXT.md), [VkDescriptorMappingSourceShaderRecordIndexEXT](VkDescriptorMappingSourceShaderRecordIndexEXT.md), `VkFilter`, `VkSamplerAddressMode`, tlink:VkSamplerCreateFlags, `VkSamplerMipmapMode`, [VkStructureType](VkStructureType.md), `vkCreateSampler`, [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSamplerCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBorderColor](VkBorderColor.md), [VkCompareOp](VkCompareOp.md), [VkDebugUtilsObjectNameInfoEXT](VkDebugUtilsObjectNameInfoEXT.md), [VkDescriptorMappingSourceConstantOffsetEXT](VkDescriptorMappingSourceConstantOffsetEXT.md), [VkDescriptorMappingSourceIndirectIndexArrayEXT](VkDescriptorMappingSourceIndirectIndexArrayEXT.md), [VkDescriptorMappingSourceIndirectIndexEXT](VkDescriptorMappingSourceIndirectIndexEXT.md), [VkDescriptorMappingSourcePushIndexEXT](VkDescriptorMappingSourcePushIndexEXT.md), [VkDescriptorMappingSourceShaderRecordIndexEXT](VkDescriptorMappingSourceShaderRecordIndexEXT.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkSamplerBorderColorComponentMappingCreateInfoEXT](VkSamplerBorderColorComponentMappingCreateInfoEXT.md), [VkSamplerCreateFlagBits](VkSamplerCreateFlagBits.md), [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md), [VkSamplerCustomBorderColorIndexCreateInfoEXT](VkSamplerCustomBorderColorIndexCreateInfoEXT.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkStructureType](VkStructureType.md), [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md).
