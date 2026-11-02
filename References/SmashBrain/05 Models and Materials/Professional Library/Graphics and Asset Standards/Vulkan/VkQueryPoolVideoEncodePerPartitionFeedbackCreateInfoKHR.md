---
title: "VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR - Structure specifying enabled per picture partition video encode feedback values

## C Specification

The `VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR` structure
is defined as:

```c
typedef struct VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR {
    VkStructureType                              sType;
    const void*                                  pNext;
    uint32_t                                     maxPerPartitionFeedbackEntries;
    VkVideoEncodePerPartitionFeedbackFlagsKHR    perPartitionEncodeFeedbackFlags;
} VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `maxPerPartitionFeedbackEntries` specifies the maximum number of
    picture partitions for which per picture partition video encode feedback
    values can be captured by queries of the new pool.
  * `perPartitionEncodeFeedbackFlags` is a bitmask of
    [VkVideoEncodePerPartitionFeedbackFlagBitsKHR](VkVideoEncodePerPartitionFeedbackFlagBitsKHR.md) values specifying the
    set of enabled per picture partition video encode feedback values
    captured by queries of the new pool.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUERY_POOL_VIDEO_ENCODE_PER_PARTITION_FEEDBACK_CREATE_INFO_KHR`
*  If `perPartitionEncodeFeedbackFlags` is not `0`, `perPartitionEncodeFeedbackFlags` must be a valid combination of [VkVideoEncodePerPartitionFeedbackFlagBitsKHR](VkVideoEncodePerPartitionFeedbackFlagBitsKHR.md) values

### Structure Chaining
Extends the structure::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)

## See Also

reflink:VK_KHR_video_encode_feedback2, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodePerPartitionFeedbackFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueryPoolVideoEncodePerPartitionFeedbackCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [VkVideoEncodePerPartitionFeedbackFlagBitsKHR](VkVideoEncodePerPartitionFeedbackFlagBitsKHR.md).
