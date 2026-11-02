---
title: "vkCmdBindPipelineShaderGroupNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindPipelineShaderGroupNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindPipelineShaderGroupNV - Bind a pipeline object

## C Specification

For pipelines that were created with the support of multiple shader groups
(see [Graphics Pipeline Shader Groups](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphics-shadergroups)), the regular
[vkCmdBindPipeline](vkCmdBindPipeline.md) command will bind Shader Group `0`.
To explicitly bind a shader group use:

```c
void vkCmdBindPipelineShaderGroupNV(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipeline                                  pipeline,
    uint32_t                                    groupIndex);
```

## Parameters

  * `commandBuffer` is the command buffer that the pipeline will be
    bound to.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` value specifying
    the bind point to which the pipeline will be bound.
  * `pipeline` is the pipeline to be bound.
  * `groupIndex` is the shader group to be bound.

## Description

### Valid Usage
  * 
    `groupIndex` must be `0` or less than the effective
    [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md)::`groupCount`
    including the referenced pipelines
  * 
    The `pipelineBindPoint` must be
    `VK_PIPELINE_BIND_POINT_GRAPHICS`
  * 
    The same restrictions as [vkCmdBindPipeline](vkCmdBindPipeline.md) apply as if the bound
    pipeline was created only with the Shader Group from the
    `groupIndex` information
  * 
    The [`VkPhysicalDeviceDeviceGeneratedCommandsFeaturesNV`::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommandsNV)
    feature must be enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `pipeline` must be a valid `VkPipeline` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `pipeline` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindPipelineShaderGroupNV is not affected by conditional rendering

## See Also

reflink:VK_NV_device_generated_commands, [VkCommandBuffer](VkCommandBuffer.md), `VkPipeline`, `VkPipelineBindPoint`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindPipelineShaderGroupNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [vkCmdBindPipeline](vkCmdBindPipeline.md).
