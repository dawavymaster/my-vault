---
title: "VkImageLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageLayout - Layout of image and image subresources

## C Specification

The set of image layouts consists of:

```c
typedef enum VkImageLayout {
    VK_IMAGE_LAYOUT_UNDEFINED = 0,
    VK_IMAGE_LAYOUT_GENERAL = 1,
    VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL = 2,
    VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL = 3,
    VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL = 4,
    VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL = 5,
    VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL = 6,
    VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL = 7,
    VK_IMAGE_LAYOUT_PREINITIALIZED = 8,
  // Provided by VK_VERSION_1_1
    VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL = 1000117000,
  // Provided by VK_VERSION_1_1
    VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL = 1000117001,
  // Provided by VK_VERSION_1_2
    VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL = 1000241000,
  // Provided by VK_VERSION_1_2
    VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL = 1000241001,
  // Provided by VK_VERSION_1_2
    VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL = 1000241002,
  // Provided by VK_VERSION_1_2
    VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL = 1000241003,
  // Provided by VK_VERSION_1_3
    VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL = 1000314000,
  // Provided by VK_VERSION_1_3
    VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL = 1000314001,
  // Provided by VK_VERSION_1_4
    VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ = 1000232000,
  // Provided by VK_KHR_swapchain
    VK_IMAGE_LAYOUT_PRESENT_SRC_KHR = 1000001002,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR = 1000024000,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR = 1000024001,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR = 1000024002,
  // Provided by VK_KHR_shared_presentable_image
    VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR = 1000111000,
  // Provided by VK_EXT_fragment_density_map
    VK_IMAGE_LAYOUT_FRAGMENT_DENSITY_MAP_OPTIMAL_EXT = 1000218000,
  // Provided by VK_KHR_fragment_shading_rate
    VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR = 1000164003,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR = 1000299000,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR = 1000299001,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR = 1000299002,
  // Provided by VK_EXT_attachment_feedback_loop_layout
    VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT = 1000339000,
  // Provided by VK_ARM_tensors
    VK_IMAGE_LAYOUT_TENSOR_ALIASING_ARM = 1000460000,
  // Provided by VK_KHR_video_encode_quantization_map
    VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR = 1000553000,
  // Provided by VK_EXT_zero_initialize_device_memory
    VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT = 1000620000,
  // Provided by VK_KHR_maintenance2
    VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL_KHR = VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL,
  // Provided by VK_KHR_maintenance2
    VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL_KHR = VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL,
  // Provided by VK_NV_shading_rate_image
    VK_IMAGE_LAYOUT_SHADING_RATE_OPTIMAL_NV = VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR,
  // Provided by VK_KHR_dynamic_rendering_local_read
    VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ_KHR = VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ,
  // Provided by VK_KHR_separate_depth_stencil_layouts
    VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL_KHR = VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL,
  // Provided by VK_KHR_separate_depth_stencil_layouts
    VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL_KHR = VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL,
  // Provided by VK_KHR_separate_depth_stencil_layouts
    VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL_KHR = VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL,
  // Provided by VK_KHR_separate_depth_stencil_layouts
    VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL_KHR = VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL,
  // Provided by VK_KHR_synchronization2
    VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR = VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL,
  // Provided by VK_KHR_synchronization2
    VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR = VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL,
} VkImageLayout;
```

## Description

The type(s) of device access supported by each layout are:

  * `VK_IMAGE_LAYOUT_UNDEFINED` specifies that the layout is unknown.
    Image memory cannot be transitioned into this layout.
    This layout can be used as the `initialLayout` member of
    [VkImageCreateInfo](VkImageCreateInfo.md).
    This layout can be used in place of the current image layout in a
    layout transition, but doing so will cause the contents of the image's
    memory to be undefined:.
  * `VK_IMAGE_LAYOUT_PREINITIALIZED` specifies that a linear image's
    memory is in a defined layout and can be populated by data, but that it
    has not yet been initialized by the driver.
    Image memory cannot be transitioned into this layout.
    This layout can be used as the `initialLayout` member of
    [VkImageCreateInfo](VkImageCreateInfo.md) when `tiling` is
    `VK_IMAGE_TILING_LINEAR`.
    This layout is intended to be used as the initial layout for an image
    whose contents are written by the host, and hence the data can be
    written to memory immediately, without first executing a layout
    transition.
  * `VK_IMAGE_LAYOUT_GENERAL` supports all types of device access,
    unless specified otherwise.
  * `VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT` specifies that an image's
    memory is in a defined layout and is zeroed, but that it has not yet
    been initialized by the driver.
    Image memory cannot be transitioned into this layout.
    This layout can be used as the `initialLayout` member of
    [VkImageCreateInfo](VkImageCreateInfo.md).
    This layout is intended to be used as the initial layout for an image
    whose contents are already zeroed, either from being explicitly set to
    zero by an application or from being allocated with
    `VK_MEMORY_ALLOCATE_ZERO_INITIALIZE_BIT_EXT`.
  * `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL` specifies a layout that must
    only be used with attachment accesses in the graphics pipeline.
  * `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL` specifies a layout allowing read
    only access as an attachment, or in shaders as a sampled image, combined
    image/sampler, or input attachment.
  * `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL` must only be used as a
    color or resolve attachment in a `VkFramebuffer`.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` usage flag set.
  * `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` specifies a
    layout for both the depth and stencil aspects of a depth/stencil format
    image allowing read and write access as a depth/stencil attachment.
    It is equivalent to `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` and
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`.
  * `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL` specifies a layout
    for both the depth and stencil aspects of a depth/stencil format image
    allowing read only access as a depth/stencil attachment or in shaders as
    a sampled image, combined image/sampler, or input attachment.
    It is equivalent to `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` and
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`.
  * `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
    specifies a layout for depth/stencil format images allowing read and
    write access to the stencil aspect as a stencil attachment, and read
    only access to the depth aspect as a depth attachment or in shaders as a
    sampled image, combined image/sampler, or input attachment.
    It is equivalent to `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` and
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`.
  * `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`
    specifies a layout for depth/stencil format images allowing read and
    write access to the depth aspect as a depth attachment, and read only
    access to the stencil aspect as a stencil attachment or in shaders as a
    sampled image, combined image/sampler, or input attachment.
    It is equivalent to `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` and
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`.
  * `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` specifies a layout for
    the depth aspect of a depth/stencil format image allowing read and write
    access as a depth attachment.
  * `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL` specifies a layout for the
    depth aspect of a depth/stencil format image allowing read-only access
    as a depth attachment or in shaders as a sampled image, combined
    image/sampler, or input attachment.
  * `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` specifies a layout for
    the stencil aspect of a depth/stencil format image allowing read and
    write access as a stencil attachment.
  * `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL` specifies a layout for
    the stencil aspect of a depth/stencil format image allowing read-only
    access as a stencil attachment or in shaders as a sampled image,
    combined image/sampler, or input attachment.
  * `VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL` specifies a layout
    allowing read-only access in a shader as a sampled image, combined
    image/sampler, or input attachment.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_SAMPLED_BIT` or
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` usage bits enabled.
  * `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` must only be used as a
    source image of a transfer command (see the definition of
    [`VK_PIPELINE_STAGE_TRANSFER_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-transfer)).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag set.
  * `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` must only be used as a
    destination image of a transfer command.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set.
  * `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR` must only be used for presenting
    a presentable image for display.
  * `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR` is valid only for shared
    presentable images, and must be used for any usage the image supports.
  * `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR` must
    only be used as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment)
or
    [shading rate image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-shading-rate-image).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage
    flag set.
  * `VK_IMAGE_LAYOUT_FRAGMENT_DENSITY_MAP_OPTIMAL_EXT` must only be
    used as a fragment density map attachment in a `VkRenderPass`.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT` usage flag set.
  * `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR` must only be used as a
    [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` usage flag set.
  * `VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR` is reserved for future use.
  * `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR` must only be used as an
    output [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input
    [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR` usage flag set.
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR` is reserved for future use.
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR` must only be used as an
    [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR` usage flag set.
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR` must only be used as an
    output [reconstructed picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input
    [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR` usage flag set.
  * `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` must only be
    used as either a color attachment or depth/stencil attachment and/or
    read-only access in a shader as a sampled image, combined image/sampler,
    or input attachment.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` usage flag
    set, and either the `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set, and
    either the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_SAMPLED_BIT` usage flags set.
  * `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ` must only be used as either
    a storage image, or a color or depth/stencil attachment and an input
    attachment.
    This layout is valid only for image subresources of images created with
    either the `VK_IMAGE_USAGE_STORAGE_BIT` usage flag set, or both the
    `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` and either of the
    `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` or
    `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` usage flags set.
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR` must only be
    used as a [quantization map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
    `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` usage flags set.
  * `VK_IMAGE_LAYOUT_TENSOR_ALIASING_ARM` specifies the layout that an
    image created with `VK_IMAGE_TILING_OPTIMAL` must be in, if the
    [`unifiedImageLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayouts) feature is
    disabled, or may be in if it is enabled, for it and a tensor bound to
    the same aliased range of memory to consistently interpret the data in
    memory.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing) for a complete set of rules for
    tensor/image aliasing.
    This layout is valid only for image subresources of images created with
    the `VK_IMAGE_USAGE_TENSOR_ALIASING_BIT_ARM` usage flag set.

The layout of each image subresource is not a state of the image subresource
itself, but is rather a property of how the data in memory is organized, and
thus for each mechanism of accessing an image in the API the application
must specify a parameter or structure member that indicates which image
layout the image subresource(s) are considered to be in when the image will
be accessed.
For transfer commands, this is a parameter to the command (see [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears)
and [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies)).
For use as a framebuffer attachment, this is a member in the substructures
of the [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) (see [Render Pass](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass)).
For use in a descriptor set, this is a member in the
[VkDescriptorImageInfo](VkDescriptorImageInfo.md) structure (see [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates)).

If the [`unifiedImageLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayouts) feature
is enabled, the `VK_IMAGE_LAYOUT_GENERAL` image layout may be used in
place of the other layouts where allowed with no loss of performance.

**NOTE**
`VK_IMAGE_LAYOUT_GENERAL` can be a useful catch-all image layout, but
there are situations where a dedicated image layout must be used instead.
Some examples include:

  * `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
  * `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`
  * `VK_IMAGE_LAYOUT_VIDEO_DECODE_SRC_KHR`,
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DST_KHR`, and
    `VK_IMAGE_LAYOUT_VIDEO_DECODE_DPB_KHR`
    without the
    [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo)
    feature
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_SRC_KHR`,
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DST_KHR`, and
    `VK_IMAGE_LAYOUT_VIDEO_ENCODE_DPB_KHR`
    without the
    [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo)
    feature
  * `VK_IMAGE_LAYOUT_VIDEO_ENCODE_QUANTIZATION_MAP_KHR`
    without the
    [`unifiedImageLayoutsVideo`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayoutsVideo)
    feature

**NOTE**
While `VK_IMAGE_LAYOUT_GENERAL` suggests that all types of device access
are possible, it does not mean that all patterns of memory accesses are safe
in all situations.
[Common Render Pass Data Races](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#common-render-pass-data-races) outlines
some situations where data races are unavoidable.
For example, when a subresource is used as both an attachment and a sampled
image (i.e., not an input attachment), [enabling
feedback loop](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-feedbackloop) adds extra guarantees which `VK_IMAGE_LAYOUT_GENERAL`
alone does not.

## See Also

reflink:VK_VERSION_1_0, [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md), `VkAttachmentReference`, [VkAttachmentReference2](VkAttachmentReference2.md), `VkAttachmentReferenceStencilLayout`, [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md), [VkCopyImageInfo2](VkCopyImageInfo2.md), [VkCopyImageToBufferInfo2](VkCopyImageToBufferInfo2.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md), [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md), `VkDataGraphPipelineResourceInfoImageLayoutARM`, [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md), [VkHostImageLayoutTransitionInfo](VkHostImageLayoutTransitionInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), `VkImageDescriptorInfoEXT`, [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md), [VkPhysicalDeviceVulkan14Properties](VkPhysicalDeviceVulkan14Properties.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md), [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), [VkResolveImageInfo2](VkResolveImageInfo2.md), [vkBindOpticalFlowSessionImageNV](vkBindOpticalFlowSessionImageNV.md), [vkCmdBindInvocationMaskHUAWEI](vkCmdBindInvocationMaskHUAWEI.md), [vkCmdBindShadingRateImageNV](vkCmdBindShadingRateImageNV.md), [vkCmdBlitImage](vkCmdBlitImage.md), [vkCmdClearColorImage](vkCmdClearColorImage.md), [vkCmdClearDepthStencilImage](vkCmdClearDepthStencilImage.md), [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md), [vkCmdCopyImage](vkCmdCopyImage.md), [vkCmdCopyImageToBuffer](vkCmdCopyImageToBuffer.md), [vkCmdCopyMemoryToImageIndirectNV](vkCmdCopyMemoryToImageIndirectNV.md), [vkCmdResolveImage](vkCmdResolveImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md), [VkAttachmentReference2](VkAttachmentReference2.md), [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md), [VkCopyImageInfo2](VkCopyImageInfo2.md), [VkCopyImageToBufferInfo2](VkCopyImageToBufferInfo2.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md), [VkCopyMemoryToImageInfo](VkCopyMemoryToImageInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md), [VkHostImageLayoutTransitionInfo](VkHostImageLayoutTransitionInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md), [VkPhysicalDeviceVulkan14Properties](VkPhysicalDeviceVulkan14Properties.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md), [VkRenderingFragmentDensityMapAttachmentInfoEXT](VkRenderingFragmentDensityMapAttachmentInfoEXT.md), [VkRenderingFragmentShadingRateAttachmentInfoKHR](VkRenderingFragmentShadingRateAttachmentInfoKHR.md), [VkResolveImageInfo2](VkResolveImageInfo2.md), [vkBindOpticalFlowSessionImageNV](vkBindOpticalFlowSessionImageNV.md), [vkCmdBindInvocationMaskHUAWEI](vkCmdBindInvocationMaskHUAWEI.md), [vkCmdBindShadingRateImageNV](vkCmdBindShadingRateImageNV.md), [vkCmdBlitImage](vkCmdBlitImage.md), [vkCmdClearColorImage](vkCmdClearColorImage.md).
