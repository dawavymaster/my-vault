---
title: "VkCommandBufferInheritanceDescriptorHeapInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkCommandBufferInheritanceDescriptorHeapInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCommandBufferInheritanceDescriptorHeapInfoEXT - Structure specifying command buffer inheritance information

## C Specification

If the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md) includes a
`VkCommandBufferInheritanceDescriptorHeapInfoEXT` structure, then that
structure indicates that the secondary will use the same descriptor heaps as
the primary command buffer.

The `VkCommandBufferInheritanceDescriptorHeapInfoEXT` structure is
defined as:

```c
typedef struct VkCommandBufferInheritanceDescriptorHeapInfoEXT {
    VkStructureType             sType;
    const void*                 pNext;
    const VkBindHeapInfoEXT*    pSamplerHeapBindInfo;
    const VkBindHeapInfoEXT*    pResourceHeapBindInfo;
} VkCommandBufferInheritanceDescriptorHeapInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pSamplerHeapBindInfo` specifies the `VkBindHeapInfoEXT` of the
    sampler heap bound using [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md) in the primary.
    If this is `NULL`, it indicates that no sampler heap is bound.
  * `pResourceHeapBindInfo` specifies the `VkBindHeapInfoEXT` of the
    resource heap bound using [vkCmdBindResourceHeapEXT](vkCmdBindResourceHeapEXT.md) in the primary.
    If this is `NULL`, it indicates that no resource heap is bound.

## Description

If this structure is not present, the behavior is as if
`pSamplerHeapBindInfo` and `pResourceHeapBindInfo` were both `NULL`.

### Valid Usage
  * 
    If the [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature is not
    enabled, `pSamplerHeapBindInfo` must be `NULL`
  * 
    If the [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature is not
    enabled, `pResourceHeapBindInfo` must be `NULL`
  * 
    If `pSamplerHeapBindInfo` is not `NULL`,
    `pSamplerHeapBindInfo`->heapRange must be a device address range
    allocated to the application from a buffer created with the
    `VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT` usage flag set
  * 
    If `pResourceHeapBindInfo` is not `NULL`,
    `pResourceHeapBindInfo`->heapRange must be a device address range
    allocated to the application from a buffer created with the
    `VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT` usage flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COMMAND_BUFFER_INHERITANCE_DESCRIPTOR_HEAP_INFO_EXT`
*  If `pSamplerHeapBindInfo` is not `NULL`, `pSamplerHeapBindInfo` must be a valid pointer to a valid `VkBindHeapInfoEXT` structure
*  If `pResourceHeapBindInfo` is not `NULL`, `pResourceHeapBindInfo` must be a valid pointer to a valid `VkBindHeapInfoEXT` structure

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_EXT_descriptor_heap, `VkBindHeapInfoEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCommandBufferInheritanceDescriptorHeapInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkStructureType](VkStructureType.md), [vkCmdBindResourceHeapEXT](vkCmdBindResourceHeapEXT.md), [vkCmdBindSamplerHeapEXT](vkCmdBindSamplerHeapEXT.md).
