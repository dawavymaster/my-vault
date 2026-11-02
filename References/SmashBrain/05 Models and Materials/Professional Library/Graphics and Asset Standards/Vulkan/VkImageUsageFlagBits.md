---
title: "VkImageUsageFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageUsageFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageUsageFlagBits - Bitmask specifying intended usage of an image

## C Specification

Bits which can be set in

  * [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md)::`usage`
  * [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md)::`stencilUsage`
  * [VkImageCreateInfo](VkImageCreateInfo.md)::`usage`

specify intended usage of an image, and are:

```c
typedef enum VkImageUsageFlagBits {
    VK_IMAGE_USAGE_TRANSFER_SRC_BIT = 0x00000001,
    VK_IMAGE_USAGE_TRANSFER_DST_BIT = 0x00000002,
    VK_IMAGE_USAGE_SAMPLED_BIT = 0x00000004,
    VK_IMAGE_USAGE_STORAGE_BIT = 0x00000008,
    VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT = 0x00000010,
    VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT = 0x00000020,
    VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT = 0x00000040,
    VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT = 0x00000080,
  // Provided by VK_VERSION_1_4
    VK_IMAGE_USAGE_HOST_TRANSFER_BIT = 0x00400000,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR = 0x00000400,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR = 0x00000800,
  // Provided by VK_KHR_video_decode_queue
    VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR = 0x00001000,
  // Provided by VK_EXT_fragment_density_map
    VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT = 0x00000200,
  // Provided by VK_KHR_fragment_shading_rate
    VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR = 0x00000100,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR = 0x00002000,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR = 0x00004000,
  // Provided by VK_KHR_video_encode_queue
    VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR = 0x00008000,
  // Provided by VK_EXT_attachment_feedback_loop_layout
    VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT = 0x00080000,
  // Provided by VK_HUAWEI_invocation_mask
    VK_IMAGE_USAGE_INVOCATION_MASK_BIT_HUAWEI = 0x00040000,
  // Provided by VK_QCOM_image_processing
    VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM = 0x00100000,
  // Provided by VK_QCOM_image_processing
    VK_IMAGE_USAGE_SAMPLE_BLOCK_MATCH_BIT_QCOM = 0x00200000,
  // Provided by VK_ARM_tensors
    VK_IMAGE_USAGE_TENSOR_ALIASING_BIT_ARM = 0x00800000,
  // Provided by VK_QCOM_tile_memory_heap
    VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM = 0x08000000,
  // Provided by VK_KHR_video_encode_quantization_map
    VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR = 0x02000000,
  // Provided by VK_KHR_video_encode_quantization_map
    VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR = 0x04000000,
  // Provided by VK_NV_shading_rate_image
    VK_IMAGE_USAGE_SHADING_RATE_IMAGE_BIT_NV = VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR,
  // Provided by VK_EXT_host_image_copy
    VK_IMAGE_USAGE_HOST_TRANSFER_BIT_EXT = VK_IMAGE_USAGE_HOST_TRANSFER_BIT,
} VkImageUsageFlagBits;
```

## Description

  * `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` specifies that the image can be
    used as the source of a transfer command.
  * `VK_IMAGE_USAGE_TRANSFER_DST_BIT` specifies that the image can be
    used as the destination of a transfer command.
  * `VK_IMAGE_USAGE_SAMPLED_BIT` specifies that the image can be used
    to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot either of type
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and be sampled by a
    shader.
  * `VK_IMAGE_USAGE_STORAGE_BIT` specifies that the image can be used
    to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`.
  * `VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT` specifies that the image can
    be used to create a `VkImageView` suitable for use as a color or
    resolve attachment in a `VkFramebuffer`.
  * `VK_IMAGE_USAGE_DEPTH_STENCIL_ATTACHMENT_BIT` specifies that the
    image can be used to create a `VkImageView` suitable for use as a
    depth/stencil
    or depth/stencil resolve
    attachment in a `VkFramebuffer`.
  * `VK_IMAGE_USAGE_TRANSIENT_ATTACHMENT_BIT` specifies that
    implementations may support using [memory allocations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory) with
    the `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` to back an image with
    this usage.
    This bit can be set for any image that can be used to create a
    `VkImageView` suitable for use as a color, resolve, depth/stencil,
    or input attachment.
  * `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT` specifies that the image can
    be used to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`; be read from a shader as an
    input attachment; and be used as an input attachment in a framebuffer.
  * `VK_IMAGE_USAGE_FRAGMENT_DENSITY_MAP_BIT_EXT` specifies that the
    image can be used to create a `VkImageView` suitable for use as a
    [fragment density map image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymapops).
  * `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` specifies
    that the image can be used to create a `VkImageView` suitable for
    use as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment)
or
    [shading rate image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-shading-rate-image)
  * `VK_IMAGE_USAGE_VIDEO_DECODE_DST_BIT_KHR` specifies that the image
    can be used as a [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_IMAGE_USAGE_VIDEO_DECODE_SRC_BIT_KHR` is reserved for future
    use.
  * `VK_IMAGE_USAGE_VIDEO_DECODE_DPB_BIT_KHR` specifies that the image
    can be used as an output [reconstructed
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_IMAGE_USAGE_VIDEO_ENCODE_DST_BIT_KHR` is reserved for future
    use.
  * `VK_IMAGE_USAGE_VIDEO_ENCODE_SRC_BIT_KHR` specifies that the image
    can be used as an [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_VIDEO_ENCODE_DPB_BIT_KHR` specifies that the image
    can be used as an output [reconstructed
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` specifies that the
    image can be used as a color or depth/stencil attachment with
    [feedback loop enabled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-feedbackloop).
  * `VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM` specifies that the image
    can be used as a weight image in [weight image
    sampling operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-weightimage).
  * `VK_IMAGE_USAGE_SAMPLE_BLOCK_MATCH_BIT_QCOM` specifies that the
    image can be used in [block matching operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-blockmatch).
  * `VK_IMAGE_USAGE_TILE_MEMORY_BIT_QCOM` specifies that the image can
    be bound to `VkDeviceMemory` allocated from a `VkMemoryHeap`
    with the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property.
  * `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` specifies that the image can be
    used with host copy commands and host layout transitions.
  * `VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    specifies that the image can be used as a
    [quantization delta map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-delta-map) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` specifies that
    the image can be used as an [emphasis map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-emphasis-map) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_TENSOR_ALIASING_BIT_ARM` specifies that the image
    can be transitioned to the `VK_IMAGE_LAYOUT_TENSOR_ALIASING_ARM`
    layout.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing) for a complete set of rules for
    tensor/image aliasing.

## See Also

reflink:VK_VERSION_1_0, tlink:VkImageUsageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageUsageFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageStencilUsageCreateInfo](VkImageStencilUsageCreateInfo.md), [VkImageViewUsageCreateInfo](VkImageViewUsageCreateInfo.md).
