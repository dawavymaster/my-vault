---
title: "VkCommandBufferInheritanceRenderPassTransformInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceRenderPassTransformInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferInheritanceRenderPassTransformInfoQCOM - Structure describing transformed render pass parameters command buffer

## C Specification

To begin recording a secondary command buffer compatible with execution
inside a render pass using [render
pass transform](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vertexpostproc-renderpass-transform), add the
`VkCommandBufferInheritanceRenderPassTransformInfoQCOM` to the
`pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) structure passed
to the `vkBeginCommandBuffer` command specifying the parameters for
transformed rasterization.

The `VkCommandBufferInheritanceRenderPassTransformInfoQCOM` structure is
defined as:

```c
typedef struct VkCommandBufferInheritanceRenderPassTransformInfoQCOM {
    VkStructureType                  sType;
    const void*                      pNext;
    VkSurfaceTransformFlagBitsKHR    transform;
    VkRect2D                         renderArea;
} VkCommandBufferInheritanceRenderPassTransformInfoQCOM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `transform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    describing the transform to be applied to the render pass.
  * `renderArea` is the render area that is affected by the command
    buffer.

## Description

When the secondary is recorded to execute within a render pass instance
using [vkCmdExecuteCommands](vkCmdExecuteCommands.md), the render pass transform parameters of
the secondary command buffer must be consistent with the render pass
transform parameters specified for the render pass instance.
In particular, the `transform` and `renderArea` for command buffer
must be identical to the `transform` and `renderArea` of the render
pass instance.

### Valid Usage
  * 
    `transform` must be `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_RENDER_PASS_TRANSFORM_INFO_QCOM`

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_QCOM_render_pass_transform, `VkRect2D`, [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceRenderPassTransformInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkCmdExecuteCommands](vkCmdExecuteCommands.md).
