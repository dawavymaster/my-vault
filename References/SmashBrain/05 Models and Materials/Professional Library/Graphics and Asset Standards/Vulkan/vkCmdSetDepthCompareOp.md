---
title: "vkCmdSetDepthCompareOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDepthCompareOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdSetDepthCompareOp - Set depth comparison operator dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the depth compare operator,
call:

```c
void vkCmdSetDepthCompareOp(
    VkCommandBuffer                             commandBuffer,
    VkCompareOp                                 depthCompareOp);
```

```c
void vkCmdSetDepthCompareOpEXT(
    VkCommandBuffer                             commandBuffer,
    VkCompareOp                                 depthCompareOp);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `depthCompareOp` is a [VkCompareOp](VkCompareOp.md) value specifying the
    comparison operator used for the [Depth
    Comparison](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth-comparison) step of the [depth test](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth).

## Description

This command sets the depth comparison operator for subsequent drawing
commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_DEPTH_COMPARE_OP` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md)::`depthCompareOp` value used
to create the currently active pipeline.

### Valid Usage

  * 
    At least one of the following must be true:
    * the `extendedDynamicState`
     feature is enabled
    * the `shaderObject` feature is enabled
    * the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
     the `VkInstance` parent of `commandBuffer` is greater than or
     equal to Version 1.3

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `depthCompareOp` must be a valid [VkCompareOp](VkCompareOp.md) value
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
vkCmdSetDepthCompareOp is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state, reflink:VK_EXT_shader_object, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkCompareOp](VkCompareOp.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDepthCompareOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCompareOp](VkCompareOp.md), [VkPipelineDepthStencilStateCreateInfo](VkPipelineDepthStencilStateCreateInfo.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md).
