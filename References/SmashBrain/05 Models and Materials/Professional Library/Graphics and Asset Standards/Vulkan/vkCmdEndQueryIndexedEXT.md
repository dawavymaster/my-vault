---
title: "vkCmdEndQueryIndexedEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdEndQueryIndexedEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdEndQueryIndexedEXT - Ends a query

## C Specification

To end an indexed query after the set of desired drawing or dispatching
commands is recorded, call:

```c
void vkCmdEndQueryIndexedEXT(
    VkCommandBuffer                             commandBuffer,
    VkQueryPool                                 queryPool,
    uint32_t                                    query,
    uint32_t                                    index);
```

## Parameters

  * `commandBuffer` is the command buffer into which this command will
    be recorded.
  * `queryPool` is the query pool that is managing the results of the
    query.
  * `query` is the query index within the query pool where the result is
    stored.
  * `index` is the query type specific index.

## Description

The command completes the query in `queryPool` identified by `query`
and `index`, and marks it as available.

The `vkCmdEndQueryIndexedEXT` command operates the same as the
[vkCmdEndQuery](vkCmdEndQuery.md) command, except that it also accepts a query type
specific `index` parameter.

This command defines an execution dependency between other query commands
that reference the same query index.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands which reference the queries in `queryPool`
indicated by `query` that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the operation of this command.

### Valid Usage
  * 
    All queries used by the command must be
    [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#queries-operation-active)
  * 
    `query` must be less than the number of queries in `queryPool`
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    If `vkCmdEndQueryIndexedEXT` is called within a render pass
    instance, the sum of `query` and the number of bits set in the
    current subpass's view mask must be less than or equal to the number of
    queries in `queryPool`
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT`
    or `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT`,
    the `index` parameter must be less than
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackStreams`
  * 
    If the `queryType` used to create `queryPool` was not
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT`
    and not `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT`,
    the `index` must be zero
  * 
    If the `queryType` used to create `queryPool` was
    `VK_QUERY_TYPE_TRANSFORM_FEEDBACK_STREAM_EXT`
    or `VK_QUERY_TYPE_PRIMITIVES_GENERATED_EXT`,
    `index` must equal the `index` used to begin the query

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
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `queryPool` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action + 
State
```

### Conditional Rendering
vkCmdEndQueryIndexedEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, [VkCommandBuffer](VkCommandBuffer.md), `VkQueryPool`, [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQuery](vkCmdEndQuery.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEndQueryIndexedEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdEndQuery](vkCmdEndQuery.md).
