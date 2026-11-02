---
title: "vkCmdInitializeGraphScratchMemoryAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc"
license: "CC-BY-4.0"
---

# vkCmdInitializeGraphScratchMemoryAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdInitializeGraphScratchMemoryAMDX - Initialize scratch memory for an execution graph

## C Specification

To initialize scratch memory for a particular execution graph, call:

```c
void vkCmdInitializeGraphScratchMemoryAMDX(
    VkCommandBuffer                             commandBuffer,
    VkPipeline                                  executionGraph,
    VkDeviceAddress                             scratch,
    VkDeviceSize                                scratchSize);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `executionGraph` is the execution graph pipeline to initialize the
    scratch memory for.
  * `scratch` is the address of scratch memory to be initialized.
  * `scratchSize` is a range in bytes of scratch memory to be
    initialized.

## Description

This command must be called before using `scratch` to dispatch the
bound execution graph pipeline.

Execution of this command may modify any memory locations in the range
[`scratch`,`scratch` + `scratchSize`).
Accesses to this memory range are performed in the
`VK_PIPELINE_STAGE_2_COMPUTE_SHADER_BIT` pipeline stage with the
`VK_ACCESS_2_SHADER_STORAGE_READ_BIT` and
`VK_ACCESS_2_SHADER_STORAGE_WRITE_BIT` access flags.

If any portion of `scratch` is modified by any command other than
[vkCmdDispatchGraphAMDX](vkCmdDispatchGraphAMDX.md), [vkCmdDispatchGraphIndirectAMDX](vkCmdDispatchGraphIndirectAMDX.md),
[vkCmdDispatchGraphIndirectCountAMDX](vkCmdDispatchGraphIndirectCountAMDX.md), or
`vkCmdInitializeGraphScratchMemoryAMDX` with the same execution graph,
it must be reinitialized for the execution graph again before dispatching
against it.

### Valid Usage
  * 
    `scratch` must be the device address of an allocated memory range
    at least as large as `scratchSize`
  * 
    `scratchSize` must be greater than or equal to
    [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md)::`minSize` returned by
    [vkGetExecutionGraphPipelineScratchSizeAMDX](vkGetExecutionGraphPipelineScratchSizeAMDX.md) for the bound execution
    graph pipeline
  * 
    `scratch` must be a multiple of 64

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `executionGraph` must be a valid `VkPipeline` handle
*  `scratch` must be a valid `VkDeviceAddress` value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)
*  Both of `commandBuffer`, and `executionGraph` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdInitializeGraphScratchMemoryAMDX is not affected by conditional rendering

## See Also

reflink:VK_AMDX_shader_enqueue, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceAddress`, `VkDeviceSize`, `VkPipeline`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdInitializeGraphScratchMemoryAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md), [vkCmdDispatchGraphAMDX](vkCmdDispatchGraphAMDX.md), [vkCmdDispatchGraphIndirectAMDX](vkCmdDispatchGraphIndirectAMDX.md), [vkCmdDispatchGraphIndirectCountAMDX](vkCmdDispatchGraphIndirectCountAMDX.md), [vkGetExecutionGraphPipelineScratchSizeAMDX](vkGetExecutionGraphPipelineScratchSizeAMDX.md).
