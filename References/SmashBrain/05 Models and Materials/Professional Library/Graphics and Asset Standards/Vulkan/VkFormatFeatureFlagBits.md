---
title: "VkFormatFeatureFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc"
license: "CC-BY-4.0"
---

# VkFormatFeatureFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/formats.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFormatFeatureFlagBits - Bitmask specifying features supported by a buffer

## C Specification

Bits which can be set in the [VkFormatProperties](VkFormatProperties.md) features
`linearTilingFeatures`, `optimalTilingFeatures`,
[VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierTilingFeatures`,
and `bufferFeatures` are:

WARNING: This functionality is superseded by VkFormatFeatureFlagBits2. See Legacy Functionality for more information.

```c
typedef enum VkFormatFeatureFlagBits {
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT = 0x00000001,
    VK_FORMAT_FEATURE_STORAGE_IMAGE_BIT = 0x00000002,
    VK_FORMAT_FEATURE_STORAGE_IMAGE_ATOMIC_BIT = 0x00000004,
    VK_FORMAT_FEATURE_UNIFORM_TEXEL_BUFFER_BIT = 0x00000008,
    VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_BIT = 0x00000010,
    VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_ATOMIC_BIT = 0x00000020,
    VK_FORMAT_FEATURE_VERTEX_BUFFER_BIT = 0x00000040,
    VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT = 0x00000080,
    VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BLEND_BIT = 0x00000100,
    VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT = 0x00000200,
    VK_FORMAT_FEATURE_BLIT_SRC_BIT = 0x00000400,
    VK_FORMAT_FEATURE_BLIT_DST_BIT = 0x00000800,
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT = 0x00001000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_TRANSFER_SRC_BIT = 0x00004000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_TRANSFER_DST_BIT = 0x00008000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT = 0x00020000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT = 0x00040000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT = 0x00080000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT = 0x00100000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT = 0x00200000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_DISJOINT_BIT = 0x00400000,
  // Provided by VK_VERSION_1_1
    VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT = 0x00800000,
  // Provided by VK_VERSION_1_2
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT = 0x00010000,
  // Provided by VK_KHR_video_decode_queue
    VK_FORMAT_FEATURE_VIDEO_DECODE_OUTPUT_BIT_KHR = 0x02000000,
  // Provided by VK_KHR_video_decode_queue
    VK_FORMAT_FEATURE_VIDEO_DECODE_DPB_BIT_KHR = 0x04000000,
  // Provided by VK_KHR_acceleration_structure
    VK_FORMAT_FEATURE_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR = 0x20000000,
  // Provided by VK_EXT_filter_cubic
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT = 0x00002000,
  // Provided by VK_EXT_fragment_density_map
    VK_FORMAT_FEATURE_FRAGMENT_DENSITY_MAP_BIT_EXT = 0x01000000,
  // Provided by VK_KHR_fragment_shading_rate
    VK_FORMAT_FEATURE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR = 0x40000000,
  // Provided by VK_KHR_video_encode_queue
    VK_FORMAT_FEATURE_VIDEO_ENCODE_INPUT_BIT_KHR = 0x08000000,
  // Provided by VK_KHR_video_encode_queue
    VK_FORMAT_FEATURE_VIDEO_ENCODE_DPB_BIT_KHR = 0x10000000,
  // Provided by VK_IMG_filter_cubic
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_IMG = VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT,
  // Provided by VK_KHR_maintenance1
    VK_FORMAT_FEATURE_TRANSFER_SRC_BIT_KHR = VK_FORMAT_FEATURE_TRANSFER_SRC_BIT,
  // Provided by VK_KHR_maintenance1
    VK_FORMAT_FEATURE_TRANSFER_DST_BIT_KHR = VK_FORMAT_FEATURE_TRANSFER_DST_BIT,
  // Provided by VK_EXT_sampler_filter_minmax
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT_EXT = VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT_KHR = VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT_KHR = VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT_KHR = VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT_KHR = VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT_KHR = VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_DISJOINT_BIT_KHR = VK_FORMAT_FEATURE_DISJOINT_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT_KHR = VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT,
} VkFormatFeatureFlagBits;
```

## Description

These values
all have the same meaning as the equivalently named values for
tlink:VkFormatFeatureFlags2 and
may be set in
`linearTilingFeatures`, `optimalTilingFeatures`, and
[VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierTilingFeatures`,
specifying that the features are supported by link:VkImage.html[images^] or
link:VkImageView.html[image views^]
or link:VkSamplerYcbcrConversion.html[sampler {YCbCr} conversion objects^]
created with the queried
`vkGetPhysicalDeviceFormatProperties`::`format`:

  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT` specifies that an image view
    can be [sampled from](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sampledimage).
  * `VK_FORMAT_FEATURE_STORAGE_IMAGE_BIT` specifies that an image view
    can be used as a [storage image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage).
  * `VK_FORMAT_FEATURE_STORAGE_IMAGE_ATOMIC_BIT` specifies that an image
    view can be used as a storage image that supports atomic operations.
  * `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` specifies that an image
    view can be used as a framebuffer color attachment and as an input
    attachment.
  * `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BLEND_BIT` specifies that an
    image view can be used as a framebuffer color attachment that supports
    blending.
  * `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT` specifies that an
    image view can be used as a framebuffer depth/stencil attachment and as
    an input attachment.
  * `VK_FORMAT_FEATURE_BLIT_SRC_BIT` specifies that an image can be
    used as `srcImage` for the
    [vkCmdBlitImage2](vkCmdBlitImage2.md) and [vkCmdBlitImage](vkCmdBlitImage.md) commands.
  * `VK_FORMAT_FEATURE_BLIT_DST_BIT` specifies that an image can be
    used as `dstImage` for the
    [vkCmdBlitImage2](vkCmdBlitImage2.md) and [vkCmdBlitImage](vkCmdBlitImage.md) commands.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT` specifies that
    if `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT` is also set, an image view
    can be used with a sampler that has either of `magFilter` or
    `minFilter` set to `VK_FILTER_LINEAR`, or `mipmapMode` set
    to `VK_SAMPLER_MIPMAP_MODE_LINEAR`.
    If `VK_FORMAT_FEATURE_BLIT_SRC_BIT` is also set, an image can be
    used as the `srcImage` to
    [vkCmdBlitImage2](vkCmdBlitImage2.md) and [vkCmdBlitImage](vkCmdBlitImage.md)
    with a `filter` of `VK_FILTER_LINEAR`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT` or
    `VK_FORMAT_FEATURE_BLIT_SRC_BIT`.
If the format being queried is a depth/stencil format, this bit only
specifies that the depth aspect (not the stencil aspect) of an image of this
format supports linear filtering, and that linear filtering of the depth
aspect is supported whether depth compare is enabled in the sampler or not.
Where depth comparison is supported it may be linear filtered whether this
bit is present or not, but where this bit is not present the filtered value
may be computed in an implementation-dependent manner which differs from
the normal rules of linear filtering.
The resulting value must be in the range $[0,1]$ and should be
proportional to, or a weighted average of, the number of comparison passes
or failures.

  * `VK_FORMAT_FEATURE_TRANSFER_SRC_BIT` specifies that an image can be
    used as a source image for [copy commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies).
    If the application `apiVersion` is Vulkan 1.0 and
    ``VK_KHR_maintenance1`` is not supported,
    `VK_FORMAT_FEATURE_TRANSFER_SRC_BIT` is implied to be set when the
    format feature flag is not 0.
  * `VK_FORMAT_FEATURE_TRANSFER_DST_BIT` specifies that an image can be
    used as a destination image for [copy commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies) and [clear commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears).
    If the application `apiVersion` is Vulkan 1.0 and
    ``VK_KHR_maintenance1`` is not supported,
    `VK_FORMAT_FEATURE_TRANSFER_DST_BIT` is implied to be set when the
    format feature flag is not 0.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_MINMAX_BIT` specifies that
    `VkImage` can be used as a sampled image with a min or max
    `VkSamplerReductionMode`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT` specifies
    that `VkImage` can be used with a sampler that has either of
    `magFilter` or `minFilter` set to `VK_FILTER_CUBIC_EXT`, or
    be the source image for a blit with `filter` set to
    `VK_FILTER_CUBIC_EXT`.
    This bit must only be exposed for formats that also support the
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_BIT`.
    If the format being queried is a depth/stencil format, this only
    specifies that the depth aspect is cubic filterable.
  * `VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT` specifies that an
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
    `VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT`.
  * `VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT` specifies that an
    application can define a [sampler {YCbCr}
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this format as a source, and that an image of this
    format can be used with a [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)
    `xChromaOffset` and/or `yChromaOffset` of
    `VK_CHROMA_LOCATION_COSITED_EVEN`.
    Otherwise both `xChromaOffset` and `yChromaOffset` must be
    `VK_CHROMA_LOCATION_MIDPOINT`.
    If neither `VK_FORMAT_FEATURE_COSITED_CHROMA_SAMPLES_BIT` nor
    `VK_FORMAT_FEATURE_MIDPOINT_CHROMA_SAMPLES_BIT` is set, the
    application must not define a [sampler
    {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this format as a source.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_LINEAR_FILTER_BIT`
    specifies that an application can define a
    [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) using this
    format as a source with `chromaFilter` set to
    `VK_FILTER_LINEAR`.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_SEPARATE_RECONSTRUCTION_FILTER_BIT`
    specifies that the format can have different chroma, min, and mag
    filters.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT`
    specifies that reconstruction is explicit, as described in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-chroma-reconstruction).
    If this bit is not present, reconstruction is implicit by default.
  * `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`
    specifies that reconstruction can be forcibly made explicit by setting
    [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md)::`forceExplicitReconstruction`
    to `VK_TRUE`.
    If the format being queried supports
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_BIT`
    it must also support
    `VK_FORMAT_FEATURE_SAMPLED_IMAGE_YCBCR_CONVERSION_CHROMA_RECONSTRUCTION_EXPLICIT_FORCEABLE_BIT`.
  * `VK_FORMAT_FEATURE_DISJOINT_BIT` specifies that a multi-planar image
    can have the `VK_IMAGE_CREATE_DISJOINT_BIT` set during image
    creation.
    An implementation must not set `VK_FORMAT_FEATURE_DISJOINT_BIT` for
    _single-plane formats_.
  * `VK_FORMAT_FEATURE_FRAGMENT_DENSITY_MAP_BIT_EXT` specifies that an
    image view can be used as a
    [fragment density map
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-fragmentdensitymapattachment).
  * `VK_FORMAT_FEATURE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    specifies that an image view can be used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment).
    An implementation must not set this feature for formats with a
    [numeric format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat) other than etext:UINT, or set
    it as a buffer feature.
  * `VK_FORMAT_FEATURE_VIDEO_DECODE_OUTPUT_BIT_KHR` specifies that an
    image view with this format can be used as a [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in [video decode
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_FORMAT_FEATURE_VIDEO_DECODE_DPB_BIT_KHR` specifies that an image
    view with this format can be used as an output [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in [video decode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_FORMAT_FEATURE_VIDEO_ENCODE_INPUT_BIT_KHR` specifies that an
    image view with this format can be used as an [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) in [video encode
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_FORMAT_FEATURE_VIDEO_ENCODE_DPB_BIT_KHR` specifies that an image
    view with this format can be used as an output [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in [video encode operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
**NOTE**
Specific [video profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profiles) may have additional restrictions
on the format and other image creation parameters corresponding to image
views used by video coding operations that can be enumerated using the
[vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md) command.

The following bits may be set in `bufferFeatures`, specifying that the
features are supported by link:VkBuffer.html[buffers^] or link:VkBufferView.html[buffer
views^] created with the queried
`vkGetPhysicalDeviceFormatProperties`::`format`:

  * `VK_FORMAT_FEATURE_UNIFORM_TEXEL_BUFFER_BIT` specifies that the
    format can be used to create a buffer view that can be bound to a
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` descriptor.
  * `VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_BIT` specifies that the
    format can be used to create a buffer view that can be bound to a
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` descriptor.
  * `VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_ATOMIC_BIT` specifies that
    atomic operations are supported on
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` with this format.
  * `VK_FORMAT_FEATURE_VERTEX_BUFFER_BIT` specifies that the format can
    be used as a vertex attribute format
    ([VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md)::`format`).
  * `VK_FORMAT_FEATURE_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR`
    specifies that the format can be used as the vertex format when
    creating an [acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure)
    ([VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexFormat`).
    This format can also be used as the vertex format in host memory when
    doing [host acceleration structure](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#host-acceleration-structure)
    builds.

**NOTE**
`VK_FORMAT_FEATURE_STORAGE_IMAGE_ATOMIC_BIT` and
`VK_FORMAT_FEATURE_STORAGE_TEXEL_BUFFER_ATOMIC_BIT` are only intended to
be advertised for single-component formats, since SPIR-V atomic operations
require a scalar type.

## See Also

reflink:VK_VERSION_1_0, tlink:VkFormatFeatureFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFormatFeatureFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkFormatFeatureFlagBits2](VkFormatFeatureFlagBits2.md), [VkFormatProperties](VkFormatProperties.md), [VkSamplerYcbcrConversionCreateInfo](VkSamplerYcbcrConversionCreateInfo.md), [VkVertexInputAttributeDescription](VkVertexInputAttributeDescription.md), [vkCmdBlitImage](vkCmdBlitImage.md), [vkCmdBlitImage2](vkCmdBlitImage2.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
