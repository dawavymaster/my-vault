---
title: "VkImageViewCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewCreateInfo - Structure specifying parameters of a newly created image view

## C Specification

The `VkImageViewCreateInfo` structure is defined as:

```c
typedef struct VkImageViewCreateInfo {
    VkStructureType            sType;
    const void*                pNext;
    VkImageViewCreateFlags     flags;
    VkImage                    image;
    VkImageViewType            viewType;
    VkFormat                   format;
    VkComponentMapping         components;
    VkImageSubresourceRange    subresourceRange;
} VkImageViewCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkImageViewCreateFlagBits` specifying
    additional parameters of the image view.
  * `image` is a `VkImage` on which the view will be created.
  * `viewType` is a `VkImageViewType` value specifying the type of
    the image view.
  * `format` is a [VkFormat](VkFormat.md) specifying the format and type used to
    interpret texel blocks of the image.
  * `components` is a [VkComponentMapping](VkComponentMapping.md) structure specifying a
    remapping of color components (or of depth or stencil components after
    they have been converted into color components).
  * `subresourceRange` is a [VkImageSubresourceRange](VkImageSubresourceRange.md) structure
    selecting the set of mipmap levels and array layers to be accessible to
    the view.

## Description

Some of the `image` creation parameters are inherited by the view.
In particular, image view creation inherits the implicit parameter
`usage` specifying the allowed usages of the image view that, by
default, takes the value of the corresponding `usage` parameter
specified in [VkImageCreateInfo](VkImageCreateInfo.md) at image creation time.
The implicit `usage` can be overridden by adding a
[VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md)
or [VkImageViewUsage2CreateInfoKHR](VkImageViewUsage2CreateInfoKHR.md)
structure to the `pNext` chain, but the view usage must be a subset of
the image usage.
If `image` has a depth-stencil format and was created with a
[VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure included in the `pNext`
chain of [VkImageCreateInfo](VkImageCreateInfo.md), the usage is calculated based on the
`subresourceRange`.aspectMask provided:

  * If `aspectMask` includes only `VK_IMAGE_ASPECT_STENCIL_BIT`, the
    implicit `usage` is equal to
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage`.
  * If `aspectMask` includes only `VK_IMAGE_ASPECT_DEPTH_BIT`, the
    implicit `usage` is equal to [VkImageCreateInfo](VkImageCreateInfo.md)::`usage`.
  * If both aspects are included in `aspectMask`, the implicit
    `usage` is equal to the intersection of
    [VkImageCreateInfo](VkImageCreateInfo.md)::`usage` and
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage`.

If `image` is a 3D image, its Z range can be restricted to a subset by
adding a [VkImageViewSlicedCreateInfoEXT](VkImageViewSlicedCreateInfoEXT.md) to the `pNext` chain.

If `image` was not created with
`VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, `format` must equal the
`format` used to create `image`.

If `image` was created with `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`,
`format` can be set to a different format as follows:

  * If `image` was created with the
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` flag and
    `format` is an uncompressed format, it must be
    [_size-compatible_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-size-compatibility) with the `format`
    used to create `image`.
  * If creating a [single-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view), `format`
    must equal one of the [_plane view formats_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view).
  * If creating a [multi-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-multi-plane-view),
    `format` must equal the `format` used to create `image`.
  * {empty}
Otherwise,
    `format` must be [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes) with
    the `format` of `image`.

Views of compatible formats will have the same mapping between texel
coordinates and memory locations irrespective of the `format`, with only
the interpretation of the bit pattern changing.

**NOTE**
Values intended to be used with one view format may not be exactly
preserved when written or read through a different format.
For example, an integer value that happens to have the bit pattern of a
floating-point denorm or NaN may be flushed or canonicalized when written
or read through a view with a floating-point format.
Similarly, a value written through a signed normalized format that has a bit
pattern exactly equal to $-2^b^$ may be changed to $-2^b^ {plus} 1$
as described in [Conversion from Normalized
Fixed-Point to Floating-Point](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-fixedfpconv).

The texel dimensions of the view are derived as follows:

  * If `image` was created with the
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` flag and
    `format` is an uncompressed format, the dimensions equal the
    dimensions of the selected mip level divided by the compressed texel
    block size and rounded up.
  * If creating a [single-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view), the
    dimensions equal the [_plane view
    dimensions_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view).
  * Otherwise, the dimensions are equal to the dimensions of the selected
    mip level as defined in [Image Mip
    Level Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing).

If `subresourceRange`.aspectMask is one of the
[multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bits, a
single-plane image view will be created.
The `image` of a single-plane view must have been created with a
[multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and the
`VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` create flag.

The set of _plane view formats_ for the plane is the
[compatible plane format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes) and the formats
[compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes) with it.

The _plane view dimensions_ are derived from the dimensions of the
`image` in the manner listed for [plane
compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes) for the plane.

The plane view's aspect mask is considered to be equivalent to
`VK_IMAGE_ASPECT_COLOR_BIT` when used as a framebuffer attachment.

If the `format` of the `image` is a
[multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and
`subresourceRange`.aspectMask is equal to
`VK_IMAGE_ASPECT_COLOR_BIT`, a multi-plane image view will be created.

The [VkComponentMapping](VkComponentMapping.md) `components` member describes a remapping
from components of the image to components of the vector returned by shader
image instructions.
This remapping must be the identity swizzle for
any `VkImageView` used with a combined image sampler that enables
[sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion),
input attachment descriptors, framebuffer attachments,
and
storage image descriptors.

Image views with [formats that
require YC~B~C~R~ conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion) and `usage` containing
`VK_IMAGE_USAGE_SAMPLED_BIT`
or [external
formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats)
must be created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure in the
`pNext` chain to be used with sampling.
Any image view created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure
in the `pNext` chain must only be sampled using a sampler with an
identically defined `VkSamplerYcbcrConversion`.
When used in a [video coding](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding) operation, the specified
[sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) has no effect.

### Image Type and Image View Type Compatibility Requirements
```text
| Image View Type | Compatible Image Types
| `VK_IMAGE_VIEW_TYPE_1D`         | `VK_IMAGE_TYPE_1D`
| `VK_IMAGE_VIEW_TYPE_1D_ARRAY`   | `VK_IMAGE_TYPE_1D`
| `VK_IMAGE_VIEW_TYPE_2D`         | `VK_IMAGE_TYPE_2D`
, `VK_IMAGE_TYPE_3D`
| `VK_IMAGE_VIEW_TYPE_2D_ARRAY`   | `VK_IMAGE_TYPE_2D`
, `VK_IMAGE_TYPE_3D`
| `VK_IMAGE_VIEW_TYPE_CUBE`       | `VK_IMAGE_TYPE_2D`
| `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY` | `VK_IMAGE_TYPE_2D`
| `VK_IMAGE_VIEW_TYPE_3D`         | `VK_IMAGE_TYPE_3D`
```

### Valid Usage
  * 
    If `image` was not created with
    `VK_IMAGE_CREATE_CUBE_COMPATIBLE_BIT` then `viewType` must not
    be `VK_IMAGE_VIEW_TYPE_CUBE` or `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY`
  * 
    If the [`imageCubeArray`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageCubeArray) feature is not
    enabled, `viewType` must not be `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY`
  * 
    If `image` was created with `VK_IMAGE_TYPE_3D` but without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set then `viewType`
    must not be `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If `image` was created with `VK_IMAGE_TYPE_3D` but without
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` or
    `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT` set, then
    `viewType` must not be `VK_IMAGE_VIEW_TYPE_2D`
  * 
    If `image` was created with `VK_IMAGE_TYPE_3D` and
    `viewType` is `VK_IMAGE_VIEW_TYPE_2D` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY` then `subresourceRange`.levelCount
    must be 1
  * 
    If `image` was created with a `samples` value not equal to
    `VK_SAMPLE_COUNT_1_BIT` then `viewType` must be either
    `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    `image` must have been created with a `usage` value containing
    at least one of the following:
    * `VK_IMAGE_USAGE_SAMPLED_BIT`
    * `VK_IMAGE_USAGE_STORAGE_BIT`
    * `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`
    * `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`
    * `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`
    * `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT`
    * `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    * `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`
    * `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`
    * `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`
    * `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`
    * `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`
    * `VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM`
    * `VK_IMAGE_USAGE_SAMPLE_BLOCK_MATCH_BIT_QCOM`
    * `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    * `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) of the
    resultant image view must contain at least one bit
  * 
    If `usage` contains `VK_IMAGE_USAGE_SAMPLED_BIT`, then the
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) of the
    resultant image view must contain
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`
  * 
    If `usage` contains `VK_IMAGE_USAGE_STORAGE_BIT`, then the image
    view's [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must
    contain `VK_FORMAT_FEATURE_STORAGE_IMAGE_BIT`
  * 
    If `usage` contains `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT`, then
    the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
    `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT`, then the image view's
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    If `usage` contains `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR`,
    then the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_VIDEO_DECODE_OUTPUT_BIT_KHR`
  * 
    If `usage` contains `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`,
    then the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_VIDEO_DECODE_DPB_BIT_KHR`
  * 
    `usage` must not include
    `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`
  * 
    If `usage` contains `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`,
    then the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_VIDEO_ENCODE_INPUT_BIT_KHR`
  * 
    If `usage` contains `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`,
    then the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_VIDEO_ENCODE_DPB_BIT_KHR`
  * 
    `usage` must not include
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR`
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`, then
    the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`, then the image
    view's [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must
    contain `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`
  * 
    If `usage` contains `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`,
    and any of the following is true:
    * the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
     feature is not enabled
    * the [`nullColorAttachmentWithExternalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nullColorAttachmentWithExternalFormatResolve) property is
     `VK_FALSE`
    * `image` was created with an
     [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat` value of 0
then the image view's [format
features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain at least one of
`VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
`VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
    or `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    `subresourceRange`.baseMipLevel must be less than the
    `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If `subresourceRange`.levelCount is not
    `VK_REMAINING_MIP_LEVELS`, $`subresourceRange`.baseMipLevel
    {plus} `subresourceRange`.levelCount$ must be less than or equal to
    the `mipLevels` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when
    `image` was created
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT`, then the image view's
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_2_FRAGMENT_DENSITY_MAP_BIT_EXT`
  * 
    If `image` was created with the
    `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT` usage flag set,
    `subresourceRange`.levelCount must be `1`
  * 
    If `image` is not a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` or
    `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT` set, or `viewType`
    is not `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`,
    `subresourceRange`.baseArrayLayer must be less than the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, `image` is not a 3D image created
    with `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` or
    `VK_IMAGE_CREATE_2D_VIEW_COMPATIBLE_BIT_EXT` set, or `viewType`
    is not `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`,
    `subresourceRange`.layerCount must be non-zero and
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    `arrayLayers` specified in [VkImageCreateInfo](VkImageCreateInfo.md) when `image`
    was created
  * 
    If `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, and `viewType` is
    `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`,
    `subresourceRange`.baseArrayLayer must be less than the depth
    computed from `baseMipLevel` and `extent`.depth specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to the
    formula defined in [Image Mip Level
    Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing)
  * 
    If `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, `image` is a 3D image created with
    `VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT` set, and `viewType` is
    `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`,
    `subresourceRange`.layerCount must be non-zero and
    $`subresourceRange`.baseArrayLayer {plus}
    `subresourceRange`.layerCount$ must be less than or equal to the
    depth computed from `baseMipLevel` and `extent`.depth specified
    in [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created, according to
    the formula defined in [Image Mip
    Level Sizing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-mip-level-sizing)
  * 
    If `image` was created with the
    `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` flag,
    but without the `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT`
    flag,
    and a [single-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view) and a
    [multi-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-multi-plane-view) is not being created,
    `format` must be compatible with the `format` used to create
    `image`, as defined in [Format
    Compatibility Classes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes)
  * 
    If `image` was created with the
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` flag, `format`
    must be compatible with, or must be an uncompressed format that is
    [size-compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-size-compatibility) with, the `format`
    used to create `image`
  * 
    If `image` was created with the
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` flag and
    `format` is a non-compressed format, the `levelCount` member of
    `subresourceRange` must be `1`
  * 
    If `image` was created with the
    `VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` flag,
    the
    [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md)::`blockTexelViewCompatibleMultipleLayers`
    property is not `VK_TRUE`,
    and `format` is a non-compressed format, then the `layerCount`
    member of `subresourceRange` must be `1`
  * 
    If a [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md) structure was included in the
    `pNext` chain of the [VkImageCreateInfo](VkImageCreateInfo.md) structure used when
    creating `image` and
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` is not zero
    then `format` must be one of the formats in
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats`
  * 
    If `image` was not created with the
    `VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT` flag, `format` must be
    identical to the `format` used to create `image`
  * 
    If creating a [single-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-view), `format`
    must be compatible with the [VkFormat](VkFormat.md) for the plane of the
    `image` `format` indicated by `subresourceRange`.aspectMask,
    as defined in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes)
  * 
    `subresourceRange`.aspectMask must only have at most 1 valid
    [multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bit
  * 
    If creating a [multi-plane view](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-multi-plane-view),
    `format` must be identical to the `format` used to create
    `image`
  * 
    If the image view's format [requires a sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion) and `usage` contains
    `VK_IMAGE_USAGE_SAMPLED_BIT`, then the `pNext` chain must
    include a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure with a conversion
    value other than dlink:VK_NULL_HANDLE
  * 
    If `format` has a `_422` or `_420` suffix then `image`
    must have been created with a width that is a multiple of 2
  * 
    If `format` has a `_420` suffix then `image` must have been
    created with a height that is a multiple of 2
  * 
    If the `pNext` chain includes a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
    structure with a `conversion` value other than dlink:VK_NULL_HANDLE,
    all members of `components` must have the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the `pNext` chain includes a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
    structure with a `conversion` value other than dlink:VK_NULL_HANDLE,
    `format` must be the same used in
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)::`format`
  * 
    If `image` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    `viewType` must be compatible with the type of `image` as shown
    in the [view type compatibility
    table](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-compatibility)
  * 
    If `image` has an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats), `format` must be `VK_FORMAT_UNDEFINED`
  * 
    If `image` has an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats), the `pNext` chain must include a
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure with a `conversion`
    object created with the same external format as `image`
  * 
    If `image` has an
    [Android
    external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats), all members of `components` must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `image` has a
    [QNX Screen external
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-screen-buffer-external-formats), `format` must be `VK_FORMAT_UNDEFINED`
  * 
    If `image` has a
    [QNX Screen external
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-screen-buffer-external-formats), the `pNext` chain must include a
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure with a `conversion`
    object created with the same external format as `image`
  * 
    If `image` has a
    [QNX Screen external
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-screen-buffer-external-formats), all members of `components` must be the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `image` was created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set, `viewType` must be `VK_IMAGE_VIEW_TYPE_2D` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If the [`shadingRateImage`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shadingRateImage) feature is
    enabled, and `image` was created with the
    `VK_IMAGE_USAGE_SHADING_RATE_IMAGE_BIT_NV` usage flag set,
    `format` must be `VK_FORMAT_R8_UINT`
  * 
    If the [`attachmentFragmentShadingRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFragmentShadingRate) feature is not enabled, the
    `usage` for the image view must not contain
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `usage` for the image view includes
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`, then the
    image view's [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features)
    must contain
    `VK_FORMAT_FEATURE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `usage` for the image view includes
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`, and
    [`layeredShadingRateAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-layeredShadingRateAttachments) is `VK_FALSE`,
    `subresourceRange`.layerCount must be `1`
  * 
    If the [`fragmentDensityMapDynamic`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapDynamic) feature is not enabled, `flags`
    must not contain
    `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DYNAMIC_BIT_EXT`
  * 
    If the [`fragmentDensityMapDeferred`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-fragmentDensityMapDeferred) feature is not enabled, `flags`
    must not contain
    `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DEFERRED_BIT_EXT`
  * 
    If `flags` contains
    `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DEFERRED_BIT_EXT`,
    `flags` must not contain
    `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DYNAMIC_BIT_EXT`
  * 
    If `image` was created with `flags` containing
    `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT` and the
    `VK_IMAGE_USAGE_SAMPLED_BIT` usage flag set,
    `subresourceRange`.layerCount must be less than or equal to
    [[VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md)::`maxSubsampledArrayLayers`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSubsampledArrayLayers)
  * 
    If the [`invocationMask`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-invocationMask) feature is
    enabled, and `image` was created with the
    `VK_IMAGE_USAGE_INVOCATION_MASK_BIT_HUAWEI` usage flag set,
    `format` must be `VK_FORMAT_R8_UINT`
  * 
    If `flags` does not contain
    `VK_IMAGE_VIEW_CREATE_FRAGMENT_DENSITY_MAP_DYNAMIC_BIT_EXT`, and
    `image` was created with the
    `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT` usage flag set, its
    `flags` must not contain any of
    `VK_IMAGE_CREATE_PROTECTED_BIT`,
    `VK_IMAGE_CREATE_SPARSE_BINDING_BIT`,
    `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT`, or
    `VK_IMAGE_CREATE_SPARSE_ALIASED_BIT`
  * 
    If the `pNext` chain includes a [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md)
    structure, and `image` was not created with a
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure included in the
    `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md), its `usage` member
    must not include any bits that were not set in the `usage` member
    of the [VkImageCreateInfo](VkImageCreateInfo.md) structure used to create `image`
  * 
    If the `pNext` chain includes a [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md)
    structure, `image` was created with a
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure included in the
    `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md), and
    `subresourceRange`.aspectMask includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, the `usage` member of the
    [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md) structure must not include any bits
    that were not set in the `usage` member of the
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure used to create `image`
  * 
    If the `pNext` chain includes a [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md)
    structure, `image` was created with a
    [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md) structure included in the
    `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md), and
    `subresourceRange`.aspectMask includes bits other than
    `VK_IMAGE_ASPECT_STENCIL_BIT`, the `usage` member of the
    [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md) structure must not include any bits
    that were not set in the `usage` member of the
    [VkImageCreateInfo](VkImageCreateInfo.md) structure used to create `image`
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_1D`,
    `VK_IMAGE_VIEW_TYPE_2D`, or `VK_IMAGE_VIEW_TYPE_3D`; and
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, then `subresourceRange`.layerCount
    must be 1
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_1D`,
    `VK_IMAGE_VIEW_TYPE_2D`, or `VK_IMAGE_VIEW_TYPE_3D`; and
    `subresourceRange`.layerCount is `VK_REMAINING_ARRAY_LAYERS`,
    then the remaining number of layers must be 1
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_CUBE` and
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, `subresourceRange`.layerCount must
    be `6`
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY` and
    `subresourceRange`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`, `subresourceRange`.layerCount must
    be a multiple of `6`
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_CUBE` and
    `subresourceRange`.layerCount is `VK_REMAINING_ARRAY_LAYERS`,
    the remaining number of layers must be `6`
  * 
    If `viewType` is `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY` and
    `subresourceRange`.layerCount is `VK_REMAINING_ARRAY_LAYERS`,
    the remaining number of layers must be a multiple of `6`
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`imageViewFormatSwizzle`
    is `VK_FALSE`, all elements of `components` must have the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If the ``VK_KHR_portability_subset`` extension is enabled, and
    [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md)::`imageViewFormatReinterpretation`
    is `VK_FALSE`, the [VkFormat](VkFormat.md) in `format` must not contain
    a different number of components, or a different number of bits in each
    component, than the format of the `VkImage` in `image`
  * 
    If `image` was created with the
    `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` usage flag set,
    `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR`, or
    `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`, then the `viewType`
    must be `VK_IMAGE_VIEW_TYPE_2D` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If `image` was created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR` usage flag set,
    `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR`, or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR`, then the `viewType`
    must be `VK_IMAGE_VIEW_TYPE_2D` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If `image` was created with the
    `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flags set,
    then `viewType` must be `VK_IMAGE_VIEW_TYPE_2D` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If `flags` includes
    `VK_IMAGE_VIEW_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`, the
    [`descriptorBufferCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBufferCaptureReplay) feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure, `flags`
    must contain
    `VK_IMAGE_VIEW_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
  * 
    If the `pNext` chain includes a
    [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md) structure, its
    `exportObjectType` member must be
    `VK_EXPORT_METAL_OBJECT_TYPE_METAL_TEXTURE_BIT_EXT`
  * 
    If `usage` contains `VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM`,
    then the image view's [format
    features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain `VK_FORMAT_FEATURE_2_WEIGHT_IMAGE_BIT_QCOM`
  * 
    If `usage` contains
    `VK_IMAGE_USAGE_SAMPLE_BLOCK_MATCH_BIT_QCOM`, then the image view's
    [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-view-format-features) must contain
    `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then the
    [`textureSampleWeighted`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-textureSampleWeighted) feature
    must be enabled
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then `image`
    must have been created with the
    `VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM` usage flag set
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then
    `components` must be `VK_COMPONENT_SWIZZLE_IDENTITY` for all
    components
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then
    `subresourceRange`.aspectMask must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then
    `subresourceRange`.levelCount must be `1`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure, then
    `viewType` must be `VK_IMAGE_VIEW_TYPE_1D_ARRAY` or
    `VK_IMAGE_VIEW_TYPE_2D_ARRAY`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and if
    `viewType` is `VK_IMAGE_VIEW_TYPE_1D_ARRAY`, then `image`
    must have been created with `imageType` `VK_IMAGE_TYPE_1D`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and `viewType`
    is `VK_IMAGE_VIEW_TYPE_1D_ARRAY`, then
    `subresourceRange`.layerCount must be equal to `2`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and `viewType`
    is `VK_IMAGE_VIEW_TYPE_1D_ARRAY`, then `image` must have been
    created with `width` greater than or equal to $(numPhases
    \times \mathbin{max}\left(
    \mathbin{align}\left(filterSize.width,4\right),
    filterSize.height\right))$
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and if
    `viewType` is `VK_IMAGE_VIEW_TYPE_2D_ARRAY`, then `image`
    must have been created with `imageType` `VK_IMAGE_TYPE_2D`
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and `viewType`
    is `VK_IMAGE_VIEW_TYPE_2D_ARRAY`, then
    `subresourceRange`.layerCount must be greater than or equal to
    $numPhases$
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and `viewType`
    is `VK_IMAGE_VIEW_TYPE_2D_ARRAY`, then `image` must have been
    created with `width` greater than or equal to `filterSize`.width
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure and `viewType`
    is `VK_IMAGE_VIEW_TYPE_2D_ARRAY`, then `image` must have been
    created with `height` greater than or equal to
    `filterSize`.height
  * 
    If the `pNext` chain includes a
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md) structure then
    [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md)::`filterSize`.height
    must be less than or equal to [[VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md)::`maxWeightFilterDimension`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-weightfilter-maxdimension)
  * 
    `subresourceRange`.aspectMask must [be
    valid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-valid-aspect-mask) for the `format` the `image` was created with
  * 
    If `image` was created with
    `VK_IMAGE_CREATE_ALIAS_SINGLE_LAYER_DESCRIPTOR_BIT_KHR`,
    `format` must not be a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar)
  * 
    If
Vulkan 1.3 is not supported and
    the [`ycbcr2plane444Formats`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-ycbcr2plane444Formats)
    feature is not enabled, `format` must not be
    `VK_FORMAT_G8_B8R8_2PLANE_444_UNORM`,
    `VK_FORMAT_G10X6_B10X6R10X6_2PLANE_444_UNORM_3PACK16`,
    `VK_FORMAT_G12X4_B12X4R12X4_2PLANE_444_UNORM_3PACK16`, or
    `VK_FORMAT_G16_B16R16_2PLANE_444_UNORM`
  * 
    The `pNext` chain must contain at most one of the
    [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md) and
    [VkImageViewUsage2CreateInfoKHR](VkImageViewUsage2CreateInfoKHR.md) structures

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkImageViewASTCDecodeModeEXT](VkImageViewASTCDecodeModeEXT.md), [VkImageViewMinLodCreateInfoEXT](VkImageViewMinLodCreateInfoEXT.md), [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md), [VkImageViewSlicedCreateInfoEXT](VkImageViewSlicedCreateInfoEXT.md), [VkImageViewUsage2CreateInfoKHR](VkImageViewUsage2CreateInfoKHR.md), [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), or [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md)
*  If `flags` is not `0`, `flags` must be a valid combination of `VkImageViewCreateFlagBits` values
*  `image` must be a valid `VkImage` handle
*  `viewType` must be a valid `VkImageViewType` value
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `components` must be a valid [VkComponentMapping](VkComponentMapping.md) structure
*  `subresourceRange` must be a valid [VkImageSubresourceRange](VkImageSubresourceRange.md) structure

## See Also

reflink:VK_VERSION_1_0, [VkComponentMapping](VkComponentMapping.md), [VkFormat](VkFormat.md), `VkImage`, `VkImageDescriptorInfoEXT`, [VkImageSubresourceRange](VkImageSubresourceRange.md), tlink:VkImageViewCreateFlags, `VkImageViewType`, [VkStructureType](VkStructureType.md), [vkCreateImageView](vkCreateImageView.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentMapping](VkComponentMapping.md), [VkExportMetalObjectCreateInfoEXT](VkExportMetalObjectCreateInfoEXT.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageSubresourceRange](VkImageSubresourceRange.md), [VkImageViewASTCDecodeModeEXT](VkImageViewASTCDecodeModeEXT.md), [VkImageViewMinLodCreateInfoEXT](VkImageViewMinLodCreateInfoEXT.md), [VkImageViewSampleWeightCreateInfoQCOM](VkImageViewSampleWeightCreateInfoQCOM.md), [VkImageViewSlicedCreateInfoEXT](VkImageViewSlicedCreateInfoEXT.md), [VkImageViewUsage2CreateInfoKHR](VkImageViewUsage2CreateInfoKHR.md), [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md), [VkPhysicalDeviceImageProcessingPropertiesQCOM](VkPhysicalDeviceImageProcessingPropertiesQCOM.md), [VkPhysicalDeviceMaintenance6Properties](VkPhysicalDeviceMaintenance6Properties.md), [VkPhysicalDevicePortabilitySubsetFeaturesKHR](VkPhysicalDevicePortabilitySubsetFeaturesKHR.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkStructureType](VkStructureType.md), [vkCreateImageView](vkCreateImageView.md).
