---
title: "vkCmdEndQuery"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdEndQuery

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdEndQuery - Ends a query

## C Specification

To end a query after the set of desired commands is recorded, call:

```c
void vkCmdEndQuery(
    VkCommandBuffer                             commandBuffer,
    VkQueryPool                                 queryPool,
    uint32_t                                    query);
```

## Parameters

  * `commandBuffer` is the command buffer into which this command will
    be recorded.
  * `queryPool` is the query pool that is managing the results of the
    query.
  * `query` is the query index within the query pool where the result is
    stored.

## Description

The command completes the query in `queryPool` identified by
`query`, and marks it as available.

This command defines an execution dependency between other query commands
that reference the same query.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `query` that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the operation of this command.

If the `queryType` of the pool is `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`,
this command also defines an execution dependency on commands that were
submitted before it, and ending the timer.

The first synchronization scope includes all commands that occur earlier in
submission order.

The second synchronization scope includes only the ending of the timer.

Calling `vkCmdEndQuery` is equivalent to calling
[vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md) with the `index` parameter set to zero.

### Valid Usage
  * 
    All queries used by the command must be
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active)
  * 
    `query` must be less than the number of queries in `queryPool`
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    If `vkCmdEndQuery` is called within a render pass instance, the sum
    of `query` and the number of bits set in the current subpass's view
    mask must be less than or equal to the number of queries in
    `queryPool`
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` and one or more of the
    counters used to create `queryPool` was
    `VK_PERFORMANCE_COUNTER_SCOPE_COMMAND_BUFFER_KHR`, the
    `vkCmdEndQuery` must be the last recorded command in
    `commandBuffer`
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` and one or more of the
    counters used to create `queryPool` was
    `VK_PERFORMANCE_COUNTER_SCOPE_RENDER_PASS_KHR`, the
    `vkCmdEndQuery` must not be recorded within a render pass instance

  * 
    If called within a subpass of a render pass instance, the corresponding
    [vkCmdBeginQuery](vkCmdBeginQuery.md)* command must have been called previously within
    the same subpass
  * 
    This command must not be recorded when
    per-tile execution model is
    enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `queryPool` must be a valid `VkQueryPool` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must not be called between suspended render pass instances
*  Both of `commandBuffer`, and `queryPool` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action + 
State
```

### Conditional Rendering
vkCmdEndQuery is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkQueryPool`, [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEndQuery).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md).
