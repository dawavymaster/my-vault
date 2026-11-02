---
title: "VkVideoInlineQueryInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoInlineQueryInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoInlineQueryInfoKHR - Structure specifying inline query information for video coding commands

## C Specification

The `VkVideoInlineQueryInfoKHR` structure is defined as:

```c
typedef struct VkVideoInlineQueryInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkQueryPool        queryPool;
    uint32_t           firstQuery;
    uint32_t           queryCount;
} VkVideoInlineQueryInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `queryPool` is `VK_NULL_HANDLE` or a valid handle to a
    `VkQueryPool` object that will manage the results of the queries.
  * `firstQuery` is the query index within the query pool that will
    contain the query results for the first video coding operation.
    The query results of subsequent video coding operations will be
    contained by subsequent query indices.
  * `queryCount` is the number of queries to execute.
**NOTE**
In practice, if `queryPool` is not `VK_NULL_HANDLE`, then
`queryCount` will always have to match the number of video coding
operations issued by the video coding command this structure is specified
to, meaning that using inline queries in a video coding command will always
execute a query for each issued video coding operation.

## Description

This structure can be included in the `pNext` chain of the input
parameter structure of video coding commands.

  * In the `pNext` chain of the `pDecodeInfo` parameter of the
    [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md) command to execute a query for each video
    decode operation issued by the command.
  * In the `pNext` chain of the `pEncodeInfo` parameter of the
    [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md) command to execute a query for each video
    encode operation issued by the command.

### Valid Usage
  * 
    If `queryPool` is not `VK_NULL_HANDLE`, then `firstQuery`
    must be less than the number of queries in `queryPool`
  * 
    If `queryPool` is not `VK_NULL_HANDLE`, then the sum of
    `firstQuery` and `queryCount` must be less than or equal to the
    number of queries in `queryPool`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_INLINE_QUERY_INFO_KHR`
*  If `queryPool` is not dlink:VK_NULL_HANDLE, `queryPool` must be a valid `VkQueryPool` handle

### Structure Chaining
Extends the structures::
  * [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md)
  * [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_maintenance1, `VkQueryPool`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoInlineQueryInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoDecodeInfoKHR](VkVideoDecodeInfoKHR.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [vkCmdDecodeVideoKHR](vkCmdDecodeVideoKHR.md), [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md).
