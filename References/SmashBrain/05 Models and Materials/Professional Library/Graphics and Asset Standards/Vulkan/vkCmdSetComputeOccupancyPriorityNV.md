---
title: "vkCmdSetComputeOccupancyPriorityNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetComputeOccupancyPriorityNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/dispatch.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetComputeOccupancyPriorityNV - Set the compute occupancy priority for subsequent compute dispatches

## C Specification

To set the compute occupancy priority for subsequent compute dispatches,
call:

```c
void vkCmdSetComputeOccupancyPriorityNV(
    VkCommandBuffer                             commandBuffer,
    const VkComputeOccupancyPriorityParametersNV* pParameters);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pParameters` is a pointer to a
    [VkComputeOccupancyPriorityParametersNV](VkComputeOccupancyPriorityParametersNV.md) structure specifying the
    occupancy priority parameters.

## Description

The occupancy priority affects how compute workloads utilize GPU compute
resources relative to other simultaneously executing workloads.
The priority is stateful on a command buffer.
All compute dispatch commands issued subsequent to a
`vkCmdSetComputeOccupancyPriorityNV` call will be executed with the
specified priority parameters until another
`vkCmdSetComputeOccupancyPriorityNV` call is made.

All command buffers (primary and secondary) start with a priority level
equal to the `VK_COMPUTE_OCCUPANCY_PRIORITY_NORMAL_NV` value.
The priority state is not inherited by secondary command buffers - each
command buffer maintains its own independent priority state.

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pParameters` must be a valid pointer to a valid [VkComputeOccupancyPriorityParametersNV](VkComputeOccupancyPriorityParametersNV.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT|State
```

### Conditional Rendering
vkCmdSetComputeOccupancyPriorityNV is not affected by conditional rendering

## See Also

reflink:VK_NV_compute_occupancy_priority, [VkCommandBuffer](VkCommandBuffer.md), [VkComputeOccupancyPriorityParametersNV](VkComputeOccupancyPriorityParametersNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetComputeOccupancyPriorityNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkComputeOccupancyPriorityParametersNV](VkComputeOccupancyPriorityParametersNV.md).
