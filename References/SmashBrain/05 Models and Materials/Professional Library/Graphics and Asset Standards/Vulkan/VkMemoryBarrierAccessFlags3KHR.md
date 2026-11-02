---
title: "VkMemoryBarrierAccessFlags3KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkMemoryBarrierAccessFlags3KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryBarrierAccessFlags3KHR - Structure specifying additional access flags

## C Specification

The `VkMemoryBarrierAccessFlags3KHR` structure is defined as:

```c
typedef struct VkMemoryBarrierAccessFlags3KHR {
    VkStructureType      sType;
    const void*          pNext;
    VkAccessFlags3KHR    srcAccessMask3;
    VkAccessFlags3KHR    dstAccessMask3;
} VkMemoryBarrierAccessFlags3KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcAccessMask3` is a tlink:VkAccessFlags3KHR mask of access flags
    to be included in the [first access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).
  * `dstAccessMask3` is a tlink:VkAccessFlags3KHR mask of access flags
    to be included in the [second access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_BARRIER_ACCESS_FLAGS_3_KHR`
*  If `srcAccessMask3` is not `0`, `srcAccessMask3` must be a valid combination of `VkAccessFlagBits3KHR` values
*  If `dstAccessMask3` is not `0`, `dstAccessMask3` must be a valid combination of `VkAccessFlagBits3KHR` values

### Structure Chaining
Extends the structures::
  * [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md)
  * [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md)
  * [VkMemoryBarrier2](VkMemoryBarrier2.md)
  * [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md)
  * [VkSubpassDependency2](VkSubpassDependency2.md)

## See Also

reflink:VK_KHR_maintenance8, tlink:VkAccessFlags3KHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryBarrierAccessFlags3KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkMemoryBarrier2](VkMemoryBarrier2.md), [VkMemoryRangeBarrierKHR](VkMemoryRangeBarrierKHR.md), [VkStructureType](VkStructureType.md), [VkSubpassDependency2](VkSubpassDependency2.md).
