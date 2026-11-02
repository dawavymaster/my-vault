---
title: "vkCmdSetPerformanceStreamMarkerINTEL"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetPerformanceStreamMarkerINTEL

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetPerformanceStreamMarkerINTEL - Markers

## C Specification

When monitoring the behavior of an application within the dataset generated
by the entire set of applications running on the system, it is useful to
identify draw calls within a potentially huge amount of performance data.
To do so, the application can generate stream markers that will be used to
trace back a particular draw call with a particular performance data item.

```c
VkResult vkCmdSetPerformanceStreamMarkerINTEL(
    VkCommandBuffer                             commandBuffer,
    const VkPerformanceStreamMarkerInfoINTEL*   pMarkerInfo);
```

## Parameters

  * `commandBuffer` is a [VkCommandBuffer](VkCommandBuffer.md) into which a stream
    marker is added.
  * `pMarkerInfo` is a pointer to a
    `VkPerformanceStreamMarkerInfoINTEL` structure describing the marker
    to insert.

## Description

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pMarkerInfo` must be a valid pointer to a valid `VkPerformanceStreamMarkerInfoINTEL` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action + 
State
```

### Conditional Rendering
vkCmdSetPerformanceStreamMarkerINTEL is not affected by conditional rendering

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_TOO_MANY_OBJECTS`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_INTEL_performance_query, [VkCommandBuffer](VkCommandBuffer.md), `VkPerformanceStreamMarkerInfoINTEL`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetPerformanceStreamMarkerINTEL).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkResult](VkResult.md).
