---
title: "VkVideoEncodePerPartitionFeedbackFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodePerPartitionFeedbackFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodePerPartitionFeedbackFlagBitsKHR - Bits specifying queried per picture partition video encode feedback values

## C Specification

Bits which can be set in
[VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md)::`perPartitionEncodeFeedbackFlags`
for video encode feedback query pools are:

```c
typedef enum VkVideoEncodePerPartitionFeedbackFlagBitsKHR {
    VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_STATUS_BIT_KHR = 0x00000001,
    VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_BITSTREAM_BUFFER_OFFSET_BIT_KHR = 0x00000002,
    VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_BITSTREAM_BYTES_WRITTEN_BIT_KHR = 0x00000004,
} VkVideoEncodePerPartitionFeedbackFlagBitsKHR;
```

## Description

  * `VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_STATUS_BIT_KHR` specifies
    that queries managed by the pool will capture the result status of each
    encoded picture partition.
    These result status values are reported as `VkQueryResultStatusKHR`
    values, similar to [result status queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-result-status-only)
    but indicate the result status of the encoding of individual picture
    partitions instead of that of the whole video encode operation.
  * `VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_BITSTREAM_BUFFER_OFFSET_BIT_KHR`
    specifies that queries managed by the pool will capture the byte offset
    of the bitstream data of the corresponding picture partition written to
    the bitstream buffer specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer` relative to the offset
    specified in [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBufferOffset`.
  * `VK_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_BITSTREAM_BYTES_WRITTEN_BIT_KHR`
    specifies that queries managed by the pool will capture the number of
    bytes written by the video encode operation for the corresponding
    picture partition to the bitstream buffer specified in
    [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)::`dstBuffer`.

The bitstream offsets reported for subsequent picture partitions are always
monotonically increasing and the bitstream buffer ranges corresponding to
individual picture partitions do not overlap.

**NOTE**
The bitstream range corresponding to the entire frame, as reported through
the `VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BUFFER_OFFSET_BIT_KHR` and
`VK_VIDEO_ENCODE_FEEDBACK_BITSTREAM_BYTES_WRITTEN_BIT_KHR` feedback
values may contain additional data such as frame headers.
In addition, certain implementations or video compression standards may have
additional payloads in between subsequent picture partitions.
For example, AV1 bitstreams contain the `tile_size_minus_1` syntax
element in between subsequent tiles that are not part of the actual tile
data.
Therefore the specification only guarantees monotonically increasing offsets
and non-overlapping ranges for picture partitions but does not guarantee
that the picture partition ranges are tightly packed or that the union of
the picture partition ranges covers the entire range of the bitstream
output.

When retrieving the results of video encode feedback queries with per
picture partition video encode feedback values, the values corresponding to
each enabled per picture partition video encode feedback are written for
each encoded picture partition in the order of the bits defined above, in
picture-partition-major order.

If the video encode operation results in more encoded picture partitions
than the `maxPerPartitionFeedbackEntries` specified in the
[VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md) structure the
query pool was created with, then the per picture partition feedback values
corresponding to additional picture partitions are not available for
retrieval.

If the per picture partition feedback status is negative, then all other per
partition feedback values corresponding to that picture partition will be
undefined:.
Specifically, implementations may report a per picture partition feedback
status of
`VK_QUERY_RESULT_STATUS_INSUFFICIENT_BITSTREAM_BUFFER_RANGE_KHR` for the
picture partition(s) whose encoded bitstream data no longer fit into the
destination video bitstream buffer range.

## See Also

reflink:VK_KHR_video_encode_feedback2, tlink:VkVideoEncodePerPartitionFeedbackFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodePerPartitionFeedbackFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR](VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md).
