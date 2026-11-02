---
title: "vkCmdBeginQuery"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginQuery

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginQuery - Begin a query

## C Specification

To begin a query, call:

```c
void vkCmdBeginQuery(
    VkCommandBuffer                             commandBuffer,
    VkQueryPool                                 queryPool,
    uint32_t                                    query,
    VkQueryControlFlags                         flags);
```

## Parameters

  * `commandBuffer` is the command buffer into which this command will
    be recorded.
  * `queryPool` is the query pool that will manage the results of the
    query.
  * `query` is the query index within the query pool that will contain
    the results.
  * `flags` is a bitmask of `VkQueryControlFlagBits` specifying
    constraints on the types of queries that can be performed.

## Description

If the `queryType` of the pool is `VK_QUERY_TYPE_OCCLUSION` and
`flags` contains `VK_QUERY_CONTROL_PRECISE_BIT`, an implementation
must return a result that matches the actual number of samples passed.
This is described in more detail in [Occlusion Queries](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-occlusion).

Calling `vkCmdBeginQuery` is equivalent to calling
[vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md) with the `index` parameter set to zero.

After beginning a query, that query is considered _active_ within the
command buffer it was called in until that same query is ended.
Queries active in a primary command buffer when secondary command buffers
are executed are considered active for those secondary command buffers.

Furthermore, if the query is started within a video coding scope, the
following command buffer states are initialized for the query type:

  *  The _active query index_ is set
    to the value specified by `query`.
  *  The _last activatable
    query index_ is also set to the value specified by `query`.

Each [video coding operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#video-coding) stores a result to the query
corresponding to the current active query index, followed by incrementing
the active query index.
If the active query index gets incremented past the last activatable query
index, issuing any further video coding operations results in undefined:
behavior.

**NOTE**
In practice, this means that currently no more than a single video coding
operation must be issued between a begin and end query pair.

This command defines an execution dependency between other query commands
that reference the same query.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `query` that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `query` that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The operation of this command happens after the first scope and happens
before the second scope.

If the `queryType` of the pool is `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`,
this command also defines an execution dependency on commands that were
submitted before it, and starting the timer.

The first synchronization scope includes all commands that occur earlier in
submission order.

The second synchronization scope includes only the starting of the timer.

### Valid Usage

  * 
    All queries used by the command must be _unavailable_
  * 
    The `queryType` used to create `queryPool` must not be
    `VK_QUERY_TYPE_TIMESTAMP`
  * 
    The `queryType` used to create `queryPool` must not be
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR` or
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_SIZE_KHR`
  * 
    The `queryType` used to create `queryPool` must not be
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR` or
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_BOTTOM_LEVEL_POINTERS_KHR`
  * 
    The `queryType` used to create `queryPool` must not be
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_NV`
  * 
    The `queryType` used to create `queryPool` must not be
    `VK_QUERY_TYPE_MICROMAP_SERIALIZATION_SIZE_EXT` or
    `VK_QUERY_TYPE_MICROMAP_COMPACTED_SIZE_EXT`
  * 
    If the `occlusionQueryPrecise`
    feature is not enabled, or the `queryType` used to create
    `queryPool` was not `VK_QUERY_TYPE_OCCLUSION`, `flags` must
    not contain `VK_QUERY_CONTROL_PRECISE_BIT`
  * 
    `query` must be less than the number of queries in `queryPool`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_OCCLUSION`, the `VkCommandPool` that
    `commandBuffer` was allocated from must support graphics operations
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PIPELINE_STATISTICS` and any of the
    `pipelineStatistics` indicate graphics operations, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics operations
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PIPELINE_STATISTICS` and any of the
    `pipelineStatistics` indicate compute operations, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support compute operations
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    If called within a render pass instance, the sum of `query` and the
    number of bits set in the current subpass's view mask must be less than
    or equal to the number of queries in `queryPool`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`, then the `VkCommandPool`
    that `commandBuffer` was allocated from must have been created with
    a queue family index that supports result     status queries, as indicated by
    `VkQueueFamilyQueryResultStatusPropertiesKHR`::`queryResultStatusSupport`
  * 
    If there is a bound video session, then there must be no
    active queries
  * 
    If there is a bound video session, then it must not have been created
    with `VK_VIDEO_SESSION_CREATE_INLINE_QUERIES_BIT_KHR`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR` and there is a bound video
    session, then `queryPool` must have been created with a
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure included in the `pNext` chain
    of [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md) identical to the one specified in
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pVideoProfile` the bound video
    session was created with
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`, then there must be a
    bound video session
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR` and there is a bound video
    session, then `queryPool` must have been created with a
    [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structure included in the `pNext` chain
    of [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md) identical to the one specified in
    [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md)::`pVideoProfile` the bound video
    session was created with
  * 
    If the `queryType` used to create `queryPool` was not
    `VK_QUERY_TYPE_RESULT_STATUS_ONLY_KHR`
    or `VK_QUERY_TYPE_VIDEO_ENCODE_FEEDBACK_KHR`,
    then there must be no bound video session
  * 
    This command must not be recorded when
    per-tile execution model is
    enabled
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TIME_ELAPSED_QCOM`, the command pool's queue family
    must support a non-zero `timestampValidBits`
  * 
    `queryPool` must have been created with a `queryType` that
    differs from that of any queries that are
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active) within `commandBuffer`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_MESH_PRIMITIVES_GENERATED_EXT` the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics operations
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT` the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics operations
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT` then
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`transformFeedbackQueries`
    must be supported
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT` the `VkCommandPool`
    that `commandBuffer` was allocated from must support graphics
    operations
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT` then
    [`primitivesGeneratedQuery`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitivesGeneratedQuery)
    must be enabled

  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, then the
    [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md)::`queueFamilyIndex`
    `queryPool` was created with must equal the queue family index of
    the `VkCommandPool` that `commandBuffer` was allocated from
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, the profiling lock must have been held before `vkBeginCommandBuffer`
    was called on `commandBuffer`
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` and one of the counters used
    to create `queryPool` was
    `VK_PERFORMANCE_COUNTER_SCOPE_COMMAND_BUFFER_KHR`, the query begin
    must be the first recorded command in `commandBuffer`
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` and one of the counters used
    to create `queryPool` was
    `VK_PERFORMANCE_COUNTER_SCOPE_RENDER_PASS_KHR`, the begin command
    must not be recorded within a render pass instance
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` and another query pool with a
    `queryType` `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` has been used
    within `commandBuffer`, its parent primary command buffer or
    secondary command buffer recorded within the same parent primary command
    buffer as `commandBuffer`, the
    `performanceCounterMultipleQueryPools` feature must be enabled
  * 
    If `queryPool` was created with a `queryType` of
    `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, this command must not be
    recorded in a command buffer that, either directly or through secondary
    command buffers, also contains a [vkCmdResetQueryPool](vkCmdResetQueryPool.md) command
    affecting the same query

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `queryPool` must be a valid `VkQueryPool` handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkQueryControlFlagBits` values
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
vkCmdBeginQuery is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), tlink:VkQueryControlFlags, `VkQueryPool`, [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQuery](vkCmdEndQuery.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginQuery).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md), [VkVideoSessionCreateInfoKHR](VkVideoSessionCreateInfoKHR.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQuery](vkCmdEndQuery.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md), [vkCmdResetQueryPool](vkCmdResetQueryPool.md).
