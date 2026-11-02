---
title: "vkCmdSetDepthClampEnableEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDepthClampEnableEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetDepthClampEnableEXT - Specify dynamically whether depth clamping is enabled in the command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) enable or disable depth
clamping, call:

```c
void vkCmdSetDepthClampEnableEXT(
    VkCommandBuffer                             commandBuffer,
    VkBool32                                    depthClampEnable);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `depthClampEnable` specifies whether depth clamping is enabled.

## Description

This command sets whether depth clamping is enabled or disabled for
subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_DEPTH_CLAMP_ENABLE_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md)::`depthClampEnable` value
used to create the currently active pipeline.

If the depth clamping state is changed dynamically, and the pipeline was not
created with `VK_DYNAMIC_STATE_DEPTH_CLIP_ENABLE_EXT` enabled, then
depth clipping is enabled when depth clamping is disabled and vice versa.

If the [`maintenance11`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance11) feature is enabled,
the above statement is further clarified to state that the depth clipping
state is only affected by the [current value](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#dynamic-state-current-value)
of `depthClampEnable` if the pipeline was not created with the
`VkPipelineRasterizationDepthClipStateCreateInfoEXT` structure.
If `VkPipelineRasterizationDepthClipStateCreateInfoEXT` was included in
the pipeline creation then the depth clipping state is set explicitly by
`VkPipelineRasterizationDepthClipStateCreateInfoEXT`::`depthClipEnable`
and not changed when the depth clamping state is modified.

### Valid Usage

  * 
    At least one of the following must be true:
    * The `extendedDynamicState3DepthClampEnable` feature is
     enabled
    * The `shaderObject` feature is enabled
  * 
    If the [`depthClamp`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-depthClamp) feature is not enabled,
    `depthClampEnable` must be `VK_FALSE`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdSetDepthClampEnableEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, `VkBool32`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDepthClampEnableEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineRasterizationStateCreateInfo](VkPipelineRasterizationStateCreateInfo.md).
