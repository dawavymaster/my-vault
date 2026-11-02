---
title: "VkCommandBufferInheritanceViewportScissorInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceViewportScissorInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferInheritanceViewportScissorInfoNV - Structure specifying command buffer inheritance information

## C Specification

The `VkCommandBufferInheritanceViewportScissorInfoNV` structure is
defined as:

```c
typedef struct VkCommandBufferInheritanceViewportScissorInfoNV {
    VkStructureType      sType;
    const void*          pNext;
    VkBool32             viewportScissor2D;
    uint32_t             viewportDepthCount;
    const VkViewport*    pViewportDepths;
} VkCommandBufferInheritanceViewportScissorInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `viewportScissor2D` specifies whether the listed dynamic state is
    inherited.
  * `viewportDepthCount` specifies the maximum number of viewports to
    inherit.
    When `viewportScissor2D` is `VK_FALSE`, the behavior is as if
    this value is zero.
  * `pViewportDepths` is a pointer to a [VkViewport](VkViewport.md) structure
    specifying the expected depth range for each inherited viewport.

## Description

If the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
`VkCommandBufferInheritanceViewportScissorInfoNV` structure, then that
structure controls whether a command buffer can inherit the following state
from other command buffers:

  * `VK_DYNAMIC_STATE_SCISSOR`
  * `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT`
  * `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT`
  * `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT`
  * `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_MODE_EXT`

as well as the following state, with restrictions on inherited depth values
and viewport count:

  * `VK_DYNAMIC_STATE_VIEWPORT`
  * `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT`

If `viewportScissor2D` is `VK_FALSE`, then the command buffer does
not inherit the listed dynamic state, and should set this state itself.
If this structure is not present, the behavior is as if
`viewportScissor2D` is `VK_FALSE`.

If `viewportScissor2D` is `VK_TRUE`, then the listed dynamic state
is inherited, and the command buffer must not set this
state, except that the viewport and scissor count may be set by binding a
graphics pipeline that does not specify this state as dynamic.

**NOTE**
Due to this restriction, applications should ensure either all or none of
the graphics pipelines bound in this secondary command buffer use dynamic
viewport/scissor counts.

When the command buffer is executed as part of the execution of a
[vkCmdExecuteCommands](vkCmdExecuteCommands.md) command, the inherited state (if enabled) is
determined by the following procedure, performed separately for each dynamic
state, and separately for each value for dynamic state that consists of
multiple values (e.g. multiple viewports).

  * With $i$ being the index of the executed command buffer in the
    `pCommandBuffers` array of [vkCmdExecuteCommands](vkCmdExecuteCommands.md), if $i >
    0$ and any secondary command buffer from index $0$ to $i-1$
    modifies the state, the inherited state is provisionally set to the
    final value set by the last such secondary command buffer.
    Binding a graphics pipeline defining the state statically is equivalent
    to setting the state to an undefined: value.
  * Otherwise, the tentatative inherited state is that of the primary
    command buffer at the point the [vkCmdExecuteCommands](vkCmdExecuteCommands.md) command was
    recorded; if the state is undefined:, then so is the provisional
    inherited state.
  * If the provisional inherited state is an undefined: value, then the
    state is not inherited.
  * If the provisional inherited state is a viewport, with $n$ being its
    viewport index, then if $n {geq} `viewportDepthCount`$, or if
    either [VkViewport](VkViewport.md)::`minDepth` or
    [VkViewport](VkViewport.md)::`maxDepth` are not equal to the respective values
    of the $n^th^$ element of `pViewportDepths`, then the state is
    not inherited.
  * If the provisional inherited state passes both checks, then it becomes
    the actual inherited state.

**NOTE**
There is no support for inheriting dynamic state from a secondary command
buffer executed as part of a different [vkCmdExecuteCommands](vkCmdExecuteCommands.md) command.

### Valid Usage
  * 
    If the [`inheritedViewportScissor2D`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedViewportScissor2D) feature is not enabled,
    `viewportScissor2D` must be `VK_FALSE`
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled and `viewportScissor2D` is `VK_TRUE`, then
    `viewportDepthCount` must be `1`
  * 
    If `viewportScissor2D` is `VK_TRUE`, then
    `viewportDepthCount` must be greater than `0`
  * 
    If `viewportScissor2D` is `VK_TRUE`, then `pViewportDepths`
    must be a valid pointer to an array of `viewportDepthCount` valid
    [VkViewport](VkViewport.md) structures, except any requirements on `x`, `y`,
    `width`, and `height` do not apply
  * 
    If `viewportScissor2D` is `VK_TRUE`, then the command buffer
    must be recorded with the
    `VK_COMMAND_BUFFER_USAGE_RENDER_PASS_CONTINUE_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_VIEWPORT_SCISSOR_INFO_NV`

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_NV_inherited_viewport_scissor, `VkBool32`, [VkStructureType](VkStructureType.md), [VkViewport](VkViewport.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceViewportScissorInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkStructureType](VkStructureType.md), [VkViewport](VkViewport.md), [vkCmdExecuteCommands](vkCmdExecuteCommands.md).
