---
title: "VkFormatFeatureFlagBits2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkFormatFeatureFlagBits2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkFormatFeatureFlagBits2 - Bitmask specifying features supported by a buffer

## C Specification

Bits which can be set in the [VkFormatProperties3](VkFormatProperties3.md) features
`linearTilingFeatures`, `optimalTilingFeatures`, and
`bufferFeatures` are:

```c
typedef VkFlags64 VkFormatFeatureFlagBits2;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT = 0x00000001ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_IMAGE_BIT = 0x00000002ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_IMAGE_ATOMIC_BIT = 0x00000004ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_UNIFORM_TEXEL_BUFFER_BIT = 0x00000008ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_BIT = 0x00000010ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_ATOMIC_BIT = 0x00000020ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VERTEX_BUFFER_BIT = 0x00000040ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BIT = 0x00000080ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BLEND_BIT = 0x00000100ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DEPTH_STENCIL_ATTACHMENT_BIT = 0x00000200ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLIT_SRC_BIT = 0x00000400ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLIT_DST_BIT = 0x00000800ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_BIT = 0x00001000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TRANSFER_SRC_BIT = 0x00004000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TRANSFER_DST_BIT = 0x00008000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_MINMAX_BIT = 0x00010000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_MIDPOINT_CHROMA_SAMPLES_BIT = 0x00020000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT = 0x00040000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT = 0x00080000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT = 0x00100000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT = 0x00200000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DISJOINT_BIT = 0x00400000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COSITED_CHROMA_SAMPLES_BIT = 0x00800000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT = 0x80000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT = 0x100000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_DEPTH_COMPARISON_BIT = 0x200000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_CUBIC_BIT = 0x00002000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_HOST_IMAGE_TRANSFER_BIT = 0x400000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_DECODE_OUTPUT_BIT_KHR = 0x02000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_DECODE_DPB_BIT_KHR = 0x04000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR = 0x20000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_FRAGMENT_DENSITY_MAP_BIT_EXT = 0x01000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR = 0x40000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_HOST_IMAGE_TRANSFER_BIT_EXT = 0x400000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_ENCODE_INPUT_BIT_KHR = 0x08000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_ENCODE_DPB_BIT_KHR = 0x10000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLOCK_MATCHING_SXD_BIT_QCOM = 0x100000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT_KHR = 0x00000001ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_IMAGE_BIT_KHR = 0x00000002ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_IMAGE_ATOMIC_BIT_KHR = 0x00000004ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_UNIFORM_TEXEL_BUFFER_BIT_KHR = 0x00000008ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_BIT_KHR = 0x00000010ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_ATOMIC_BIT_KHR = 0x00000020ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VERTEX_BUFFER_BIT_KHR = 0x00000040ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BIT_KHR = 0x00000080ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BLEND_BIT_KHR = 0x00000100ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DEPTH_STENCIL_ATTACHMENT_BIT_KHR = 0x00000200ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLIT_SRC_BIT_KHR = 0x00000400ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLIT_DST_BIT_KHR = 0x00000800ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_BIT_KHR = 0x00001000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TRANSFER_SRC_BIT_KHR = 0x00004000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TRANSFER_DST_BIT_KHR = 0x00008000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_MIDPOINT_CHROMA_SAMPLES_BIT_KHR = 0x00020000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT_KHR = 0x00040000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT_KHR = 0x00080000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT_KHR = 0x00100000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT_KHR = 0x00200000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DISJOINT_BIT_KHR = 0x00400000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COSITED_CHROMA_SAMPLES_BIT_KHR = 0x00800000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT_KHR = 0x80000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT_KHR = 0x100000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_DEPTH_COMPARISON_BIT_KHR = 0x200000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_MINMAX_BIT_KHR = 0x00010000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT = 0x00002000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_ACCELERATION_STRUCTURE_RADIUS_BUFFER_BIT_NV = 0x8000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV = 0x4000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_WEIGHT_IMAGE_BIT_QCOM = 0x400000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_WEIGHT_SAMPLED_IMAGE_BIT_QCOM = 0x800000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM = 0x1000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_BOX_FILTER_SAMPLED_BIT_QCOM = 0x2000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TENSOR_SHADER_BIT_ARM = 0x8000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TENSOR_IMAGE_ALIASING_BIT_ARM = 0x80000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_OPTICAL_FLOW_IMAGE_BIT_NV = 0x10000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_OPTICAL_FLOW_VECTOR_BIT_NV = 0x20000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_OPTICAL_FLOW_COST_BIT_NV = 0x40000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_TENSOR_DATA_GRAPH_BIT_ARM = 0x1000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_COPY_IMAGE_INDIRECT_DST_BIT_KHR = 0x800000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR = 0x2000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR = 0x4000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_2D_BIT_IMG = 0x200000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR = 0x10000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR = 0x20000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR = 0x40000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR = 0x80000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_IMAGE_BIT_ARM = 0x100000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_VECTOR_BIT_ARM = 0x200000000000000ULL;
static const VkFormatFeatureFlagBits2 VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_COST_BIT_ARM = 0x400000000000000ULL;

```

```c
typedef VkFormatFeatureFlagBits2 VkFormatFeatureFlagBits2KHR;

```

## Description

The following bits may be set in `linearTilingFeatures` and
`optimalTilingFeatures`, specifying that the features are supported by
link:VkImage.html[images^] or link:VkImageView.html[image views^]
or link:VkSamplerYcbcrConversion.html[sampler {YCbCr} conversion objects^]
created with the queried
[vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md)::`format`:

  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT` specifies that an image view
    can be [sampled from](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sampledimage).
  * `VK_FORMAT_FEATURE_2_STORAGE_IMAGE_BIT` specifies that an image view
    can be used as a [storage image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage).
  * `VK_FORMAT_FEATURE_2_STORAGE_IMAGE_ATOMIC_BIT` specifies that an
    image view can be used as a storage image that supports atomic
    operations.
  * `VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BIT` specifies that an image
    view can be used as a framebuffer color attachment and as an input
    attachment.
  * `VK_FORMAT_FEATURE_2_COLOR_ATTACHMENT_BLEND_BIT` specifies that an
    image view can be used as a framebuffer color attachment that supports
    blending.
  * `VK_FORMAT_FEATURE_2_DEPTH_STENCIL_ATTACHMENT_BIT` specifies that an
    image view can be used as a framebuffer depth/stencil attachment and as
    an input attachment.
  * `VK_FORMAT_FEATURE_2_BLIT_SRC_BIT` specifies that an image can be
    used as the `srcImage` for
[vkCmdBlitImage2](vkCmdBlitImage2.md) and
    [vkCmdBlitImage](vkCmdBlitImage.md).
  * `VK_FORMAT_FEATURE_2_BLIT_DST_BIT` specifies that an image can be
    used as the `dstImage` for
[vkCmdBlitImage2](vkCmdBlitImage2.md) and
    [vkCmdBlitImage](vkCmdBlitImage.md).
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_BIT` specifies that
    if `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT` is also set, an image
    view can be used with a sampler that has either of `magFilter` or
    `minFilter` set to `VK_FILTER_LINEAR`, or `mipmapMode` set
    to `VK_SAMPLER_MIPMAP_MODE_LINEAR`.
    If `VK_FORMAT_FEATURE_2_BLIT_SRC_BIT` is also set, an image can be
    used as the `srcImage` for
[vkCmdBlitImage2](vkCmdBlitImage2.md) and
    [vkCmdBlitImage](vkCmdBlitImage.md) with a `filter` of `VK_FILTER_LINEAR`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT` or
    `VK_FORMAT_FEATURE_2_BLIT_SRC_BIT`.
If the format being queried is a depth/stencil format, this bit only
specifies that the depth aspect (not the stencil aspect) of an image of this
format supports linear filtering.
Where depth comparison is supported it may be linear filtered whether this
bit is present or not, but where this bit is not present the filtered value
may be computed in an implementation-dependent manner which differs from
the normal rules of linear filtering.
The resulting value must be in the range $[0,1]$ and should be
proportional to, or a weighted average of, the number of comparison passes
or failures.

  * `VK_FORMAT_FEATURE_2_TRANSFER_SRC_BIT` specifies that an image can
    be used as a source image for [copy commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies).
  * `VK_FORMAT_FEATURE_2_TRANSFER_DST_BIT` specifies that an image can
    be used as a destination image for [copy commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies) and
    [clear commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears).
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_MINMAX_BIT` specifies that
    `VkImage` can be used as a sampled image with a min or max
    `VkSamplerReductionMode`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT`.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_CUBIC_BIT` specifies that
    `VkImage` can be used with a sampler that has either of
    `magFilter` or `minFilter` set to `VK_FILTER_CUBIC_EXT`, or
    be the source image for a blit with `filter` set to
    `VK_FILTER_CUBIC_EXT`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_BIT`.
    If the format being queried is a depth/stencil format, this only
    specifies that the depth aspect is cubic filterable.
  * `VK_FORMAT_FEATURE_2_MIDPOINT_CHROMA_SAMPLES_BIT` specifies that an
    application can define a [sampler {YCbCr}
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this format as a source, and that an image of this
    format can be used with a [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)
    `xChromaOffset` and/or `yChromaOffset` of
    `VK_CHROMA_LOCATION_MIDPOINT`.
    Otherwise both `xChromaOffset` and `yChromaOffset` must be
    `VK_CHROMA_LOCATION_COSITED_EVEN`.
    If a format does not incorporate chroma downsampling (it is not a
    "`422`" or "`420`" format) but the implementation supports sampler
    {YCbCr} conversion for this format, the implementation must set
    `VK_FORMAT_FEATURE_2_MIDPOINT_CHROMA_SAMPLES_BIT`.
  * `VK_FORMAT_FEATURE_2_COSITED_CHROMA_SAMPLES_BIT` specifies that an
    application can define a [sampler {YCbCr}
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this format as a source, and that an image of this
    format can be used with a [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)
    `xChromaOffset` and/or `yChromaOffset` of
    `VK_CHROMA_LOCATION_COSITED_EVEN`.
    Otherwise both `xChromaOffset` and `yChromaOffset` must be
    `VK_CHROMA_LOCATION_MIDPOINT`.
    If neither `VK_FORMAT_FEATURE_2_COSITED_CHROMA_SAMPLES_BIT` nor
    `VK_FORMAT_FEATURE_2_MIDPOINT_CHROMA_SAMPLES_BIT` is set, the
    application must not define a [sampler
    {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this format as a source.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`
    specifies that an application can define a
    [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this
    format as a source with `chromaFilter` set to
    `VK_FILTER_LINEAR`.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT`
    specifies that the format can have different chroma, min, and mag
    filters.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT`
    specifies that reconstruction is explicit, as described in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction).
    If this bit is not present, reconstruction is implicit by default.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`
    specifies that reconstruction can be forcibly made explicit by setting
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)::`forceExplicitReconstruction`
    to `VK_TRUE`.
    If the format being queried supports
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT`
    it must also support
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`.
  * `VK_FORMAT_FEATURE_2_DISJOINT_BIT` specifies that a multi-planar
    image can have the `VK_IMAGE_CREATE_DISJOINT_BIT` set during image
    creation.
    An implementation must not set `VK_FORMAT_FEATURE_2_DISJOINT_BIT`
    for _single-plane formats_.
  * `VK_FORMAT_FEATURE_2_FRAGMENT_DENSITY_MAP_BIT_EXT` specifies that an
    image view can be used as a
    [fragment density map
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-fragmentdensitymapattachment).
  * `VK_FORMAT_FEATURE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    specifies that an image view can be used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment).
    An implementation must not set this feature for formats with a
    [numeric format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat) other than etext:UINT, or set
    it as a buffer feature.
  * `VK_FORMAT_FEATURE_2_VIDEO_DECODE_OUTPUT_BIT_KHR` specifies that an
    image view with this format can be used as a [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in [video decode
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_FORMAT_FEATURE_2_VIDEO_DECODE_DPB_BIT_KHR` specifies that an
    image view with this format can be used as an output
    [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input
    [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in
    [video decode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_INPUT_BIT_KHR` specifies that an
    image view with this format can be used as an [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) in [video encode
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_DPB_BIT_KHR` specifies that an
    image view with this format can be used as an output
    [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input
    [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in
    [video encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR` specifies
    that the depth aspect of this format can be copied using a queue family
    that supports `VK_QUEUE_COMPUTE_BIT` but does not support
    `VK_QUEUE_GRAPHICS_BIT`.
  * `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR` specifies
    that the depth aspect of this format can be copied using a queue family
    that supports `VK_QUEUE_TRANSFER_BIT` but does not support
    `VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`.
  * `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
    specifies that the stencil aspect of this format can be copied using a
    queue family that supports `VK_QUEUE_COMPUTE_BIT` but does not
    support `VK_QUEUE_GRAPHICS_BIT`.
  * `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR`
    specifies that the stencil aspect of this format can be copied using a
    queue family that supports `VK_QUEUE_TRANSFER_BIT` but does not
    support `VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`.
**NOTE**
Specific [video profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) may have additional restrictions
on the format and other image creation parameters corresponding to image
views used by video coding operations that can be enumerated using the
[vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) command.
  * `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT` specifies that
    image views or buffer views created with this format can be used as
    [storage images](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage) or
    [storage texel buffers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetexelbuffer) respectively
    for read operations without specifying a format.
  * `VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT` specifies
    that image views or buffer views created with this format can be used
    as [storage images](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage) or
    [storage texel buffers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetexelbuffer) respectively
    for write operations without specifying a format.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_DEPTH_COMPARISON_BIT` specifies
    that image views created with this format can be used for depth
    comparison performed by `OpImage`*Dref* instructions.
  * `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV` specifies that
    the format is supported as a renderable
    [Linear Color Attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-color-attachment).
    This bit will be set for renderable color formats in the
    `linearTilingFeatures`.
    This must not be set in the `optimalTilingFeatures` or
    `bufferFeatures` members.
  * `VK_FORMAT_FEATURE_2_WEIGHT_IMAGE_BIT_QCOM` specifies that image
    views created with this format can be used as the
    [weight image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-weightimage) input to
    [weight image sampling](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage) operations.
  * `VK_FORMAT_FEATURE_2_WEIGHT_SAMPLED_IMAGE_BIT_QCOM` specifies that
    image views created with this format can be sampled in
    [weight image sampling](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage) operations.
  * `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM` specifies that image
    views created with this format can be used in
    [block matching](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-blockmatch) operations.
  * `VK_FORMAT_FEATURE_2_BOX_FILTER_SAMPLED_BIT_QCOM` specifies that
    image views created with this format can be sampled in
    [box filter sampling](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-boxfilter) operations.
  * `VK_FORMAT_FEATURE_2_HOST_IMAGE_TRANSFER_BIT` specifies that an
    image can be created with the `VK_IMAGE_USAGE_HOST_TRANSFER_BIT`
    usage flag set.
  * `VK_FORMAT_FEATURE_2_COPY_IMAGE_INDIRECT_DST_BIT_KHR` specifies that
    a `VkImage` can be used as a destination for [indirect copies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#indirect-copies).
  * `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    specifies that an image view with this format can be used as a
    [quantization delta map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-delta-map) in
    [video encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_FORMAT_FEATURE_2_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` specifies
    that an image view with this format can be used as an
    [emphasis map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-emphasis-map) in [video
    encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
**NOTE**
[Video encode quantization maps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map) have additional
restrictions specific to the [video profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) they are used
with that can be enumerated using the
[vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) command.
  * `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_2D_BIT_IMG`
    specifies that a format supports the behavior required by
    `VK_FORMAT_FEATURE_2_SAMPLED_IMAGE_FILTER_LINEAR_BIT` but only for
    `VkImageType` `VK_IMAGE_TYPE_2D` and `VK_IMAGE_TYPE_1D`.

The following bits may be set in `bufferFeatures`, specifying that the
features are supported by link:VkBuffer.html[buffers^] or link:VkBufferView.html[buffer
views^] created with the queried
[vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md)::`format`:

  * `VK_FORMAT_FEATURE_2_UNIFORM_TEXEL_BUFFER_BIT` specifies that the
    format can be used to create a buffer view that can be bound to a
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` descriptor.
  * `VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_BIT` specifies that the
    format can be used to create a buffer view that can be bound to a
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor.
  * `VK_FORMAT_FEATURE_2_STORAGE_TEXEL_BUFFER_ATOMIC_BIT` specifies that
    atomic operations are supported on
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` with this format.
  * `VK_FORMAT_FEATURE_2_VERTEX_BUFFER_BIT` specifies that the format
    can be used as a vertex attribute format
    ([VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format`).
  * `VK_FORMAT_FEATURE_2_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR`
    specifies that the format can be used as the vertex format when
    creating an [acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure)
    ([VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexFormat`).
    This format can also be used as the vertex format in host memory when
    doing [host acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#host-acceleration-structure)
    builds.
  * `VK_FORMAT_FEATURE_2_ACCELERATION_STRUCTURE_RADIUS_BUFFER_BIT_NV`
    specifies that the format can be used as the radius format when
    creating an [acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure)
    ([VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`radiusFormat`
    or
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`radiusFormat`).
    This format can also be used as the radius format in host memory when
    doing [host acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#host-acceleration-structure)
    builds.
  * `VK_FORMAT_FEATURE_2_STORAGE_READ_WITHOUT_FORMAT_BIT` specifies that
    buffer views created with this format can be used as
    [storage texel buffers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetexelbuffer) for read
    operations without specifying a format.
  * `VK_FORMAT_FEATURE_2_STORAGE_WRITE_WITHOUT_FORMAT_BIT` specifies
    that buffer views created with this format can be used as
    [storage texel buffers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetexelbuffer) for write
    operations without specifying a format.
  * `VK_FORMAT_FEATURE_2_OPTICAL_FLOW_IMAGE_BIT_NV` specifies that an
    image view with this format can be used as an input or reference to
    [optical flow operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-operations).
  * `VK_FORMAT_FEATURE_2_OPTICAL_FLOW_VECTOR_BIT_NV` specifies that an
    image view with this format can be used as a flow vector map (either as
    hint, output or global flow) for [optical flow
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-operations).
  * `VK_FORMAT_FEATURE_2_OPTICAL_FLOW_COST_BIT_NV` specifies that an
    image view with this format can be used as an output cost map for
    [optical flow operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#opticalflow-operations).
  * `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_SXD_BIT_QCOM` specifies that
    image views created with this format can be used in
    `OpImageBlockMatchSSDQCOM` and `OpImageBlockMatchSADQCOM`
    [block matching](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-blockmatch) operations.
    Implementations must set this flag for all formats for which it sets
    the `VK_FORMAT_FEATURE_2_BLOCK_MATCHING_BIT_QCOM` flag.
  * `VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_IMAGE_BIT_ARM`
    specifies that an image view with this format can be used as an input
    or reference to [optical flow
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-operations-opticalflow).
  * `VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_VECTOR_BIT_ARM`
    specifies that an image view with this format can be used as a flow
    vector map (either as hint, output or global flow) for
    [optical flow operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-operations-opticalflow).
  * `VK_FORMAT_FEATURE_2_DATA_GRAPH_OPTICAL_FLOW_COST_BIT_ARM` specifies
    that an image view with this format can be used as an output cost map
    for [optical flow operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-operations-opticalflow).

## See Also

reflink:VK_KHR_format_feature_flags2, reflink:VK_VERSION_1_3, tlink:VkFormatFeatureFlags2

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFormatFeatureFlagBits2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md), [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkFormatProperties3](VkFormatProperties3.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), [vkCmdBlitImage](vkCmdBlitImage.md), [vkCmdBlitImage2](vkCmdBlitImage2.md), [vkGetPhysicalDeviceFormatProperties2](vkGetPhysicalDeviceFormatProperties2.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
