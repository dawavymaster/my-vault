---
title: "VkImageCreateFlagBits2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageCreateFlagBits2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageCreateFlagBits2KHR - Bitmask specifying additional parameters of an image

## C Specification

Bits which can be set in
[VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)::`flags`, specifying additional
parameters of an image, are:

```c
typedef VkFlags64 VkImageCreateFlagBits2KHR;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SPARSE_BINDING_BIT_KHR = 0x00000001ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SPARSE_RESIDENCY_BIT_KHR = 0x00000002ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SPARSE_ALIASED_BIT_KHR = 0x00000004ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_MUTABLE_FORMAT_BIT_KHR = 0x00000008ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_CUBE_COMPATIBLE_BIT_KHR = 0x00000010ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_ALIAS_SINGLE_LAYER_DESCRIPTOR_BIT_KHR = 0x00400000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_2D_ARRAY_COMPATIBLE_BIT_KHR = 0x00000020ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR = 0x00000040ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT_KHR = 0x00000080ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_EXTENDED_USAGE_BIT_KHR = 0x00000100ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_DISJOINT_BIT_KHR = 0x00000200ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_ALIAS_BIT_KHR = 0x00000400ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_PROTECTED_BIT_KHR = 0x00000800ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT = 0x00001000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_CORNER_SAMPLED_BIT_NV = 0x00002000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_SUBSAMPLED_BIT_EXT = 0x00004000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT = 0x00008000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT = 0x00010000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_2D_VIEW_COMPATIBLE_BIT_EXT = 0x00020000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT = 0x00040000ULL;
static const VkImageCreateFlagBits2KHR VK_IMAGE_CREATE_2_VIDEO_PROFILE_INDEPENDENT_BIT_KHR = 0x00100000ULL;

```

## Description

  * `VK_IMAGE_CREATE_2_SPARSE_BINDING_BIT_KHR` specifies that the image
    will be backed using sparse memory binding.
  * `VK_IMAGE_CREATE_2_SPARSE_RESIDENCY_BIT_KHR` specifies that the
    image can be partially backed using sparse memory binding.
    Images created with this flag must also be created with the
    `VK_IMAGE_CREATE_2_SPARSE_BINDING_BIT_KHR` flag.
  * `VK_IMAGE_CREATE_2_SPARSE_ALIASED_BIT_KHR` specifies that the image
    will be backed using sparse memory binding with memory ranges that might
    also simultaneously be backing another image (or another portion of the
    same image).
    Images created with this flag must also be created with the
    `VK_IMAGE_CREATE_2_SPARSE_BINDING_BIT_KHR` flag.
  * `VK_IMAGE_CREATE_2_MUTABLE_FORMAT_BIT_KHR` specifies that the image
    can be used to create a `VkImageView` with a different format from
    the image.
    For [multi-planar formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar),
    `VK_IMAGE_CREATE_2_MUTABLE_FORMAT_BIT_KHR` specifies that a
    `VkImageView` can be created of a _plane_ of the image.
  * `VK_IMAGE_CREATE_2_CUBE_COMPATIBLE_BIT_KHR` specifies that the image
    can be used to create a `VkImageView` of type
    `VK_IMAGE_VIEW_TYPE_CUBE` or `VK_IMAGE_VIEW_TYPE_CUBE_ARRAY`.
  * `VK_IMAGE_CREATE_2_2D_ARRAY_COMPATIBLE_BIT_KHR` specifies that the
    image can be used to create a `VkImageView` of type
    `VK_IMAGE_VIEW_TYPE_2D` or `VK_IMAGE_VIEW_TYPE_2D_ARRAY`.
  * `VK_IMAGE_CREATE_2_2D_VIEW_COMPATIBLE_BIT_EXT` specifies that the
    image can be used to create a `VkImageView` of type
    `VK_IMAGE_VIEW_TYPE_2D`.
  * `VK_IMAGE_CREATE_2_PROTECTED_BIT_KHR` specifies that the image is a
    protected image.
  * `VK_IMAGE_CREATE_2_SPLIT_INSTANCE_BIND_REGIONS_BIT_KHR` specifies
    that the image can be used with a non-zero value of the
    `splitInstanceBindRegionCount` member of a
    [VkBindImageMemoryDeviceGroupInfo](VkBindImageMemoryDeviceGroupInfo.md) structure passed into
    [vkBindImageMemory2](vkBindImageMemory2.md).
    This flag also has the effect of making the image use the standard
    sparse image block dimensions.
  * `VK_IMAGE_CREATE_2_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT_KHR` specifies
    that the image having a compressed format can be used to create a
    `VkImageView` with an uncompressed format where each texel in the
    image view corresponds to a compressed texel block of the image.
  * `VK_IMAGE_CREATE_2_EXTENDED_USAGE_BIT_KHR` specifies that the image
    can be created with usage flags that are not supported for the format
    the image is created with but are supported for at least one format a
    `VkImageView` created from the image can have.
  * `VK_IMAGE_CREATE_2_DISJOINT_BIT_KHR` specifies that an image with a
    [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) must have each plane
    separately bound to memory, rather than having a single memory binding
    for the whole image; the presence of this bit distinguishes a _disjoint
    image_ from an image without this bit set.
  * `VK_IMAGE_CREATE_2_ALIAS_BIT_KHR` specifies that two images created
    with the same creation parameters and aliased to the same memory can
    interpret the contents of the memory consistently with each other,
    subject to the rules described in the [Memory
    Aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing) section.
    This flag further specifies that each plane of a _disjoint_ image can
    share an in-memory non-linear representation with single-plane images,
    and that a single-plane image can share an in-memory non-linear
    representation with a plane of a multi-planar disjoint image, according
    to the rules in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes).
    If the `pNext` chain includes a
[VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)
or
`VkExternalMemoryImageCreateInfoNV`
    structure whose `handleTypes` member is not `0`, it is as if
    `VK_IMAGE_CREATE_2_ALIAS_BIT_KHR` is set.
  * `VK_IMAGE_CREATE_2_SAMPLE_LOCATIONS_COMPATIBLE_DEPTH_BIT_EXT`
    specifies that an image with a depth or depth/stencil format can be
    used with custom sample locations when used as a depth/stencil
    attachment.
  * `VK_IMAGE_CREATE_2_CORNER_SAMPLED_BIT_NV` specifies that the image
    is a [corner-sampled image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-images-corner-sampled).
  * `VK_IMAGE_CREATE_2_SUBSAMPLED_BIT_EXT` specifies that an image can
    be in a subsampled format which may be more optimal when written as an
    attachment by a render pass that has a fragment density map attachment.
    Accessing a subsampled image has additional considerations:
    * Image data read as an image sampler will have undefined: values if the
     sampler was not created with `flags` containing
     `VK_SAMPLER_CREATE_SUBSAMPLED_BIT_EXT` or was not sampled through
     the use of a combined image sampler with an immutable sampler in
     [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md).
    * Image data read with an input attachment will have undefined: values if
     the contents were not written as an attachment in an earlier subpass of
     the same render pass.
    * Image data read as an image sampler in the fragment shader will
     additionally be read by the device during
     `VK_PIPELINE_STAGE_VERTEX_SHADER_BIT` if
     [[VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md)::`subsampledCoarseReconstructionEarlyAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subsampledCoarseReconstructionEarlyAccess)
     is `VK_TRUE` and the sampler was created with `flags`
     containing
     `VK_SAMPLER_CREATE_SUBSAMPLED_COARSE_RECONSTRUCTION_BIT_EXT`.
    * Image data read with load operations are resampled to the fragment
     density of the render pass if [[VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md)::`subsampledLoads`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-subsampledLoads)
     is `VK_TRUE`.
     Otherwise, values of image data are undefined:.
    * Image contents outside of the render area take on undefined: values if
     the image is stored as a render pass attachment.
  * `VK_IMAGE_CREATE_2_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT` specifies
    that an image can be used in a render pass with non-zero
    [fragment density map offsets](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-fragmentdensitymapoffsets).
    In a render pass with non-zero offsets, fragment density map
    attachments, input attachments, color attachments, depth/stencil
    attachment, resolve attachments, and preserve attachments must be
    created with
    `VK_IMAGE_CREATE_2_FRAGMENT_DENSITY_MAP_OFFSET_BIT_EXT`.
  * `VK_IMAGE_CREATE_2_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
    specifies that the image can be used with descriptor buffers when
    capturing and replaying (e.g. for trace capture and replay), see
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) for more detail.
  * `VK_IMAGE_CREATE_2_MULTISAMPLED_RENDER_TO_SINGLE_SAMPLED_BIT_EXT`
    specifies that an image can be used with
    [multisampled rendering as a
    single-sampled framebuffer attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#multisampled-render-to-single-sampled).
  * `VK_IMAGE_CREATE_2_VIDEO_PROFILE_INDEPENDENT_BIT_KHR` specifies that
    the image can be used in [video coding operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding)
    without having to specify at image creation time the set of video
    profiles the image will be used with, except for images used only as
    [DPB](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dpb) pictures, as long as the image is otherwise
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-profile-compatibility) with the video profile in
    question.
**NOTE**
This enables exchanging video picture data without additional copies or
conversions when used as:

  * [Decode output pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture), regardless of the
    video profile used to produce them.
  * [Encode input pictures](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture), regardless of the video
    profile used to consume them.

This includes images created with both
`VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` and
`VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR`, which is necessary to use the
same video picture as the [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture)
and [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in a video decode
operation on implementations supporting
`VK_VIDEO_DECODE_CAPABILITY_DPB_AND_OUTPUT_COINCIDE_BIT_KHR`.

However, images with only DPB usage remain tied to the video profiles the
image was created with, as the data layout of such DPB-only images may be
implementation- and codec-dependent.

If an application would like to share or reuse the device memory backing
such images (e.g. for the purposes of temporal aliasing), then it should
create separate image objects for each video profile and bind them to the
same underlying device memory range, similar to how memory resources can be
shared across separate video sessions or any other memory-backed resource.

See [Sparse Resource Features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-sparseresourcefeatures) and
[Sparse Physical Device Features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-physicalfeatures) for more
details.

## See Also

reflink:VK_KHR_extended_flags, tlink:VkImageCreateFlags2KHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCreateFlagBits2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImageMemoryDeviceGroupInfo](VkBindImageMemoryDeviceGroupInfo.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceFragmentDensityMap2PropertiesEXT](VkPhysicalDeviceFragmentDensityMap2PropertiesEXT.md), [vkBindImageMemory2](vkBindImageMemory2.md).
