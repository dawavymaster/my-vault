---
title: "vkCmdSetPrimitiveRestartEnable"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetPrimitiveRestartEnable

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdSetPrimitiveRestartEnable - Set primitive assembly restart state dynamically for a command buffer

## C Specification

To [dynamically control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) whether a special vertex
index value is treated as restarting the assembly of primitives, call:

```c
void vkCmdSetPrimitiveRestartEnable(
    VkCommandBuffer                             commandBuffer,
    VkBool32                                    primitiveRestartEnable);
```

```c
void vkCmdSetPrimitiveRestartEnableEXT(
    VkCommandBuffer                             commandBuffer,
    VkBool32                                    primitiveRestartEnable);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `primitiveRestartEnable` controls whether a special vertex index
    value is treated as restarting the assembly of primitives.
    It behaves in the same way as
    [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md)::`primitiveRestartEnable`.

## Description

This command sets the primitive restart enable for subsequent drawing
commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_PRIMITIVE_RESTART_ENABLE` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md)::`primitiveRestartEnable`
value used to create the currently active pipeline.

### Valid Usage

  * 
    At least one of the following must be true:
    * the `extendedDynamicState2`
     feature is enabled
    * the `shaderObject` feature is enabled
    * the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
     the `VkInstance` parent of `commandBuffer` is greater than or
     equal to Version 1.3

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
vkCmdSetPrimitiveRestartEnable is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state2, reflink:VK_EXT_shader_object, reflink:VK_VERSION_1_3, `VkBool32`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetPrimitiveRestartEnable).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineInputAssemblyStateCreateInfo](VkPipelineInputAssemblyStateCreateInfo.md).
