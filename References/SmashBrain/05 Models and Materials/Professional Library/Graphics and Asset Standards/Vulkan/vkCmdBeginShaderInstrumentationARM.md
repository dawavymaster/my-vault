---
title: "vkCmdBeginShaderInstrumentationARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginShaderInstrumentationARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginShaderInstrumentationARM - Begin shader instrumentation

## C Specification

To begin shader instrumentation, call:

```c
void vkCmdBeginShaderInstrumentationARM(
    VkCommandBuffer                             commandBuffer,
    VkShaderInstrumentationARM                  instrumentation);
```

## Parameters

  * `commandBuffer` is the command buffer into which this command will
    be recorded.
  * `instrumentation` is the handle of the shader instrumentation object
    that will capture the metrics.

## Description

After beginning shader instrumentation, shader instrumentation is considered
_active_ within the command buffer it was called in until shader
instrumentation is ended.

The shader instrumentation object has an implicit result index where the
per-shader metrics will be written.
The result index is set to 0 when the object is created by calling
[vkCreateShaderInstrumentationARM](vkCreateShaderInstrumentationARM.md), and incremented by `1` for each
draw, dispatch, and ray tracing command recorded while the shader
instrumentation object is active.

The result index is also incremented by `1` when
[vkCmdExecuteGeneratedCommandsEXT](vkCmdExecuteGeneratedCommandsEXT.md) is recorded.

While shader instrumentation is active, instrumented shaders write to the
instrumentation object.
These writes must be synchronized using the instrumented shader's stage
with access mask `VK_ACCESS_2_SHADER_WRITE_BIT`.
If no instrumentation object is bound, writes are discarded.

If a command buffer is submitted multiple times, the shader instrumented
metrics for all submissions will be aggregated in the instrumentation
object, unless the metrics are [cleared](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-instrumentation-clear)
between submissions.

### Valid Usage
  * 
    This command must not be recorded while shader instrumentation is
    active within `commandBuffer`
  * 
    `commandBuffer` must not be a protected command buffer

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `instrumentation` must be a valid `VkShaderInstrumentationARM` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_DATA_GRAPH_BIT_ARM`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `instrumentation` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} `instrumentation` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_DATA_GRAPH_BIT_ARM + 
VK_QUEUE_GRAPHICS_BIT|Action + 
State
```

### Conditional Rendering
vkCmdBeginShaderInstrumentationARM is not affected by conditional rendering

## See Also

reflink:VK_ARM_shader_instrumentation, [VkCommandBuffer](VkCommandBuffer.md), `VkShaderInstrumentationARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginShaderInstrumentationARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdExecuteGeneratedCommandsEXT](vkCmdExecuteGeneratedCommandsEXT.md), [vkCreateShaderInstrumentationARM](vkCreateShaderInstrumentationARM.md).
