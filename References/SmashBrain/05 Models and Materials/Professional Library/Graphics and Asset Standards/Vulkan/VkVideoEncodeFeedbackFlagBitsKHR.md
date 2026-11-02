---
title: "VkVideoEncodeFeedbackFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeFeedbackFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeFeedbackFlagBitsKHR - Bits specifying queried video encode feedback values

## C Specification

Bits which can be set in
`VkQueryPoolVideoEncodeFeedbackCreateInfoKHR`::`encodeFeedbackFlags`
for video encode feedback query pools are:

```c
typedef enum VkVideoEncodeFeedbackFlagBitsKHR {
    VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BUFFER_OFFSET_BIT_KHR = 0x00000001,
    VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BYTES_WRITTEN_BIT_KHR = 0x00000002,
    VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_HAS_OVERRIDES_BIT_KHR = 0x00000004,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR = 0x00000008,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_MIN_QUANTIZATION_BIT_KHR = 0x00000010,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_MAX_QUANTIZATION_BIT_KHR = 0x00000020,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR = 0x00000040,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR = 0x00000080,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR = 0x00000100,
  // Provided by VK_KHR_video_encode_feedback2
    VK_VIDEO_ENCODE_FEEDBACK_PICTURE_PARTITION_COUNT_BIT_KHR = 0x00000200,
} VkVideoEncodeFeedbackFlagBitsKHR;
```

## Description

  * `VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BUFFER_OFFSET_BIT_KHR` specifies
    that queries managed by the pool will capture the byte offset of the
    bitstream data written by the video encode operation to the bitstream
    buffer specified in [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer` relative
    to the offset specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBufferOffset`.
    For the first video encode operation issued by any
    [video encode command](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-encode-commands), this value will always
    be zero, meaning that bitstream data is always written to the buffer
    specified in [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer` starting from
    the offset specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBufferOffset`.
  * `VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BYTES_WRITTEN_BIT_KHR` specifies
    that queries managed by the pool will capture the number of bytes
    written by the video encode operation to the bitstream buffer specified
    in [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer`.
  * `VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_HAS_OVERRIDES_BIT_KHR` specifies
    that queries managed by the pool will capture a boolean value indicating
    that the data written to the bitstream buffer specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer` contains
    [overridden parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-overrides).
  * `VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR` specifies
    that queries managed by the pool will capture the average quantization
    used across the encoded coding blocks.
  * `VK_VIDEO_ENCODE_FEEDBACK_MIN_QUANTIZATION_BIT_KHR` specifies that
    queries managed by the pool will capture the minimum quantization used
    across the encoded coding blocks.
  * `VK_VIDEO_ENCODE_FEEDBACK_MAX_QUANTIZATION_BIT_KHR` specifies that
    queries managed by the pool will capture the maximum quantization used
    across the encoded coding blocks.
  * `VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR` specifies that
    queries managed by the pool will capture the number of pixels encoded as
    intra blocks, including or excluding any skipped blocks, as described
    below.
  * `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR` specifies that
    queries managed by the pool will capture the number of pixels encoded as
    inter blocks, including or excluding any skipped blocks, as described
    below.
  * `VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR` specifies that
    queries managed by the pool will capture the number of pixels encoded as
    skipped blocks.
  * `VK_VIDEO_ENCODE_FEEDBACK_PICTURE_PARTITION_COUNT_BIT_KHR` specifies
    that queries managed by the pool will capture the number of encoded
    picture partitions.

The average, minimum, and maximum quantization values captured when
`VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR`,
`VK_VIDEO_ENCODE_FEEDBACK_MIN_QUANTIZATION_BIT_KHR`, and/or
`VK_VIDEO_ENCODE_FEEDBACK_MAX_QUANTIZATION_BIT_KHR` are specified,
respectively, depend on the used video profile:

  * In case of [H.264 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-profile), this value is
    a signed integer indicating the average, minimum, or maximum QP used
    across the encoded coding blocks, respectively.
  * In case of [H.265 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-profile) this value is a
    signed integer indicating the average, minimum, or maximum QP used
    across the encoded coding blocks, respectively.
  * In case of [AV1 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile) this value is an
    unsigned integer indicating the average, minimum, or maximum quantizer
    index used across the encoded coding blocks, respectively.

The rounding mode used to calculate the average value captured when
`VK_VIDEO_ENCODE_FEEDBACK_AVERAGE_QUANTIZATION_BIT_KHR` is specified is
undefined:.

The number of pixels captured when
`VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR`,
`VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`, and/or
`VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR` are specified includes
padding pixels beyond the requested coded extent that are part of the
complete coding blocks encoded for the picture.

If `VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR` is not supported
for a video encode profile, then the results captured for
`VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR` and
`VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR` will always include
pixels in any intra or inter blocks, respectively, that are encoded as
skipped blocks.
Otherwise, the behavior depends on the used video profile:

  * In case of [H.264 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-profile), skipped blocks
    are always inter blocks and the results captured for
    `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR` will always include
    pixels encoded as skipped blocks.
**NOTE**
Implementations that would otherwise not count skipped pixels as inter
pixels can simply sum the captured non-skipped inter pixel count and skipped
pixel counts in the reported value for
`VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`.
  * In case of [H.265 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h265-profile), skipped blocks
    are always inter blocks and the results captured for
    `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR` will always include
    pixels encoded as skipped blocks.
**NOTE**
Implementations that would otherwise not count skipped pixels as inter
pixels can simply sum the captured non-skipped inter pixel count and skipped
pixel counts in the reported value for
`VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`.
  * In case of [AV1 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile), both inter and
    intra blocks can be skipped blocks.
    Implementations should include any pixels encoded as skipped intra or
    inter blocks in the results captured for
    `VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR` and
    `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`, respectively, if
    possible.
    However, some implementations may not be able to do so if they do not
    differentiate between skipped intra and inter blocks.
    Therefore, in case of [AV1 encode profiles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile) that do
    support `VK_VIDEO_ENCODE_FEEDBACK_SKIPPED_PIXELS_BIT_KHR`
    implementations must either include skipped pixels part of intra and
    inter blocks in both or neither of the results captured by
    `VK_VIDEO_ENCODE_FEEDBACK_INTRA_PIXELS_BIT_KHR` and
    `VK_VIDEO_ENCODE_FEEDBACK_INTER_PIXELS_BIT_KHR`, respectively.
**NOTE**
Applications can detect whether the reported intra and inter pixel counts
include the skipped pixels or not, by checking whether the sum of the intra
and inter pixels adds up to the coded extent padded to entire coding blocks.

When retrieving the results of video encode feedback queries, the values
corresponding to each enabled video encode feedback are written in the order
of the bits defined above, followed by an optional value indicating
availability or result status if `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT`
or `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR` is specified, respectively.
If [per picture partition
feedback](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-video-encode-per-partition-feedback) is enabled, this is followed by the values corresponding to each
enabled per picture partition video encode feedback for each encoded picture
partition but at most for
[VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md)::`maxPerPartitionFeedbackEntries`
number of picture partitions, in picture-partition-major order.

If the result status of a video encode feedback query is negative, then the
results of all enabled video encode feedback values will be undefined:.

**NOTE**
Applications should always specify `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR`
when retrieving the results of video encode feedback queries and ignore such
undefined: video encode feedback values for any
[unsuccessfully](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-unsuccessful) completed video encode operations.

## See Also

reflink:VK_KHR_video_encode_queue, tlink:VkVideoEncodeFeedbackFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeFeedbackFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md).
