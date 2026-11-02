---
title: "VkConditionalRenderingBeginInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkConditionalRenderingBeginInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkConditionalRenderingBeginInfoEXT - Structure specifying conditional rendering begin information

## C Specification

The `VkConditionalRenderingBeginInfoEXT` structure is defined as:

WARNING: This functionality is superseded by VkConditionalRenderingBeginInfo2EXT. See Legacy Functionality for more information.

```c
typedef struct VkConditionalRenderingBeginInfoEXT {
    VkStructureType                   sType;
    const void*                       pNext;
    VkBuffer                          buffer;
    VkDeviceSize                      offset;
    VkConditionalRenderingFlagsEXT    flags;
} VkConditionalRenderingBeginInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `buffer` is a buffer containing the predicate for conditional
    rendering.
  * `offset` is the byte offset into `buffer` where the predicate is
    located.
  * `flags` is a bitmask of tlink:VkConditionalRenderingFlagsEXT
    specifying the behavior of conditional rendering.

## Description

If the 32-bit value at `offset` in `buffer` memory is zero, then the
rendering commands are discarded, otherwise they are executed as normal.
If the value of the predicate in buffer memory changes while conditional
rendering is active, the rendering commands may be discarded in an
implementation-dependent way.
Some implementations may latch the value of the predicate upon beginning
conditional rendering while others may read it before every rendering
command.

### Valid Usage
  * 
    If `buffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `buffer` must have been created with the
    `VK_BUFFER_USAGE_CONDITIONAL_RENDERING_BIT_EXT` usage flag set
  * 
    `offset` must be less than the size of `buffer` by at least 32
    bits
  * 
    `offset` must be a multiple of 4

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CONDITIONAL_RENDERING_BEGIN_INFO_EXT`
*  `pNext` must be `NULL`
*  `buffer` must be a valid `VkBuffer` handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkConditionalRenderingFlagBitsEXT` values

## See Also

reflink:VK_EXT_conditional_rendering, `VkBuffer`, tlink:VkConditionalRenderingFlagsEXT, `VkDeviceSize`, [VkStructureType](VkStructureType.md), `vkCmdBeginConditionalRenderingEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkConditionalRenderingBeginInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkConditionalRenderingBeginInfo2EXT](VkConditionalRenderingBeginInfo2EXT.md), [VkStructureType](VkStructureType.md).
