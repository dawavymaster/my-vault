---
title: "VkQueryResultFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkQueryResultFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueryResultFlagBits - Bitmask specifying how and when query results are returned

## C Specification

Bits which can be set in [vkGetQueryPoolResults](vkGetQueryPoolResults.md)::`flags` and
[vkCmdCopyQueryPoolResults](vkCmdCopyQueryPoolResults.md)::`flags`, specifying how and when
results are returned, are:

```c
typedef enum VkQueryResultFlagBits {
    VK_QUERY_RESULT_64_BIT = 0x00000001,
    VK_QUERY_RESULT_WAIT_BIT = 0x00000002,
    VK_QUERY_RESULT_WITH_AVAILABILITY_BIT = 0x00000004,
    VK_QUERY_RESULT_PARTIAL_BIT = 0x00000008,
  // Provided by VK_KHR_video_queue
    VK_QUERY_RESULT_WITH_STATUS_BIT_KHR = 0x00000010,
} VkQueryResultFlagBits;
```

## Description

  * `VK_QUERY_RESULT_64_BIT` specifies the results will be written as an
    array of 64-bit unsigned integer values.
    If this bit is not set, the results will be written as an array of
    32-bit unsigned integer values.
  * `VK_QUERY_RESULT_WAIT_BIT` specifies that Vulkan will wait for each
    query's status to become available before retrieving its results.
  * `VK_QUERY_RESULT_WITH_AVAILABILITY_BIT` specifies that the
    availability status accompanies the results.
  * `VK_QUERY_RESULT_PARTIAL_BIT` specifies that returning partial
    results is acceptable.
  * `VK_QUERY_RESULT_WITH_STATUS_BIT_KHR` specifies that the last value
    returned in the query is a `VkQueryResultStatusKHR` value.
    See [result status query](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-result-status-only) for information
    on how an application can determine whether the use of this flag bit is
    supported.

## See Also

reflink:VK_VERSION_1_0, tlink:VkQueryResultFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueryResultFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdCopyQueryPoolResults](vkCmdCopyQueryPoolResults.md), [vkGetQueryPoolResults](vkGetQueryPoolResults.md).
