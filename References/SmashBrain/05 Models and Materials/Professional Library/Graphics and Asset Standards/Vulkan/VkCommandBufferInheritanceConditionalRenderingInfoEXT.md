---
title: "VkCommandBufferInheritanceConditionalRenderingInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceConditionalRenderingInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferInheritanceConditionalRenderingInfoEXT - Structure specifying command buffer inheritance information

## C Specification

If the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
`VkCommandBufferInheritanceConditionalRenderingInfoEXT` structure, then
that structure controls whether a command buffer can be executed while
conditional rendering is [active](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#active-conditional-rendering) in the
primary command buffer.

The `VkCommandBufferInheritanceConditionalRenderingInfoEXT` structure is
defined as:

```c
typedef struct VkCommandBufferInheritanceConditionalRenderingInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           conditionalRenderingEnable;
} VkCommandBufferInheritanceConditionalRenderingInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `conditionalRenderingEnable` specifies whether the command buffer
    can be executed while conditional rendering is active in the primary
    command buffer.
    If this is `VK_TRUE`, then this command buffer can be executed
    whether the primary command buffer has active conditional rendering or
    not.
    If this is `VK_FALSE`, then the primary command buffer must not
    have conditional rendering active.

## Description

If this structure is not present, the behavior is as if
`conditionalRenderingEnable` is `VK_FALSE`.

### Valid Usage
  * 
    If the [`inheritedConditionalRendering`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-inheritedConditionalRendering) feature is not enabled,
    `conditionalRenderingEnable` must be `VK_FALSE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_CONDITIONAL_RENDERING_INFO_EXT`

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_EXT_conditional_rendering, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceConditionalRenderingInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkStructureType](VkStructureType.md).
