---
title: "VkImageUsageFlagBits2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageUsageFlagBits2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageUsageFlagBits2KHR - Bitmask specifying intended use of an image

## C Specification

Bits which can be set in
[VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`, specifying intended
usage of an image, are:

```c
typedef VkFlags64 VkImageUsageFlagBits2KHR;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_TRANSFER_SRC_BIT_KHR = 0x00000001ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_TRANSFER_DST_BIT_KHR = 0x00000002ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_SAMPLED_BIT_KHR = 0x00000004ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_STORAGE_BIT_KHR = 0x00000008ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_COLOR_ATTACHMENT_BIT_KHR = 0x00000010ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_DEPTH_STENCIL_ATTACHMENT_BIT_KHR = 0x00000020ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_TRANSIENT_ATTACHMENT_BIT_KHR = 0x00000040ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_INPUT_ATTACHMENT_BIT_KHR = 0x00000080ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR = 0x00000100ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_FRAGMENT_DENSITY_MAP_BIT_EXT = 0x00000200ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_DECODE_DST_BIT_KHR = 0x00000400ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_DECODE_SRC_BIT_KHR = 0x00000800ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_DECODE_DPB_BIT_KHR = 0x00001000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_ENCODE_DST_BIT_KHR = 0x00002000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_ENCODE_SRC_BIT_KHR = 0x00004000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_ENCODE_DPB_BIT_KHR = 0x00008000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_INVOCATION_MASK_BIT_HUAWEI = 0x00040000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT = 0x00080000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_SAMPLE_WEIGHT_BIT_QCOM = 0x00100000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_SAMPLE_BLOCK_MATCH_BIT_QCOM = 0x00200000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_HOST_TRANSFER_BIT_KHR = 0x00400000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_TENSOR_ALIASING_BIT_ARM = 0x00800000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR = 0x02000000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR = 0x04000000ULL;
static const VkImageUsageFlagBits2KHR VK_IMAGE_USAGE_2_TILE_MEMORY_BIT_QCOM = 0x08000000ULL;

```

## Description

  * `VK_IMAGE_USAGE_2_TRANSFER_SRC_BIT_KHR` specifies that the image
    can be used as the source of a transfer command.
  * `VK_IMAGE_USAGE_2_TRANSFER_DST_BIT_KHR` specifies that the image
    can be used as the destination of a transfer command.
  * `VK_IMAGE_USAGE_2_SAMPLED_BIT_KHR` specifies that the image can be
    used to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot either of type
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and be sampled by a
    shader.
  * `VK_IMAGE_USAGE_2_STORAGE_BIT_KHR` specifies that the image can be
    used to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`.
  * `VK_IMAGE_USAGE_2_COLOR_ATTACHMENT_BIT_KHR` specifies that the image
    can be used to create a `VkImageView` suitable for use as a color
    or resolve attachment in a `VkFramebuffer`.
  * `VK_IMAGE_USAGE_2_DEPTH_STENCIL_ATTACHMENT_BIT_KHR` specifies that
    the image can be used to create a `VkImageView` suitable for use as
    a depth/stencil
    or depth/stencil resolve
    attachment in a `VkFramebuffer`.
  * `VK_IMAGE_USAGE_2_TRANSIENT_ATTACHMENT_BIT_KHR` specifies that
    implementations may support using [memory allocations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory) with
    the `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` to back an image with
    this usage.
    This bit can be set for any image that can be used to create a
    `VkImageView` suitable for use as a color, resolve, depth/stencil,
    or input attachment.
  * `VK_IMAGE_USAGE_2_INPUT_ATTACHMENT_BIT_KHR` specifies that the image
    can be used to create a `VkImageView` suitable for occupying a
    `VkDescriptorSet` slot of type
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`; be read from a shader as an
    input attachment; and be used as an input attachment in a framebuffer.
  * `VK_IMAGE_USAGE_2_FRAGMENT_DENSITY_MAP_BIT_EXT` specifies that the
    image can be used to create a `VkImageView` suitable for use as a
    [fragment density map image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymapops).
  * `VK_IMAGE_USAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
    specifies that the image can be used to create a `VkImageView`
    suitable for use as a
    [fragment shading rate
    attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment)
or
    [shading rate image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-shading-rate-image)
  * `VK_IMAGE_USAGE_2_VIDEO_DECODE_DST_BIT_KHR` specifies that the image
    can be used as a [decode output picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#decode-output-picture) in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_IMAGE_USAGE_2_VIDEO_DECODE_SRC_BIT_KHR` is reserved for future
    use.
  * `VK_IMAGE_USAGE_2_VIDEO_DECODE_DPB_BIT_KHR` specifies that the image
    can be used as an output [reconstructed
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a
    [video decode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-decode-operations).
  * `VK_IMAGE_USAGE_2_VIDEO_ENCODE_DST_BIT_KHR` is reserved for future
    use.
  * `VK_IMAGE_USAGE_2_VIDEO_ENCODE_SRC_BIT_KHR` specifies that the image
    can be used as an [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_2_VIDEO_ENCODE_DPB_BIT_KHR` specifies that the image
    can be used as an output [reconstructed
    picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reconstructed-picture) or an input [reference picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#reference-picture) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_2_ATTACHMENT_FEEDBACK_LOOP_BIT_EXT` specifies that
    the image can be used as a color or depth/stencil attachment with
    [feedback loop enabled](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-feedbackloop).
  * `VK_IMAGE_USAGE_2_TILE_MEMORY_BIT_QCOM` specifies that the image
    can be bound to `VkDeviceMemory` allocated from a
    `VkMemoryHeap` with the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM`
    property.
  * `VK_IMAGE_USAGE_2_HOST_TRANSFER_BIT_KHR` specifies that the image
    can be used with host copy commands and host layout transitions.
  * `VK_IMAGE_USAGE_2_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR`
    specifies that the image can be used as a
    [quantization delta map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-delta-map) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_2_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR` specifies that
    the image can be used as an [emphasis map](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-emphasis-map) in a
    [video encode operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-operations).
  * `VK_IMAGE_USAGE_2_TENSOR_ALIASING_BIT_ARM` specifies that the image
    can be transitioned to the `VK_IMAGE_LAYOUT_TENSOR_ALIASING_ARM`
    layout.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing) for a complete set of rules for
    tensor/image aliasing.

## See Also

reflink:VK_KHR_extended_flags, tlink:VkImageUsageFlags2KHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageUsageFlagBits2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md).
