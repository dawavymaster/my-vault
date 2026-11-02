---
title: "vkCmdUpdatePipelineIndirectBufferNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkCmdUpdatePipelineIndirectBufferNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdUpdatePipelineIndirectBufferNV - Update the indirect compute pipeline's metadata

## C Specification

To save a compute pipeline's metadata at a device address call:

```c
void vkCmdUpdatePipelineIndirectBufferNV(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipeline                                  pipeline);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` value specifying
    the type of pipeline whose metadata will be saved.
  * `pipeline` is the pipeline whose metadata will be saved.

## Description

`vkCmdUpdatePipelineIndirectBufferNV` is only allowed outside of a
render pass.
This command is treated as a "`transfer`" operation for the purposes of
synchronization barriers.
The writes to the address must be synchronized using stages
`VK_PIPELINE_STAGE_2_COPY_BIT` and
`VK_PIPELINE_STAGE_COMMAND_PREPROCESS_BIT_NV` and with access masks
`VK_ACCESS_MEMORY_WRITE_BIT` and
`VK_ACCESS_COMMAND_PREPROCESS_READ_BIT_NV` respectively before using the
results in preprocessing.

### Valid Usage
  * 
    `pipelineBindPoint` must be `VK_PIPELINE_BIND_POINT_COMPUTE`
  * 
    `pipeline` must have been created with
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV` flag set
  * 
    `pipeline` must have been created with
    [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md) structure specifying a valid
    address where its metadata will be saved
  * 
    The [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputePipelines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedComputePipelines)
    feature must be enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `pipeline` must be a valid `VkPipeline` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `pipeline` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdUpdatePipelineIndirectBufferNV is not affected by conditional rendering

## See Also

reflink:VK_NV_device_generated_commands_compute, [VkCommandBuffer](VkCommandBuffer.md), `VkPipeline`, `VkPipelineBindPoint`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdUpdatePipelineIndirectBufferNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md).
